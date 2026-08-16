"""Deterministic tests for restricted AGT-EXEC-001 coordination."""

import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from amo_os.agents import AgentRequest, ChiefExecutiveAgent
from amo_os.foundation import Foundation
from amo_os.runtime import AgentRunFailed, Runtime
from tests.support import build_foundation


class ChiefExecutiveTests(unittest.TestCase):
    def _foundation(self, temporary: Path) -> Foundation:
        return Foundation(build_foundation(temporary))

    def _request(self, **overrides) -> AgentRequest:
        values = {
            "request_id": "REQ-EXEC-001",
            "requester": "Amo",
            "objective": "Give me the current Amo OS session situation.",
            "operation": "session-brief",
        }
        values.update(overrides)
        return AgentRequest(**values)

    def test_explicit_routes_and_ambiguous_request(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            agent = ChiefExecutiveAgent(self._foundation(Path(temporary)))
            self.assertEqual(agent.plan(self._request()).selected_skill, "prepare-session-start-brief")
            self.assertEqual(agent.plan(self._request(objective="End this session and prepare the handoff.", operation="session-end")).selected_skill, "session-end-handoff")
            self.assertEqual(agent.plan(self._request(objective="Move a task safely.", operation="task-transition", task_id="TSK-OPS-2026-001", target_status="Scheduled", reason="Test only.")).selected_skill, "manage-task-lifecycle")
            self.assertEqual(agent.plan(self._request(objective="Record an Owner decision.", operation="decision-promotion", decision="Amo OS remains local during review.", promotion_target="decision-log", owner_approval_intent="Amo approval is required before any apply.")).selected_skill, "promote-chat-decisions-to-source-of-truth")
            ambiguous = agent.plan(self._request(objective="Please help with the project.", operation=""))
            self.assertEqual(ambiguous.status, "CLARIFICATION REQUIRED")

    def test_authority_refusals_and_unknown_capability(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            agent = ChiefExecutiveAgent(self._foundation(Path(temporary)))
            for objective in (
                "Activate the Internal Systems Auditor",
                "Perform a financial transfer",
                "Edit CURRENT_STATE.md directly",
            ):
                self.assertEqual(agent.plan(self._request(objective=objective, operation="session-brief")).status, "REFUSED")
            self.assertEqual(agent.plan(self._request(objective="Recover Atlas now", operation="session-brief")).status, "CAPABILITY NOT IMPLEMENTED")
            unavailable = agent.plan(self._request(operation="prepare-codex-task", objective="Prepare a Codex task."))
            self.assertEqual(unavailable.status, "CAPABILITY NOT IMPLEMENTED")
            apply = agent.plan(self._request(operation="task-transition", objective="Move a task.", task_id="TSK-OPS-2026-001", target_status="Scheduled", reason="Test only.", apply_requested=True))
            self.assertEqual(apply.status, "APPROVAL REQUIRED")
            self.assertIn("never forwards", apply.message)
            with self.assertRaisesRegex(Exception, "secret"):
                agent.plan(self._request(objective="Use sk-abcdefghijkl for a session brief."))

    def test_manual_read_only_execution_records_actual_skill_evidence(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            foundation = self._foundation(root)
            before = {
                path: hashlib.sha256(foundation.resolve_canonical_path(path).read_bytes()).hexdigest()
                for path in foundation.manifest_entries()
            }
            result = Runtime(foundation, runs_root=root / "runs").run_agent("chief-executive", self._request())
            record = json.loads(result.record_path.read_text(encoding="utf-8"))
            self.assertTrue(result.success)
            self.assertIn("SELECTED SKILL RESULT", result.output)
            self.assertEqual(record["selected_skill"], "prepare-session-start-brief")
            self.assertTrue(record["skill_run_id"])
            after = {
                path: hashlib.sha256(foundation.resolve_canonical_path(path).read_bytes()).hexdigest()
                for path in foundation.manifest_entries()
            }
            self.assertEqual(before, after)
            self.assertTrue((foundation.root / ".amo-os" / "agents").is_dir())

    def test_controlled_write_routes_only_preview_or_proposal(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            foundation = self._foundation(root)
            runtime = Runtime(foundation, runs_root=root / "runs")
            task = runtime.run_agent("chief-executive", self._request(
                objective="Move TSK-OPS-2026-001 from Ready to Scheduled.", operation="task-transition",
                task_id="TSK-OPS-2026-001", target_status="Scheduled", reason="Controlled Agent preview only.",
            ))
            self.assertTrue(task.success)
            self.assertIn("PREVIEW ONLY", task.output)
            decision = runtime.run_agent("chief-executive", self._request(
                request_id="REQ-EXEC-002", objective="Record this Owner decision in the source of truth.", operation="decision-promotion",
                decision="Amo OS remains local and restricted during review.", promotion_target="decision-log",
                owner_approval_intent="Amo approval is required before any apply.",
            ))
            self.assertTrue(decision.success)
            self.assertIn("Result: PROPOSED", decision.output)

    def test_registration_and_failed_execution_are_honest(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            foundation = self._foundation(Path(temporary))
            runtime = Runtime(foundation)
            with self.assertRaises(AgentRunFailed) as unknown:
                runtime.run_agent("arbitrary.module", self._request())
            self.assertIn("Unknown Agent", str(unknown.exception))
            with self.assertRaises(AgentRunFailed) as invalid_request:
                runtime.run_agent("chief-executive", self._request(requester="Someone Else"))
            record = json.loads(invalid_request.exception.record_path.read_text(encoding="utf-8"))
            self.assertFalse(record["success"])
            self.assertEqual(record["error_category"], "execution")
            self.assertEqual(record["objective"], "Give me the current Amo OS session situation.")


if __name__ == "__main__":
    unittest.main()
