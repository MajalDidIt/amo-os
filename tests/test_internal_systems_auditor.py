"""Phase 6B tests for independent, read-only completion-claim audits."""

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from amo_os.agents import AuditorRequest, InternalSystemsAuditor
from amo_os.foundation import Foundation
from amo_os.runtime import AgentRunFailed, Runtime
from amo_os.skills import AuditCompletionClaimRequest, audit_completion_claim
from tests.support import build_foundation


class InternalSystemsAuditorTests(unittest.TestCase):
    def _foundation(self, temporary: Path) -> Foundation:
        return Foundation(build_foundation(temporary))

    def _request(self, **overrides) -> AuditorRequest:
        values = {
            "request_id": "REQ-AUDIT-001",
            "requester": "Amo",
            "objective": "Audit the stated completion claim using supplied evidence.",
            "audit_id": "AUD-TEST-001",
            "claim": "Phase 5C implementation tests passed.",
            "subject": "Phase 5C implementation",
            "claimed_status": "Passed",
            "evidence_references": (".amo-os/evidence/passed.txt",),
        }
        values.update(overrides)
        return AuditorRequest(**values)

    def _evidence(self, root: Path, name: str, content: str) -> str:
        path = root / ".amo-os" / "evidence" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return str(path.relative_to(root))

    def test_registration_explicit_mapping_and_designing_alternatives(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            foundation = self._foundation(Path(temporary))
            agent = InternalSystemsAuditor(foundation)
            plan = agent.plan(self._request(evidence_references=("07-registers/CHANGE_REGISTER.md",)))
            self.assertEqual(plan.selected_skill, "audit-completion-claim")
            unsupported = agent.plan(self._request(operation="audit-backup-evidence", evidence_references=("07-registers/CHANGE_REGISTER.md",)))
            self.assertEqual(unsupported.status, "CAPABILITY NOT IMPLEMENTED")
            with self.assertRaises(AgentRunFailed):
                Runtime(foundation).run_agent("arbitrary.module", self._request())

    def test_supported_missing_false_status_and_spec_only_claims(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            foundation = self._foundation(root)
            passed = self._evidence(foundation.root, "passed.txt", "Ran 54 tests\nOK\n")
            supported = audit_completion_claim(foundation, None, AuditCompletionClaimRequest(
                audit_id="AUD-TEST-001", claim="Phase tests passed.", subject="Phase tests",
                claimed_status="Passed", evidence_references=(passed,),
            ))
            self.assertIn("Result: Pass", supported.text)
            self.assertIn("Claim Support: SUPPORTED", supported.text)
            agent_run_path = foundation.root / ".amo-os" / "agents" / "RUN-TEST" / "agent.json"
            agent_run_path.parent.mkdir(parents=True, exist_ok=True)
            agent_run_path.write_text('{"success": true}\n', encoding="utf-8")
            agent_run = str(agent_run_path.relative_to(foundation.root))
            implemented_not_active = audit_completion_claim(foundation, None, AuditCompletionClaimRequest(
                audit_id="AUD-TEST-001A", claim="AGT-EXEC-001 is Implemented but not Active.",
                subject="AGT-EXEC-001", claimed_status="Implemented — not Active",
                evidence_references=("07-registers/AGENT_REGISTRY.md", agent_run),
            ))
            self.assertIn("Result: Pass", implemented_not_active.text)
            missing = audit_completion_claim(foundation, None, AuditCompletionClaimRequest(
                audit_id="AUD-TEST-002", claim="A task is complete.", subject="TSK-OPS-2026-001",
                claimed_status="Completed", evidence_references=("07-registers/TASK_REGISTER.md",),
            ))
            self.assertIn("Status Reduction Required", missing.text)
            false_status = audit_completion_claim(foundation, None, AuditCompletionClaimRequest(
                audit_id="AUD-TEST-003", claim="Agent is Active.", subject="AGT-EXEC-001",
                claimed_status="Active", evidence_references=("07-registers/AGENT_REGISTRY.md",),
            ))
            self.assertIn("Status Reduction Required", false_status.text)
            self.assertIn("Implemented", false_status.text)
            spec_only = audit_completion_claim(foundation, None, AuditCompletionClaimRequest(
                audit_id="AUD-TEST-004", claim="Agent implementation is complete.", subject="AGT-AUDIT-001",
                claimed_status="Implemented", evidence_references=("09-agents/internal-systems-auditor/AGENT_SPEC.md",),
            ))
            self.assertIn("More Evidence Required", spec_only.text)

    def test_backup_recovery_task_and_conflict_claims_fail_closed(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            foundation = self._foundation(root)
            backup = audit_completion_claim(foundation, None, AuditCompletionClaimRequest(
                audit_id="AUD-TEST-005", claim="Backup verified.", subject="Foundation archive",
                claimed_status="Verified", evidence_references=("07-registers/CHANGE_REGISTER.md",),
            ))
            self.assertIn("More Evidence Required", backup.text)
            recovery = audit_completion_claim(foundation, None, AuditCompletionClaimRequest(
                audit_id="AUD-TEST-006", claim="Atlas repository recovery is complete.", subject="Atlas repository",
                claimed_status="Recovered", evidence_references=("CURRENT_STATE.md",),
            ))
            self.assertIn("NOT SUPPORTED", recovery.text)
            passing = self._evidence(foundation.root, "conflict-pass.txt", "Result: PASS\n")
            failing = self._evidence(foundation.root, "conflict-fail.txt", "Result: FAIL\n")
            conflict = audit_completion_claim(foundation, None, AuditCompletionClaimRequest(
                audit_id="AUD-TEST-007", claim="Tests passed.", subject="Runtime tests",
                claimed_status="Passed", evidence_references=(passing, failing),
            ))
            self.assertIn("Claim Support: CONFLICT DETECTED", conflict.text)

    def test_manual_agent_execution_records_audit_and_preserves_canonical_bytes(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            foundation = self._foundation(root)
            evidence = self._evidence(foundation.root, "passed.txt", "Ran 54 tests\nOK\n")
            before = {path: hashlib.sha256(foundation.resolve_canonical_path(path).read_bytes()).hexdigest() for path in foundation.manifest_entries()}
            result = Runtime(foundation, clock=lambda: datetime(2026, 8, 16, tzinfo=timezone.utc), id_factory=lambda: "audit001").run_agent(
                "internal-systems-auditor", self._request(evidence_references=(evidence,))
            )
            record = json.loads(result.record_path.read_text(encoding="utf-8"))
            after = {path: hashlib.sha256(foundation.resolve_canonical_path(path).read_bytes()).hexdigest() for path in foundation.manifest_entries()}
            self.assertTrue(result.success)
            self.assertIn("SELECTED SKILL RESULT", result.output)
            self.assertEqual(record["agent_id"], "AGT-AUDIT-001")
            self.assertEqual(record["audit_id"], "AUD-TEST-001")
            self.assertEqual(record["audit_result"], "Pass")
            self.assertEqual(record["conflicts"], "- None detected in reviewed evidence.")
            self.assertEqual(before, after)

    def test_independence_and_human_control_boundaries(self) -> None:
        root = Path(__file__).resolve().parents[1]
        auditor_source = (root / "amo_os" / "agents" / "internal_systems_auditor.py").read_text(encoding="utf-8")
        skill_source = (root / "amo_os" / "skills" / "audit_completion_claim.py").read_text(encoding="utf-8")
        for forbidden in ("ChiefExecutive", "manage_task_lifecycle", "promote_chat_decisions", "write_text", "threading", "asyncio", "schedule"):
            self.assertNotIn(forbidden, auditor_source + skill_source)
        self.assertIn("Amo remains final authority", auditor_source)


if __name__ == "__main__":
    unittest.main()
