"""Functional and lifecycle tests for SKL-OPS-006."""

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from amo_os.foundation import Foundation
from amo_os.runtime import Runtime, SkillRunFailed
from amo_os.session import SessionError, SessionStore
from amo_os.skills.session_end_handoff import session_end_handoff

from tests.support import build_foundation


NOW = datetime(2026, 8, 7, 12, 0, tzinfo=timezone.utc)

CONTROLLED_CONTEXT = {
    "project": "Amo OS Organization",
    "project_id": (
        "N/A — Amo OS Foundation is organizational infrastructure, "
        "not a portfolio project."
    ),
    "session_owner": "Amo",
    "objective": "Implement and validate the Phase 5B manual session lifecycle.",
    "result": "Completed as Planned",
    "work_attempted": [
        "Extended the existing local runtime with explicit session traceability.",
    ],
    "material_changes": [
        "Added session-end-handoff to the explicit implementation map.",
    ],
    "completed_work": [
        "Implemented deterministic session start-to-end linkage.",
        "Ran the controlled local lifecycle test.",
    ],
    "incomplete_work": [
        "Phase 5B remains on its feature branch pending Owner review.",
    ],
    "evidence": [
        "Deterministic unit and safety tests passed.",
        "Real local start and end run records were created.",
    ],
    "decisions": [
        "Owner authorized Phase 5B in the controlling task.",
    ],
    "blockers": [
        "None for the controlled local lifecycle test.",
    ],
    "risks_or_warnings": [
        "Generated handoffs remain non-authoritative evidence.",
        "Business-project recovery remains Unverified / Recovery Pending.",
    ],
    "files_or_branches": [
        "Branch: feat/session-end-handoff.",
        "Generated evidence: .amo-os/runs and .amo-os/sessions.",
    ],
    "stopping_point": (
        "Implementation and local validation are complete on the feature branch; "
        "the branch is not merged into main."
    ),
    "exact_next_action": (
        "Review the Phase 5B evidence and decide whether to authorize Phase 5C."
    ),
    "completion_condition": (
        "Owner records an explicit approval, revision request, or rejection."
    ),
    "source_updates_required": [
        "No automatic source update; Owner review is required.",
    ],
}


def _write_context(path: Path, value=None) -> Path:
    path.write_text(
        json.dumps(value or CONTROLLED_CONTEXT, indent=2) + "\n",
        encoding="utf-8",
    )
    return path


class SessionEndHandoffTests(unittest.TestCase):
    def _open_session(self, temp: Path):
        root = build_foundation(temp)
        store = SessionStore(root, temp / "sessions")
        output = (
            "SESSION START BRIEF\n\n"
            "Primary Objective:\nImplement Phase 5B.\n\n"
            "Exact Next Action:\nRun the controlled lifecycle.\n"
        )
        context = store.start(
            timestamp=NOW,
            timestamp_text="2026-08-07T12:00:00Z",
            start_run_id="RUN-SKL-OPS-001-20260807T120000Z-start001",
            start_run_record=temp / "runs" / "start" / "run.json",
            start_output_path=temp / "runs" / "start" / "output.md",
            start_output=output,
        )
        return root, store, context

    def test_required_handoff_sections_and_session_link_are_present(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            temp = Path(temporary)
            root, store, _ = self._open_session(temp)
            context = store.load_for_end(
                _write_context(temp / "context.json")
            )
            result = session_end_handoff(Foundation(root), NOW, context)

            for section in (
                "Session Identity:",
                "Timestamp:",
                "Work Context:",
                "Material Changes:",
                "Work Not Completed:",
                "Blockers:",
                "Evidence:",
                "Exact Stopping Point:",
                "Exact Next Action:",
            ):
                self.assertIn(section, result.text)
            self.assertIn(context.session_id, result.text)
            self.assertIn(context.start_run_id, result.text)
            self.assertIn("Handoff Status: Ready", result.text)

    def test_missing_context_is_visible_and_never_invented(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            temp = Path(temporary)
            root, _, context = self._open_session(temp)
            result = session_end_handoff(Foundation(root), NOW, context)

            self.assertIn("Unverified — not recorded", result.text)
            self.assertIn("Handoff Status: Draft", result.text)
            self.assertIn("Unverified / Recovery Pending", result.text)
            self.assertIn(
                "Agents: 1 implemented (AGT-EXEC-001, Local / Manual / Restricted); 0 active.",
                result.text,
            )
            self.assertIn(
                "No current financial balance, debt, or reconciliation fact",
                result.text,
            )
            self.assertNotIn("business repositories are recovered", result.text.lower())

    def test_runtime_records_and_closes_one_linked_lifecycle(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            temp = Path(temporary)
            root = build_foundation(temp)
            runtime = Runtime(
                Foundation(root),
                runs_root=temp / "runs",
                sessions_root=temp / "sessions",
                clock=lambda: NOW,
                id_factory=lambda: "fixed001",
            )

            start = runtime.run_skill("prepare-session-start-brief")
            end = runtime.run_skill(
                "session-end-handoff",
                context_file=_write_context(temp / "context.json"),
            )
            record = json.loads(end.record_path.read_text(encoding="utf-8"))
            session_record = json.loads(
                (
                    temp
                    / "sessions"
                    / str(start.session_id)
                    / "session.json"
                ).read_text(encoding="utf-8")
            )

            self.assertTrue(record["success"])
            self.assertEqual(record["skill_id"], "SKL-OPS-006")
            self.assertEqual(record["session_id"], start.session_id)
            self.assertEqual(
                record["related_start_brief_run_id"],
                start.run_id,
            )
            self.assertEqual(session_record["status"], "Closed")
            self.assertEqual(session_record["end_run_id"], end.run_id)
            self.assertEqual(
                session_record["handoff_output_sha256"],
                end.output_sha256,
            )
            self.assertIn("Handoff Status: Ready", end.output)

    def test_draft_handoff_keeps_session_open_for_correction(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            temp = Path(temporary)
            identifiers = iter(("start002", "draft002", "ready002"))
            runtime = Runtime(
                Foundation(build_foundation(temp)),
                runs_root=temp / "runs",
                sessions_root=temp / "sessions",
                clock=lambda: NOW,
                id_factory=lambda: next(identifiers),
            )

            start = runtime.run_skill("prepare-session-start-brief")
            draft = runtime.run_skill("session-end-handoff")
            current = json.loads(
                (temp / "sessions" / "current.json").read_text(encoding="utf-8")
            )
            session_record = json.loads(
                (
                    temp
                    / "sessions"
                    / str(start.session_id)
                    / "session.json"
                ).read_text(encoding="utf-8")
            )

            self.assertIn("Handoff Status: Draft", draft.output)
            self.assertEqual(current["status"], "Open")
            self.assertEqual(session_record["status"], "Open")
            self.assertEqual(
                session_record["last_draft_handoff"]["run_id"],
                draft.run_id,
            )

            ready = runtime.run_skill(
                "session-end-handoff",
                context_file=_write_context(temp / "context.json"),
            )
            self.assertIn("Handoff Status: Ready", ready.output)

    def test_end_without_start_fails_with_evidence(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            temp = Path(temporary)
            runtime = Runtime(
                Foundation(build_foundation(temp)),
                runs_root=temp / "runs",
                sessions_root=temp / "sessions",
                clock=lambda: NOW,
                id_factory=lambda: "fixed001",
            )

            with self.assertRaises(SkillRunFailed) as context:
                runtime.run_skill("session-end-handoff")

            record = json.loads(
                context.exception.record_path.read_text(encoding="utf-8")
            )
            self.assertFalse(record["success"])
            self.assertIn("Current session pointer is missing", record["error_summary"])

    def test_secret_like_context_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            temp = Path(temporary)
            root, store, _ = self._open_session(temp)
            unsafe = dict(CONTROLLED_CONTEXT)
            unsafe["evidence"] = ["ghp_1234567890abcdefghijklmnop"]

            with self.assertRaisesRegex(
                SessionError,
                "secret-like value",
            ):
                store.load_for_end(_write_context(temp / "unsafe.json", unsafe))

    def test_lifecycle_does_not_modify_canonical_foundation(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            temp = Path(temporary)
            root = build_foundation(temp)
            foundation = Foundation(root)
            paths = sorted(
                foundation.resolve_canonical_path(path)
                for path in foundation.manifest_entries()
            )
            before = {
                path: hashlib.sha256(path.read_bytes()).hexdigest()
                for path in paths
            }
            runtime = Runtime(
                foundation,
                clock=lambda: NOW,
                id_factory=lambda: "safety02",
            )

            runtime.run_skill("prepare-session-start-brief")
            runtime.run_skill(
                "session-end-handoff",
                context_file=_write_context(temp / "context.json"),
            )

            after = {
                path: hashlib.sha256(path.read_bytes()).hexdigest()
                for path in paths
            }
            self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
