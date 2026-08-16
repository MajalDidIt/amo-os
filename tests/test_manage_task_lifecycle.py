"""Deterministic tests for controlled SKL-OPS-002 task transitions."""

from contextlib import redirect_stdout
import hashlib
import io
import json
import os
from pathlib import Path
import tempfile
import unittest

from amo_os.cli import main
from amo_os.foundation import Foundation, FoundationError
from amo_os.runtime import Runtime, SkillRunFailed
from amo_os.skills.manage_task_lifecycle import (
    TASK_REGISTER_PATH,
    TaskLifecycleError,
    TaskLifecycleManager,
    TaskLifecycleRequest,
)
from tests.support import build_foundation


REGISTER = """# TASK REGISTER

## TSK-OPS-2026-001 — Evaluate local runtime evidence

### Status

Proposed.

### Owner

Amo.

### Objective

Evaluate the local runtime evidence.

### Completion Condition

An evidence review is recorded.

### Next Action

Review the evidence.

## TSK-OPS-2026-002 — Validate completion evidence

### Status

Approved.

### Owner

Amo.

### Completion Condition

The controlled validation passes.

### Evidence

TEST-RESULT-001 — deterministic validation passed.

### Review Outcome

Pass.

### Source-of-Truth Updates

The Task Register is updated by this controlled transition.

### Known Limitations

No external validation is included.

### Next Action

Record the approved result.

## TSK-OPS-2026-003 — Resolve a dependency

### Status

In Progress.

### Owner

Amo.

### Completion Condition

The dependency is resolved.

### Next Action

Check the dependency.

## TSK-OPS-2026-004 — Incomplete completion claim

### Status

Approved.

### Owner

Amo.

### Completion Condition

The claim is independently evidenced.

### Next Action

Collect evidence.
"""


class TaskLifecycleTests(unittest.TestCase):
    def _foundation(self, temp: Path) -> Foundation:
        root = build_foundation(temp)
        (root / TASK_REGISTER_PATH).write_text(REGISTER, encoding="utf-8")
        return Foundation(root)

    def _request(self, task_id="TSK-OPS-2026-001", target="Evaluating", **kwargs):
        return TaskLifecycleRequest(
            task_id=task_id,
            target_status=target,
            reason=kwargs.pop("reason", "The current task state needs a controlled review."),
            evidence_references=kwargs.pop("evidence_references", ()),
            **kwargs,
        )

    def test_known_task_preview_is_non_writing_and_hash_stable(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            foundation = self._foundation(Path(temporary))
            source = foundation.resolve_canonical_path(TASK_REGISTER_PATH)
            before = source.read_bytes()

            result = TaskLifecycleManager(foundation).execute(self._request())

            self.assertIn("TASK LIFECYCLE PREVIEW", result.output)
            self.assertIn("Current Status: Proposed", result.output)
            self.assertIn("Proposed Status: Evaluating", result.output)
            self.assertIn("Result: PREVIEW ONLY", result.output)
            self.assertEqual(source.read_bytes(), before)
            self.assertEqual(result.transaction["before_sha256"], hashlib.sha256(before).hexdigest())

    def test_unknown_duplicate_alias_and_noop_are_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            foundation = self._foundation(Path(temporary))
            manager = TaskLifecycleManager(foundation)
            with self.assertRaisesRegex(TaskLifecycleError, "Unknown Task ID"):
                manager.execute(self._request(task_id="TSK-OPS-2026-999"))
            with self.assertRaisesRegex(TaskLifecycleError, "Invalid requested status"):
                manager.execute(self._request(target="Complete"))
            with self.assertRaisesRegex(TaskLifecycleError, "already Proposed"):
                manager.execute(self._request(target="Proposed"))

            source = foundation.resolve_canonical_path(TASK_REGISTER_PATH)
            source.write_text(REGISTER.replace("Proposed.", "Complete.", 1), encoding="utf-8")
            with self.assertRaisesRegex(TaskLifecycleError, "noncanonical current status"):
                manager.execute(self._request())

            source.write_text(
                REGISTER + "\n## TSK-OPS-2026-001" + REGISTER.split("## TSK-OPS-2026-001", 1)[1],
                encoding="utf-8",
            )
            with self.assertRaisesRegex(TaskLifecycleError, "Duplicate Task ID"):
                manager.execute(self._request())

    def test_primary_alternate_and_forbidden_transitions(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            foundation = self._foundation(Path(temporary))
            manager = TaskLifecycleManager(foundation)
            self.assertIn("Transition Validity: Valid", manager.execute(self._request()).output)
            self.assertIn(
                "Transition Validity: Valid",
                manager.execute(self._request("TSK-OPS-2026-003", "Waiting")).output,
            )
            with self.assertRaisesRegex(TaskLifecycleError, "does not permit Proposed → Completed"):
                manager.execute(self._request(target="Completed", evidence_references=("TEST-RESULT-001",)))

    def test_completed_requires_authoritative_evidence_and_passes_when_recorded(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            foundation = self._foundation(Path(temporary))
            manager = TaskLifecycleManager(foundation)
            with self.assertRaisesRegex(TaskLifecycleError, "recorded Completion Evidence or Evidence"):
                manager.execute(
                    self._request(
                        "TSK-OPS-2026-004",
                        "Completed",
                        evidence_references=("TEST-RESULT-001",),
                    )
                )
            preview = manager.execute(
                self._request(
                    "TSK-OPS-2026-002",
                    "Completed",
                    evidence_references=("TEST-RESULT-001",),
                )
            )
            self.assertIn("Proposed Status: Completed", preview.output)
            applied = manager.execute(
                self._request(
                    "TSK-OPS-2026-002",
                    "Completed",
                    evidence_references=("TEST-RESULT-001",),
                    apply=True,
                    expected_sha256=str(preview.transaction["before_sha256"]),
                )
            )
            self.assertEqual(applied.transaction["final_status"], "Completed")

    def test_apply_changes_only_intended_task_and_records_hashes(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            foundation = self._foundation(Path(temporary))
            source = foundation.resolve_canonical_path(TASK_REGISTER_PATH)
            manager = TaskLifecycleManager(foundation)
            canonical_before = {
                path: hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (
                    foundation.resolve_canonical_path(relative_path)
                    for relative_path in foundation.manifest_entries()
                )
            }
            preview = manager.execute(self._request())
            result = manager.execute(
                self._request(
                    apply=True,
                    expected_sha256=str(preview.transaction["before_sha256"]),
                )
            )
            after = source.read_text(encoding="utf-8")
            self.assertIn("TASK LIFECYCLE APPLIED", result.output)
            self.assertIn("### Status\n\nEvaluating.", after)
            self.assertIn("## TSK-OPS-2026-002 — Validate completion evidence", after)
            self.assertEqual(result.transaction["final_status"], "Evaluating")
            self.assertNotEqual(result.transaction["before_sha256"], result.transaction["after_sha256"])
            evidence = foundation.root / str(result.transaction["transaction_evidence"])
            snapshot = foundation.root / str(result.transaction["before_state_snapshot"])
            self.assertEqual(snapshot.read_bytes(), REGISTER.encode("utf-8"))
            saved = json.loads(evidence.read_text(encoding="utf-8"))
            self.assertTrue(saved["success"])
            self.assertEqual(saved["task_id"], "TSK-OPS-2026-001")
            for path, before_hash in canonical_before.items():
                if path == source:
                    self.assertNotEqual(
                        hashlib.sha256(path.read_bytes()).hexdigest(), before_hash
                    )
                else:
                    self.assertEqual(
                        hashlib.sha256(path.read_bytes()).hexdigest(), before_hash
                    )

    def test_apply_requires_preview_hash_and_concurrent_change_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            foundation = self._foundation(Path(temporary))
            manager = TaskLifecycleManager(foundation)
            with self.assertRaisesRegex(TaskLifecycleError, "requires --expected-sha256"):
                manager.execute(self._request(apply=True))

            preview = manager.execute(self._request())
            source = foundation.resolve_canonical_path(TASK_REGISTER_PATH)

            def concurrent_change(path: Path) -> None:
                path.write_bytes(path.read_bytes() + b"\nConcurrent update.\n")

            guarded = TaskLifecycleManager(foundation, before_write_hook=concurrent_change)
            with self.assertRaisesRegex(TaskLifecycleError, "changed after validation") as raised:
                guarded.execute(
                    self._request(
                        apply=True,
                        expected_sha256=str(preview.transaction["before_sha256"]),
                    )
                )
            self.assertIn(b"Concurrent update.", source.read_bytes())
            snapshot = foundation.root / str(raised.exception.transaction["before_state_snapshot"])
            self.assertTrue(snapshot.is_file())

    def test_write_failure_and_rollback_keep_original_usable(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            foundation = self._foundation(Path(temporary))
            source = foundation.resolve_canonical_path(TASK_REGISTER_PATH)
            before = source.read_bytes()
            preview = TaskLifecycleManager(foundation).execute(self._request())

            def fail_replace(_temporary: str, _target: str) -> None:
                raise OSError("simulated write failure")

            failing = TaskLifecycleManager(foundation, replace_func=fail_replace)
            with self.assertRaisesRegex(TaskLifecycleError, "Atomic Task Register write failed") as raised:
                failing.execute(
                    self._request(
                        apply=True,
                        expected_sha256=str(preview.transaction["before_sha256"]),
                    )
                )
            self.assertEqual(source.read_bytes(), before)
            snapshot = foundation.root / str(raised.exception.transaction["before_state_snapshot"])
            self.assertEqual(snapshot.read_bytes(), before)

            calls = []

            def corrupt_once(_temporary: str, target: str) -> None:
                if not calls:
                    calls.append("corrupted")
                    Path(target).write_bytes(b"corrupted task register")
                else:
                    os.replace(_temporary, target)

            rollback = TaskLifecycleManager(foundation, replace_func=corrupt_once)
            with self.assertRaisesRegex(TaskLifecycleError, "original was restored"):
                rollback.execute(
                    self._request(
                        apply=True,
                        expected_sha256=str(preview.transaction["before_sha256"]),
                    )
                )
            self.assertEqual(source.read_bytes(), before)

    def test_runtime_and_cli_record_preview_and_apply_evidence(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            foundation = self._foundation(root)
            runtime = Runtime(Foundation(foundation.root), runs_root=root / "runs")
            preview = runtime.run_skill("manage-task-lifecycle", task_request=self._request())
            self.assertIn("PREVIEW ONLY", preview.output)
            preview_record = json.loads(preview.record_path.read_text(encoding="utf-8"))
            self.assertFalse(preview_record["transaction"]["success"])
            applied = runtime.run_skill(
                "manage-task-lifecycle",
                task_request=self._request(
                    apply=True,
                    expected_sha256=preview_record["transaction"]["before_sha256"],
                ),
            )
            applied_record = json.loads(applied.record_path.read_text(encoding="utf-8"))
            self.assertTrue(applied_record["transaction"]["success"])
            self.assertEqual(applied_record["transaction"]["run_id"], applied.run_id)

            cli_root = root / "cli"
            cli_root.mkdir()
            other = self._foundation(cli_root)
            output = io.StringIO()
            with redirect_stdout(output):
                exit_code = main(
                    [
                        "--root",
                        str(other.root),
                        "skill",
                        "manage-task-lifecycle",
                        "--task-id",
                        "TSK-OPS-2026-001",
                        "--target-status",
                        "Evaluating",
                        "--reason",
                        "Review the task state before any write.",
                    ]
                )
            self.assertEqual(exit_code, 0)
            self.assertIn("PREVIEW ONLY", output.getvalue())

    def test_archive_snapshot_and_network_boundaries_are_rejected_or_absent(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            foundation = self._foundation(root)
            archive = foundation.root.parent / "archive"
            archive.mkdir()
            (archive / ".git").mkdir()
            with self.assertRaises(FoundationError):
                Foundation(archive)
            snapshot = foundation.root.parent / "snapshot-phase5c"
            snapshot.mkdir()
            (snapshot / ".git").mkdir()
            with self.assertRaises(FoundationError):
                Foundation(snapshot)
            preserved = foundation.root.parent / "pre-canonicalization-source"
            preserved.mkdir()
            (preserved / ".git").mkdir()
            with self.assertRaises(FoundationError):
                Foundation(preserved)
            source = Path(__file__).parents[1] / "amo_os" / "skills" / "manage_task_lifecycle.py"
            content = source.read_text(encoding="utf-8")
            for forbidden in ("requests", "urllib", "socket", "subprocess", "sqlite", "http"):
                self.assertNotIn(forbidden, content)


if __name__ == "__main__":
    unittest.main()
