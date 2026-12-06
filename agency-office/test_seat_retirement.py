import json
from pathlib import Path
import sqlite3
import tempfile
import unittest

import agent_access
from office import desk
import work_execution


class SeatRetirementTests(unittest.TestCase):
    def setUp(self):
        self.path = Path(self.enterContext(tempfile.TemporaryDirectory())) / "sandbox.sqlite"
        self.seat = "design/worker-1"
        self.synthetic = "amo_agent_" + "Z" * 43
        self.order = self.start_profile(1)
        with sqlite3.connect(self.path) as conn:
            agent_access.setup(conn)
            conn.execute("INSERT INTO agent_keys VALUES(?,?,?,?)", (self.seat, agent_access.digest(self.synthetic),
                "2026-01-01T00:00:00+00:00", "2099-01-01T00:00:00+00:00"))
            run = json.loads(conn.execute("SELECT doc FROM runs WHERE id=?", (self.order["id"],)).fetchone()[0])
            run["profile_versions"] = [{"number":1,"version":"test-version","content":{"name":"Mina"}}]
            self.claim = work_execution.lease(run, {"operation":"claim"}, {"id":self.seat})
            conn.execute("UPDATE runs SET doc=? WHERE id=?", (json.dumps(run), run["id"]))

    def owner(self, action, **fields):
        return desk({"action":action, **fields}, self.path)

    def start_profile(self, worker):
        return self.owner("profile-start", design_seat=worker, qa_seat=3, name="Mina",
                          profile_role="Designer", brief="Synthetic retirement test.")

    def retire(self, preview, confirm=None):
        return self.owner("agent-retire", seat_id=self.seat, expected_preview=preview["revision"],
                          confirm_seat=confirm or self.seat, note="Synthetic retirement test.")

    def test_owner_retires_access_and_quarantines_work_together(self):
        preview = self.owner("agent-retirement-preview", seat_id=self.seat)
        self.assertEqual(preview["affected"][0]["run_id"], self.order["id"])
        self.assertEqual(desk({"action":"agent-inbox"},self.path,agent_token=self.synthetic)["seat"]["id"],self.seat)
        receipt = self.retire(preview)
        self.assertEqual(receipt["quarantined_runs"], [self.order["id"]])
        run = self.owner("list")["runs"][0]
        self.assertEqual(run["status"], "Quarantined")
        self.assertEqual(run["execution"]["state"],"Canceled")
        self.assertEqual(run["profile_versions"][0]["version"],"test-version")
        self.assertFalse(run["assigned_seats"])
        with sqlite3.connect(self.path) as conn:
            self.assertIsNone(conn.execute("SELECT digest FROM agent_keys WHERE seat=?",(self.seat,)).fetchone()[0])
            stored = json.loads(conn.execute("SELECT doc FROM runs WHERE id=?", (run["id"],)).fetchone()[0])
            self.assertNotIn("_claim_digest",stored)
        with self.assertRaises(PermissionError):
            desk({"action":"agent-inbox"},self.path,agent_token=self.synthetic)
        with self.assertRaisesRegex(ValueError,"retired"):
            self.owner("agent-issue",seat_id=self.seat)
        with self.assertRaisesRegex(ValueError,"retired"):
            self.start_profile(1)
        self.assertEqual(self.start_profile(2)["status"],"Worker")
        self.assertEqual(self.owner("stop",id=run["id"],note="Owner reviewed quarantined work.")["status"],"Stopped")

    def test_changed_preview_or_wrong_confirmation_does_not_change_live_fixture_state(self):
        initial = self.owner("agent-retirement-preview",seat_id=self.seat)
        with self.assertRaisesRegex(ValueError,"confirmation"):
            self.retire(initial,confirm="design/worker-2")
        self.start_profile(1)
        with self.assertRaisesRegex(ValueError,"preview"):
            self.retire(initial)
        self.assertEqual(desk({"action":"agent-inbox"},self.path,agent_token=self.synthetic)["seat"]["id"],self.seat)
        self.assertTrue(all(x["status"]=="Worker" for x in self.owner("list")["runs"]))

    def test_seat_cannot_retire_itself(self):
        with self.assertRaises(PermissionError):
            desk({"action":"agent-retire","seat_id":self.seat},self.path,agent_token=self.synthetic)

    def test_failed_revocation_rolls_back_the_quarantine(self):
        preview = self.owner("agent-retirement-preview",seat_id=self.seat)
        with sqlite3.connect(self.path) as conn:
            conn.execute("""CREATE TRIGGER reject_test_revocation BEFORE UPDATE ON agent_keys
                BEGIN SELECT RAISE(ABORT, 'Synthetic revocation failure'); END""")
            # Revocation replaces the row; reject that insert as well.
            conn.execute("""CREATE TRIGGER reject_test_replace BEFORE INSERT ON agent_keys
                BEGIN SELECT RAISE(ABORT, 'Synthetic revocation failure'); END""")
        with self.assertRaisesRegex(sqlite3.IntegrityError,"Synthetic revocation failure"):
            self.retire(preview)
        run = self.owner("list")["runs"][0]
        self.assertEqual((run["status"],run["execution"]["state"]),("Worker","Claimed"))
        self.assertEqual(self.owner("agent-retirement-preview",seat_id=self.seat),preview)
        self.assertEqual(desk({"action":"agent-inbox"},self.path,agent_token=self.synthetic)["seat"]["id"],self.seat)
