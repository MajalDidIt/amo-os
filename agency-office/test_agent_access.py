import sqlite3
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from unittest.mock import patch
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from office import desk


class AgentAccessTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.db = Path(self.tmp.name) / "ledger"

    def owner(self, action, **data):
        return desk(dict(action=action, **data), self.db)

    def agent(self, token, action, **data):
        return desk(dict(action=action, **data), self.db, agent_token=token)

    def issue(self, seat_id):
        return self.owner("agent-issue", seat_id=seat_id)["token"]

    def start(self, section="Design", seat=1):
        return self.owner("tower-start", section=section, seat=seat, brief="Check typography")

    def decide(self, token, run, decision="advance"):
        return self.agent(token, "agent-decision", id=run["id"], revision=run["revision"],
                          decision=decision, note="Checked against the approved brief.")

    def test_roster_has_every_seat_without_provisioning_keys(self):
        seats = self.owner("agent-directory")["seats"]
        self.assertEqual(len(seats), 220)
        self.assertEqual(len(set(x["id"] for x in seats)), 220)
        self.assertTrue(all(x["credential"] == "not issued" for x in seats))

    def test_token_scopes_work_by_department_seat_and_stage(self):
        worker = self.issue("design/worker-1")
        observer = self.issue("design/observer")
        wrong_seat = self.start(seat=2)
        wrong_team = self.start("QA")
        expected = self.start()
        inbox = self.agent(worker, "agent-inbox")
        self.assertEqual([x["id"] for x in inbox["assignments"]], [expected["id"]])
        self.assertNotIn("trail", inbox["assignments"][0])
        self.assertEqual(self.agent(observer, "agent-inbox")["assignments"], [])
        for item in (wrong_seat, wrong_team):
            with self.assertRaises(PermissionError):
                self.decide(worker, item)
        updated = self.decide(worker, expected)
        self.assertEqual(updated["status"], "Observer")
        self.assertEqual(self.agent(observer, "agent-inbox")["assignments"][0]["id"], expected["id"])
        self.assertIn("design/worker-1", self.owner("list")["runs"][0]["trail"][-1])

    def test_return_requires_a_new_revision_even_at_the_same_seat(self):
        worker = self.issue("design/worker-1")
        observer = self.issue("design/observer")
        old = self.start()
        in_review = self.decide(worker, old)
        back = self.decide(observer, in_review, "return")
        with self.assertRaises(ValueError):
            self.decide(worker, old)
        self.assertEqual(self.decide(worker, back)["status"], "Observer")

    def test_stop_rejects_late_submission(self):
        worker = self.issue("design/worker-1")
        run = self.start()
        self.owner("stop", id=run["id"])
        self.assertEqual(self.agent(worker, "agent-inbox")["assignments"], [])
        with self.assertRaises(PermissionError):
            self.decide(worker, run)

    def test_rotation_invalidates_prior_key_and_keeps_scope(self):
        first = self.issue("design/worker-1")
        second = self.issue("design/worker-1")
        self.assertNotEqual(first, second)
        with self.assertRaises(PermissionError):
            self.agent(first, "agent-inbox")
        self.assertEqual(self.agent(second, "agent-inbox")["seat"]["id"], "design/worker-1")
        with sqlite3.connect(self.db) as conn:
            self.assertNotIn(second, "\n".join(conn.iterdump()))
        self.assertNotIn(second, str(self.owner("agent-directory")))
        self.owner("agent-revoke", seat_id="design/worker-1")
        with self.assertRaises(PermissionError):
            self.agent(second, "agent-inbox")

    def test_key_expires_at_exact_24_hour_boundary_and_directory_reports_it(self):
        start = datetime(2026, 12, 4, 12, 0, tzinfo=timezone.utc)
        with patch("agent_access.utc_now", return_value=start):
            issued = self.owner("agent-issue", seat_id="design/worker-1")
        self.assertEqual(issued["expires_at"], (start + timedelta(hours=24)).isoformat(timespec="seconds"))
        with patch("agent_access.utc_now", return_value=start + timedelta(hours=24, seconds=-1)):
            self.assertEqual(self.agent(issued["token"], "agent-inbox")["seat"]["id"], "design/worker-1")
        at_expiry = start + timedelta(hours=24)
        with patch("agent_access.utc_now", return_value=at_expiry):
            with self.assertRaises(PermissionError):
                self.agent(issued["token"], "agent-inbox")
            seat = next(x for x in self.owner("agent-directory")["seats"] if x["id"] == "design/worker-1")
        self.assertEqual(seat["credential"], "expired")
        self.assertEqual(seat["expires_at"], issued["expires_at"])
        self.assertNotIn(issued["token"], str(seat))

    def test_rotation_resets_expiry_and_legacy_key_fails_closed(self):
        start = datetime(2026, 12, 4, 12, 0, tzinfo=timezone.utc)
        with patch("agent_access.utc_now", return_value=start):
            first = self.owner("agent-issue", seat_id="design/worker-1")
        later = start + timedelta(hours=23)
        with patch("agent_access.utc_now", return_value=later):
            second = self.owner("agent-issue", seat_id="design/worker-1")
        self.assertEqual(second["expires_at"], (later + timedelta(hours=24)).isoformat(timespec="seconds"))
        with patch("agent_access.utc_now", return_value=start + timedelta(hours=25)):
            with self.assertRaises(PermissionError):
                self.agent(first["token"], "agent-inbox")
            self.assertEqual(self.agent(second["token"], "agent-inbox")["seat"]["id"], "design/worker-1")
        with sqlite3.connect(self.db) as conn:
            conn.execute("UPDATE agent_keys SET expires_at=NULL WHERE seat=?", ("design/worker-1",))
        with self.assertRaises(PermissionError):
            self.agent(second["token"], "agent-inbox")
        legacy = next(x for x in self.owner("agent-directory")["seats"] if x["id"] == "design/worker-1")
        self.assertEqual(legacy["credential"], "expired")

    def test_existing_three_column_key_table_is_upgraded_without_erasing_history(self):
        with sqlite3.connect(self.db) as conn:
            conn.execute("CREATE TABLE agent_keys(seat TEXT PRIMARY KEY, digest TEXT UNIQUE, updated TEXT NOT NULL)")
            conn.execute("INSERT INTO agent_keys VALUES(?,?,?)", ("design/worker-1", "legacy-digest", "2026-01-01T00:00:00+00:00"))
        seat = next(x for x in self.owner("agent-directory")["seats"] if x["id"] == "design/worker-1")
        self.assertEqual(seat["credential"], "expired")
        self.assertEqual(seat["changed_at"], "2026-01-01T00:00:00+00:00")
        with sqlite3.connect(self.db) as conn:
            self.assertEqual(conn.execute("SELECT digest FROM agent_keys WHERE seat=?", ("design/worker-1",)).fetchone()[0], "legacy-digest")

    def test_agent_has_no_owner_operations_or_council_approval(self):
        ceo = self.issue("design/ceo")
        head = self.issue("office/head-chef")
        run = self.start()
        for action in ("list", "stop", "agent-issue", "agent-revoke", "tower-start"):
            with self.assertRaises(PermissionError):
                self.agent(ceo, action, id=run["id"], seat_id="design/observer")
        for stage in ("Worker", "Observer"):
            run = self.owner("tower-next", id=run["id"], stage=stage, note="Owner-recorded update")
        run = self.decide(ceo, run)
        self.assertEqual(run["status"], "Consultant Room")
        with self.assertRaises(PermissionError):
            self.decide(ceo, run)
        run = self.owner("tower-next", id=run["id"], stage="Consultant Room", note="Council minutes")
        run = self.decide(head, run)
        self.assertEqual(run["status"], "Owner review")
        with self.assertRaises(PermissionError):
            self.decide(head, run)

    def test_concurrent_submission_is_committed_once(self):
        worker = self.issue("design/worker-1")
        run = self.start()
        def submit(_):
            try:
                self.decide(worker, run)
            except (PermissionError, ValueError):
                return False
            return True
        with ThreadPoolExecutor(2) as pool:
            self.assertEqual(sum(pool.map(submit, range(2))), 1)

    def test_owner_avatar_membership_tracks_actual_inbox_after_stage_change(self):
        worker=self.issue("design/worker-1")
        order=self.start()
        def memberships(): return self.owner("list")["runs"][0].get("assigned_seats")
        self.assertEqual(memberships(),["design/worker-1"])
        self.decide(worker,order)
        self.assertEqual(memberships(),["design/observer"])
        self.owner("stop",id=order["id"])
        self.assertEqual(memberships(),[])

    def test_bad_key_is_denied(self):
        with self.assertRaises(PermissionError):
            self.agent("", "agent-inbox")

    def test_owner_audit_is_paginated_by_seat_without_tokens_or_digests(self):
        seat = "design/worker-1"
        token = self.issue("qa/worker-2")
        for _ in range(26):
            self.issue(seat)
        self.owner("agent-revoke", seat_id=seat)
        def page(**extra):
            return self.owner("agent-history", seat_id=seat, **extra)
        with self.assertRaises(PermissionError):
            self.agent(token, "agent-history", seat_id=seat)
        first = page()
        self.assertEqual(len(first["events"]),25)
        self.assertEqual(first["events"][0]["event"],"revoked")
        self.assertEqual(set(first["events"][0]), {"seq","event","timestamp"})
        second = page(before=first["next_before"])
        self.assertEqual([x["event"] for x in second["events"]],["rotated","issued"])
        self.assertIsNone(second["next_before"])
        self.assertTrue(all(x["seq"]<first["next_before"] for x in second["events"]))
        for bad in (False,-1,1.2,"10",10**30):
            with self.assertRaises(ValueError):
                page(before=bad)

    def test_worker_cannot_return_its_own_work(self):
        worker = self.issue("design/worker-1")
        with self.assertRaises(ValueError):
            self.decide(worker, self.start(), "return")


if __name__ == "__main__":
    unittest.main()
