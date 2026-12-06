import tempfile
import unittest
from pathlib import Path

from office import desk


class ProjectScopeTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(prefix="amo-project-test-")
        self.addCleanup(temporary.cleanup)
        self.db = Path(temporary.name) / "ledger.sqlite"

    def owner(self, action, **data):
        return desk(dict(action=action, **data), self.db)

    def test_commissioned_project_is_immutable_context_visible_to_assigned_worker(self):
        token = self.owner("agent-issue", seat_id="design/worker-1")["token"]
        run = self.owner("tower-start", section="Design", seat=1,
                         brief="Build the customer map", project="  Agency North  ")
        self.assertEqual(run["project"], "Agency North")
        listed = self.owner("list")["runs"][0]
        self.assertEqual(listed["project"], "Agency North")
        inbox = desk({"action": "agent-inbox"}, self.db, agent_token=token)
        self.assertEqual(inbox["assignments"][0]["project"], "Agency North")

    def test_unlabeled_legacy_work_remains_unassigned(self):
        run = self.owner("tower-start", section="Design", seat=1, brief="Unlabeled legacy work")
        self.assertNotIn("project", run)
        self.assertNotIn("project", self.owner("list")["runs"][0])

    def test_invalid_project_label_aborts_commission(self):
        for bad in ([], 7, "A" * 81, "Agency\nNorth", "\x00bad"):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    self.owner("tower-start", section="Design", seat=1, brief="A", project=bad)
        self.assertEqual(self.owner("list")["runs"], [])


if __name__ == "__main__":
    unittest.main()
