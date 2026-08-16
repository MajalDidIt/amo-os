"""Manual runtime execution and failure-record tests."""

from datetime import datetime, timezone
import json
from pathlib import Path
import tempfile
import unittest

from amo_os.foundation import Foundation
from amo_os.runtime import Runtime, SkillRunFailed
from amo_os.skills import SkillOutput

from tests.support import build_foundation


FIXED_TIME = datetime(2026, 8, 7, 12, 0, tzinfo=timezone.utc)


def successful_skill(
    foundation: Foundation,
    now: datetime,
    session,
) -> SkillOutput:
    foundation.read_markdown("current-state")
    return SkillOutput("SESSION START BRIEF\n\nExact Next Action: Review.\n", ["CURRENT_STATE.md"])


def failing_skill(
    foundation: Foundation,
    now: datetime,
    session,
) -> SkillOutput:
    raise RuntimeError("synthetic implementation failure")


class RuntimeTests(unittest.TestCase):
    def _runtime(
        self,
        root: Path,
        runs_root: Path,
        implementations,
    ) -> Runtime:
        return Runtime(
            Foundation(root),
            implementations=implementations,
            runs_root=runs_root,
            sessions_root=runs_root.parent / "sessions",
            clock=lambda: FIXED_TIME,
            id_factory=lambda: "fixed001",
        )

    def test_registered_implemented_skill_executes_and_records_evidence(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            temp = Path(temporary)
            root = build_foundation(temp)
            runtime = self._runtime(
                root,
                temp / "runs",
                {"prepare-session-start-brief": successful_skill},
            )

            result = runtime.run_skill("prepare-session-start-brief")
            record = json.loads(result.record_path.read_text(encoding="utf-8"))

            self.assertTrue(record["success"])
            self.assertEqual(record["skill_id"], "SKL-OPS-001")
            self.assertEqual(record["skill_status_at_invocation"], "Implemented")
            self.assertEqual(record["input_source_paths"], ["CURRENT_STATE.md"])
            self.assertEqual(record["external_connections"], "None")
            self.assertTrue(result.output_path.is_file())

    def test_designing_but_unimplemented_skill_is_refused(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            temp = Path(temporary)
            runtime = self._runtime(
                build_foundation(temp),
                temp / "runs",
                {},
            )
            with self.assertRaises(SkillRunFailed) as context:
                runtime.run_skill("manage-task-lifecycle")

            record = json.loads(
                context.exception.record_path.read_text(encoding="utf-8")
            )
            self.assertFalse(record["success"])
            self.assertIn("no explicit implementation mapping", record["error_summary"])

    def test_unknown_skill_is_refused_and_failure_is_recorded(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            temp = Path(temporary)
            runtime = self._runtime(
                build_foundation(temp),
                temp / "runs",
                {"prepare-session-start-brief": successful_skill},
            )
            with self.assertRaises(SkillRunFailed) as context:
                runtime.run_skill("unknown-skill")

            record = json.loads(
                context.exception.record_path.read_text(encoding="utf-8")
            )
            self.assertFalse(record["success"])
            self.assertEqual(record["skill_id"], "UNVERIFIED")
            self.assertIn("Unknown Skill", record["error_summary"])

    def test_implementation_failure_is_reported_honestly(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            temp = Path(temporary)
            runtime = self._runtime(
                build_foundation(temp),
                temp / "runs",
                {"prepare-session-start-brief": failing_skill},
            )
            with self.assertRaises(SkillRunFailed) as context:
                runtime.run_skill("prepare-session-start-brief")

            record = json.loads(
                context.exception.record_path.read_text(encoding="utf-8")
            )
            self.assertFalse(record["success"])
            self.assertEqual(
                record["error_summary"],
                "synthetic implementation failure",
            )
            self.assertIsNone(record["output_location"])

    def test_unavailable_evidence_directory_fails_without_false_record(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            temp = Path(temporary)
            blocked_parent = temp / "blocked"
            blocked_parent.write_text("not a directory", encoding="utf-8")
            runtime = self._runtime(
                build_foundation(temp, root_name="foundation"),
                blocked_parent / "runs",
                {"prepare-session-start-brief": successful_skill},
            )

            with self.assertRaises(SkillRunFailed) as context:
                runtime.run_skill("prepare-session-start-brief")

            self.assertIsNone(context.exception.record_path)
            self.assertIn(
                "Cannot create local run evidence",
                str(context.exception),
            )


if __name__ == "__main__":
    unittest.main()
