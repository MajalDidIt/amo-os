import tempfile,unittest
from pathlib import Path
from office import desk

class OfficeTests(unittest.TestCase):
    def test_owner_and_handoffs(self):
        with tempfile.TemporaryDirectory() as d:
            def call(action,**kw): return desk(dict(action=action,**kw),Path(d)/"ledger")
            for job in ("Access change","Spending","Publish","Other or uncertain"):
                run=call("assign",job=job,brief="test",risk="low",role="CEO")
                self.assertEqual((run["risk"],run["role"]),("high","Amo"))
                with self.assertRaises(ValueError): call("handoff",id=run["id"])
            run=call("assign",job="Interface draft",brief="Prototype a roster")
            self.assertEqual(run["role"],"Design")
            self.assertEqual(call("handoff",id=run["id"])["role"],"QA")
            self.assertIn("Amo: Show evidence",call("mentor",id=run["id"],note="Show evidence")["trail"])
            call("stop",id=run["id"])
            with self.assertRaises(ValueError): call("close",id=run["id"])
            self.assertEqual(call("list")["runs"][0]["status"],"Stopped")
