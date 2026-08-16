"""Deterministic safety tests for controlled SKL-GOV-001 promotion."""

import hashlib
import json
import os
from pathlib import Path
import tempfile
import unittest

from amo_os.cli import main
from amo_os.foundation import Foundation
from amo_os.runtime import Runtime, SkillRunFailed
from amo_os.skills.promote_chat_decisions import (
    ACTIVE_PROJECTS_PATH,
    CURRENT_STATE_PATH,
    DECISION_LOG_PATH,
    DecisionPromotionError,
    DecisionPromotionManager,
    DecisionPromotionRequest,
)
from tests.support import build_foundation


class DecisionPromotionTests(unittest.TestCase):
    def _foundation(self, temporary: Path) -> Foundation:
        return Foundation(build_foundation(temporary))

    def _request(self, **overrides) -> DecisionPromotionRequest:
        values = {
            "decision": "Amo OS local runtime remains restricted during the next review.",
            "target": "current-state",
            "rationale": "The current Foundation has no approved external connections.",
            "source_reference": "Owner review 2026-08-16",
            "owner_approval_intent": "Amo explicit approval will be supplied before apply.",
        }
        values.update(overrides)
        return DecisionPromotionRequest(**values)

    def test_valid_explicit_decision_proposes_without_canonical_writes(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            foundation = self._foundation(Path(temporary))
            paths = [
                foundation.resolve_canonical_path(DECISION_LOG_PATH),
                foundation.resolve_canonical_path(CURRENT_STATE_PATH),
            ]
            before = {path: path.read_bytes() for path in paths}

            result = DecisionPromotionManager(foundation).execute(self._request())

            self.assertIn("DECISION PROMOTION PROPOSAL", result.output)
            self.assertIn("Proposal Hash:", result.output)
            self.assertIn("Exact Patch:", result.output)
            self.assertEqual({path: path.read_bytes() for path in paths}, before)
            self.assertFalse(result.transaction["success"])
            self.assertEqual(len(result.transaction["affected_files"]), 2)

    def test_target_and_authority_boundaries_fail_closed(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            manager = DecisionPromotionManager(self._foundation(Path(temporary)))
            for target in ("archive/DECISION_LOG.md", ".amo-os/runs/x", "snapshot-phase/DECISION_LOG.md", "ambiguous.md"):
                with self.assertRaisesRegex(DecisionPromotionError, "target|authority"):
                    manager.execute(self._request(target=target))

    def test_apply_requires_exact_proposal_hash_and_detects_stale_content(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            foundation = self._foundation(Path(temporary))
            manager = DecisionPromotionManager(foundation)
            proposal = manager.execute(self._request())
            with self.assertRaisesRegex(DecisionPromotionError, "requires --proposal-hash"):
                manager.execute(self._request(apply=True))
            with self.assertRaisesRegex(DecisionPromotionError, "does not match"):
                manager.execute(self._request(apply=True, proposal_hash="not-the-proposal"))
            source = foundation.resolve_canonical_path(CURRENT_STATE_PATH)
            source.write_bytes(source.read_bytes() + b"\nConcurrent change.\n")
            with self.assertRaisesRegex(DecisionPromotionError, "Proposal hash does not match"):
                manager.execute(self._request(apply=True, proposal_hash=str(proposal.transaction["proposal_hash"])))

    def test_valid_apply_updates_log_and_target_together_with_evidence(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            foundation = self._foundation(Path(temporary))
            manager = DecisionPromotionManager(foundation)
            proposal = manager.execute(self._request())
            result = manager.execute(self._request(apply=True, proposal_hash=str(proposal.transaction["proposal_hash"])))
            log = foundation.resolve_canonical_path(DECISION_LOG_PATH)
            state = foundation.resolve_canonical_path(CURRENT_STATE_PATH)
            self.assertIn("DECISION PROMOTION APPLIED", result.output)
            self.assertIn("Controlled Decision Promotion", log.read_text(encoding="utf-8"))
            self.assertIn("Owner-Approved Current-State Decisions", state.read_text(encoding="utf-8"))
            self.assertTrue(result.transaction["success"])
            evidence = foundation.root / str(result.transaction["transaction_evidence"])
            record = json.loads(evidence.read_text(encoding="utf-8"))
            self.assertTrue(record["success"])
            self.assertEqual(set(record["before_sha256"]), {DECISION_LOG_PATH, CURRENT_STATE_PATH})
            self.assertEqual(hashlib.sha256(log.read_bytes()).hexdigest(), record["after_sha256"][DECISION_LOG_PATH])

    def test_routing_truth_and_conflict_controls_refuse_unsafe_promotion(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            manager = DecisionPromotionManager(self._foundation(Path(temporary)))
            cases = (
                ("Task TSK-OPS-2026-001 is completed", "manage-task-lifecycle"),
                ("Activate the Chief Executive Agent", "lifecycle process"),
                ("Record a financial transaction", "financial-record process"),
                ("Change the API key access", "secrets and access-control"),
                ("The Atlas production database has been fully recovered", "factual verification claim"),
            )
            for decision, message in cases:
                with self.assertRaisesRegex(DecisionPromotionError, message):
                    manager.execute(self._request(decision=decision))
            with self.assertRaisesRegex(DecisionPromotionError, "contradicts"):
                manager.execute(self._request(decision="Tarane is the first project to recover.", target="active-projects"))

    def test_evidence_backed_and_superseded_decision_is_traceable(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            foundation = self._foundation(Path(temporary))
            manager = DecisionPromotionManager(foundation)
            request = self._request(
                decision="The verified local test suite passed for the reviewed Foundation.",
                target="decision-log",
                evidence_references=("TEST-LOCAL-001",),
                supersedes="DEC-ORG-001",
            )
            proposal = manager.execute(request)
            applied = manager.execute(self._request(
                decision=request.decision, target=request.target, rationale=request.rationale,
                source_reference=request.source_reference, owner_approval_intent=request.owner_approval_intent,
                evidence_references=request.evidence_references, supersedes=request.supersedes,
                apply=True, proposal_hash=str(proposal.transaction["proposal_hash"]),
            ))
            content = foundation.resolve_canonical_path(DECISION_LOG_PATH).read_text(encoding="utf-8")
            self.assertIn("DEC-ORG-001", content)
            self.assertIn("TEST-LOCAL-001", content)
            self.assertTrue(applied.transaction["success"])

    def test_atomic_failures_roll_back_without_partial_promotion(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            foundation = self._foundation(Path(temporary))
            request = self._request()
            proposal = DecisionPromotionManager(foundation).execute(request)
            before = {
                path: path.read_bytes()
                for path in (
                    foundation.resolve_canonical_path(DECISION_LOG_PATH),
                    foundation.resolve_canonical_path(CURRENT_STATE_PATH),
                )
            }
            calls = []

            def fail_second(temporary_name: str, target: str) -> None:
                calls.append(target)
                if len(calls) == 2:
                    raise OSError("simulated second authoritative write failure")
                os.replace(temporary_name, target)

            manager = DecisionPromotionManager(foundation, replace_func=fail_second)
            with self.assertRaisesRegex(DecisionPromotionError, "rollback restored") as raised:
                manager.execute(self._request(apply=True, proposal_hash=str(proposal.transaction["proposal_hash"])))
            self.assertEqual({path: path.read_bytes() for path in before}, before)
            snapshots = raised.exception.transaction["before_state_snapshots"]
            self.assertEqual(len(snapshots), 2)

    def test_runtime_and_cli_record_proposal_without_applying(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            foundation = self._foundation(root)
            runtime = Runtime(foundation, runs_root=root / "runs")
            request = self._request()
            result = runtime.run_skill("promote-chat-decisions-to-source-of-truth", decision_request=request)
            self.assertIn("PROPOSED", result.output)
            record = json.loads(result.record_path.read_text(encoding="utf-8"))
            self.assertEqual(record["skill_id"], "SKL-GOV-001")
            output_root = root / "cli"
            output_root.mkdir()
            other = self._foundation(output_root)
            status = main([
                "--root", str(other.root), "skill", "promote-chat-decisions-to-source-of-truth",
                "--decision", "Amo OS local runtime remains restricted during the next review.",
                "--promotion-target", "current-state", "--owner-approval-intent", "Amo approval pending explicit apply.",
            ])
            self.assertEqual(status, 0)


if __name__ == "__main__":
    unittest.main()
