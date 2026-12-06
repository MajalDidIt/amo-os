import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest


class SeatRetirementPreviewTests(unittest.TestCase):
    def setUp(self):
        self.ledger = Path(self.enterContext(tempfile.TemporaryDirectory())) / "sample.sqlite"
        common = dict(workflow=3, section="Design", seat=1, qa_seat=3,
                      revision=7, brief="SYNTHETIC PRIVATE BRIEF", _claim_digest="SYNTHETIC DIGEST")
        rows = [
            dict(common, id="001-active", status="Worker",
                 execution={"state": "Claimed", "deadline": 4_102_444_800, "actor": "design/worker-1"}),
            dict(common, id="002-review", status="Observer"),
            dict(common, id="003-qa", status="Independent QA"),
            dict(common, id="004-council", status="Consultant Room",
                 council_plan={"departments": ["Design", "QA", "Marketing"]}),
            dict(common, id="005-strategy", status="Head-Chef Engine"),
            dict(common, id="006-other", status="Worker", section="Operations", qa_seat=5),
            dict(common, id="007-waiting", status="Waiting for prerequisites", workflow=4),
            dict(common, id="008-stopped", status="Stopped"),
            dict(common, id="009-legacy-unknown", status="Assigned", workflow=None, section=None),
            dict(common, id="010-owner", status="Owner review"),
        ]
        with sqlite3.connect(self.ledger) as db:
            db.execute("CREATE TABLE runs(id TEXT PRIMARY KEY, doc TEXT NOT NULL)")
            db.executemany("INSERT INTO runs VALUES (?,?)", [(r["id"], json.dumps(r)) for r in rows])

    def command(self, seat, path=None):
        return subprocess.run([sys.executable, str(Path(__file__).with_name("seat_retirement_preview.py")),
            "--source", str(path or self.ledger), "--seat", seat], capture_output=True, text=True, timeout=5)

    def test_command_reports_current_handoffs_and_does_not_change_ledger(self):
        before = self.ledger.read_bytes()
        call = self.command("design/worker-1")
        self.assertEqual(call.returncode, 0, call.stderr)
        report = json.loads(call.stdout)
        indexed = {row["run_id"]: row for row in report["affected"]}
        self.assertEqual({key: row["relationships"] for key, row in indexed.items()}, {
            "001-active": ["current"], "002-review": ["possible_return"], "003-qa": ["possible_return"],
            "004-council": ["possible_return"], "005-strategy": ["possible_return"],
            "007-waiting": ["future_stage"], "010-owner": ["possible_return"],
        })
        self.assertTrue(indexed["001-active"]["held_by_seat"])
        self.assertFalse(indexed["002-review"]["held_by_seat"])
        self.assertEqual(report["unclassified_open_runs"], ["009-legacy-unknown"])
        self.assertNotIn("SYNTHETIC", call.stdout)
        self.assertEqual(self.ledger.read_bytes(), before)

    def test_cross_department_review_and_meeting_dependencies_are_distinct(self):
        for seat, wanted in {
            "qa/worker-3": {"003-qa": ["current"], "001-active": ["future_stage"],
                            "002-review": ["future_stage"], "007-waiting": ["future_stage"]},
            "design/observer": {"002-review": ["current"], "001-active": ["future_stage"],
                                "007-waiting": ["future_stage"]},
            "marketing/ceo": {"004-council": ["current"]},
            "office/head-chef": {"005-strategy": ["current"], "001-active": ["future_stage"],
                                 "002-review": ["future_stage"], "003-qa": ["future_stage"],
                                 "004-council": ["future_stage"], "006-other": ["future_stage"],
                                 "007-waiting": ["future_stage"]},
        }.items():
            with self.subTest(seat=seat):
                result = self.command(seat)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual({r["run_id"]: r["relationships"] for r in json.loads(result.stdout)["affected"]}, wanted)

    def test_unknown_seat_or_missing_ledger_fails_without_creating_data(self):
        missing = self.ledger.with_name("missing.sqlite")
        self.assertNotEqual(self.command("unknown/worker-1").returncode, 0)
        self.assertNotEqual(self.command("design/worker-1", missing).returncode, 0)
        self.assertFalse(missing.exists())
