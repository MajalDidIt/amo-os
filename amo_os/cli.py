"""Beginner-readable CLI for the minimum local Amo OS runtime."""

import argparse
from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional, Sequence

from .foundation import Foundation, FoundationError
from .registry import RegistryError, RegistryReader
from .runtime import AGENT_IMPLEMENTATIONS, AgentRunFailed, IMPLEMENTATIONS, Runtime, SkillRunFailed
from .agents import AgentRequest
from .skills import DecisionPromotionRequest, TaskLifecycleRequest


@dataclass(frozen=True)
class DoctorResult:
    """Structured result for CLI output and deterministic tests."""

    lines: List[str]
    errors: List[str]

    @property
    def ok(self) -> bool:
        return not self.errors


def doctor(foundation: Foundation) -> DoctorResult:
    """Run a real lightweight health check; never hardcode success."""

    errors: List[str] = []
    checks = {
        "Foundation": "FAIL",
        "Current State": "FAIL",
        "Active Projects": "FAIL",
        "Agent Registry": "FAIL",
        "Skill Registry": "FAIL",
        "Implemented Skill Specifications": "FAIL",
        "Implemented Agent Specifications": "FAIL",
        "Canonical Path Boundary": "FAIL",
    }

    try:
        validation = foundation.validate()
        if validation.ok:
            checks["Foundation"] = (
                f"OK ({validation.required_count} required; "
                f"{validation.deferred_count} deferred)"
            )
        else:
            errors.extend(validation.errors)
    except FoundationError as exc:
        errors.append(str(exc))
        validation = None

    for label, alias in (
        ("Current State", "current-state"),
        ("Active Projects", "active-projects"),
        ("Agent Registry", "agent-registry"),
        ("Skill Registry", "skill-registry"),
    ):
        try:
            foundation.read_markdown(alias)
            checks[label] = "OK"
        except FoundationError as exc:
            errors.append(str(exc))

    try:
        registries = RegistryReader(foundation)
        for skill_name in IMPLEMENTATIONS:
            implemented = registries.skill(skill_name)
            if implemented.status != "Implemented":
                errors.append(
                    f"Mapped Skill is not Implemented in the Registry: {skill_name}"
                )
            registries.validate_specification(implemented)
        if not errors:
            checks["Implemented Skill Specifications"] = (
                f"OK ({len(IMPLEMENTATIONS)})"
            )
    except (FoundationError, RegistryError) as exc:
        errors.append(str(exc))

    try:
        registries = RegistryReader(foundation)
        for agent_name in AGENT_IMPLEMENTATIONS:
            implemented = registries.agent(agent_name)
            if implemented.status != "Implemented":
                errors.append(
                    f"Mapped Agent is not Implemented in the Registry: {agent_name}"
                )
            registries.validate_agent_specification(implemented)
        if not errors:
            checks["Implemented Agent Specifications"] = (
                f"OK ({len(AGENT_IMPLEMENTATIONS)})"
            )
    except (FoundationError, RegistryError) as exc:
        errors.append(str(exc))

    try:
        foundation.resolve_canonical_path("CURRENT_STATE.md")
        try:
            foundation.resolve_canonical_path("archive/CURRENT_STATE.md")
        except FoundationError:
            checks["Canonical Path Boundary"] = "OK"
        else:
            errors.append("Archive path was accepted as canonical.")
    except FoundationError as exc:
        errors.append(str(exc))

    lines = ["Amo OS Doctor", ""]
    lines.extend(f"{label}: {value}" for label, value in checks.items())
    lines.extend(
        [
            f"Implemented Skills: {len(IMPLEMENTATIONS)}",
            f"Implemented Agents: {len(AGENT_IMPLEMENTATIONS)}",
            "Active Agents: 0",
            "Runtime Mode: Local / Manual / Restricted",
            "External Connections: None",
            "Automation: None",
            "Persistent Memory: None",
            "",
            f"Result: {'PASS' if not errors else 'FAIL'}",
        ]
    )
    return DoctorResult(lines=lines, errors=errors)


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="python3 -m amo_os",
        description="Minimum local Amo OS runtime",
    )
    parser.add_argument(
        "--root",
        type=Path,
        help="Explicit canonical Foundation repository root",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("doctor", help="Validate local Foundation health")
    skill = subparsers.add_parser("skill", help="Invoke one mapped Skill manually")
    skill.add_argument("skill_name", help="Registered Skill name")
    skill.add_argument(
        "--context-file",
        type=Path,
        help=(
            "Optional explicit JSON work context for session-end-handoff; "
            "copied into ignored generated session evidence"
        ),
    )
    skill.add_argument(
        "--task-id",
        help="Exact Task ID for manage-task-lifecycle, for example TSK-ORG-2026-001.",
    )
    skill.add_argument(
        "--target-status",
        help="Exact canonical Policy status requested for manage-task-lifecycle.",
    )
    skill.add_argument(
        "--reason",
        help="Required plain-language reason for a task transition.",
    )
    skill.add_argument(
        "--evidence",
        action="append",
        default=[],
        help="Evidence reference for a Completed transition; may be repeated.",
    )
    skill.add_argument(
        "--expected-sha256",
        help="Required with --apply; copy the Before SHA-256 from a preview.",
    )
    skill.add_argument(
        "--apply",
        action="store_true",
        help="Explicitly apply a previously previewed task transition.",
    )
    skill.add_argument("--decision", help="Explicit human-supplied decision text for decision promotion.")
    skill.add_argument("--promotion-target", help="Decision-promotion target: decision-log, current-state, or active-projects.")
    skill.add_argument("--rationale", help="Optional concise rationale for decision promotion.")
    skill.add_argument("--source-reference", help="Optional source/context reference; no chat is read automatically.")
    skill.add_argument("--effective-date", help="Optional effective date in YYYY-MM-DD.")
    skill.add_argument("--owner-approval-intent", help="Required human approval intent/reference for decision promotion.")
    skill.add_argument("--promotion-evidence", action="append", default=[], help="Evidence reference for a factual decision claim; may be repeated.")
    skill.add_argument("--supersedes", help="Optional existing Decision ID superseded by this promotion.")
    skill.add_argument("--proposal-hash", help="Required with --apply for decision promotion; copy it from the proposal.")
    agent = subparsers.add_parser("agent", help="Invoke one mapped Agent manually")
    agent.add_argument("agent_name", help="Explicitly mapped Agent name")
    agent.add_argument("--request-id", required=True, help="Stable request ID supplied by the human operator.")
    agent.add_argument("--requester", required=True, help="Must be explicitly Amo; identity is not authenticated.")
    agent.add_argument("--objective", required=True, help="Plain-language objective for deterministic routing.")
    agent.add_argument("--operation", help="session-brief, session-end, task-transition, or decision-promotion.")
    agent.add_argument("--target-project", help="Optional project context; treated as a reference only.")
    agent.add_argument("--approval-state", default="Not approved for a controlled write", help="Visible approval state; does not bypass Skill controls.")
    agent.add_argument("--evidence-reference", action="append", default=[], help="Optional non-secret evidence/context reference; may be repeated.")
    agent.add_argument("--task-id", help="Exact Task ID for a task-transition preview.")
    agent.add_argument("--target-status", help="Exact Policy status for a task-transition preview.")
    agent.add_argument("--reason", help="Reason for a task-transition preview.")
    agent.add_argument("--evidence", action="append", default=[], help="Task evidence reference; may be repeated.")
    agent.add_argument("--decision", help="Decision text for a decision-promotion proposal.")
    agent.add_argument("--promotion-target", help="Decision-promotion target allowlist name.")
    agent.add_argument("--rationale", help="Decision-promotion rationale.")
    agent.add_argument("--source-reference", help="Decision-promotion source/context reference.")
    agent.add_argument("--effective-date", help="Decision-promotion effective date YYYY-MM-DD.")
    agent.add_argument("--owner-approval-intent", help="Decision-promotion owner approval intent/reference.")
    agent.add_argument("--promotion-evidence", action="append", default=[], help="Decision evidence reference; may be repeated.")
    agent.add_argument("--supersedes", help="Decision ID potentially superseded by the proposal.")
    agent.add_argument("--apply", action="store_true", help="Rejected by the Agent; invoke the governed Skill directly for any apply.")
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Run the local CLI and return an honest process status."""

    args = _parser().parse_args(argv)
    try:
        foundation = Foundation(args.root)
        if args.command == "doctor":
            result = doctor(foundation)
            print("\n".join(result.lines))
            if result.errors:
                print("\nProblems:")
                for error in result.errors:
                    print(f"- {error}")
            return 0 if result.ok else 1

        runtime = Runtime(foundation)
        if args.command == "agent":
            agent_request = AgentRequest(
                request_id=args.request_id,
                requester=args.requester,
                objective=args.objective,
                operation=args.operation or "",
                target_project=args.target_project or "",
                approval_state=args.approval_state,
                evidence_references=tuple(args.evidence_reference),
                task_id=args.task_id or "",
                target_status=args.target_status or "",
                reason=args.reason or "",
                task_evidence=tuple(args.evidence),
                decision=args.decision or "",
                promotion_target=args.promotion_target or "",
                rationale=args.rationale or "",
                source_reference=args.source_reference or "",
                effective_date=args.effective_date or "",
                owner_approval_intent=args.owner_approval_intent or "",
                promotion_evidence=tuple(args.promotion_evidence),
                supersedes=args.supersedes or "",
                apply_requested=args.apply,
            )
            try:
                result = runtime.run_agent(args.agent_name, agent_request)
            except AgentRunFailed as exc:
                print(f"Agent: {args.agent_name}")
                print("Result: FAIL")
                print(f"Error: {exc}")
                if exc.record_path:
                    print(f"Agent record: {exc.record_path}")
                return 1
            print(result.output, end="")
            print(f"\nAgent Run ID: {result.run_id}")
            print(f"Agent record: {result.record_path}")
            print("Result: PASS" if result.success else "Result: REFUSED")
            return 0 if result.success else 1

        task_request = None
        decision_request = None
        if args.skill_name == "manage-task-lifecycle":
            task_request = TaskLifecycleRequest(
                task_id=args.task_id or "",
                target_status=args.target_status or "",
                reason=args.reason or "",
                evidence_references=tuple(args.evidence),
                apply=args.apply,
                expected_sha256=args.expected_sha256,
            )
        if args.skill_name == "promote-chat-decisions-to-source-of-truth":
            decision_request = DecisionPromotionRequest(
                decision=args.decision or "",
                target=args.promotion_target or "",
                rationale=args.rationale or "",
                source_reference=args.source_reference or "",
                effective_date=args.effective_date or "",
                owner_approval_intent=args.owner_approval_intent or "",
                evidence_references=tuple(args.promotion_evidence),
                supersedes=args.supersedes or "",
                apply=args.apply,
                proposal_hash=args.proposal_hash,
            )
        try:
            result = runtime.run_skill(
                args.skill_name,
                context_file=args.context_file,
                task_request=task_request,
                decision_request=decision_request,
            )
        except SkillRunFailed as exc:
            print(f"Skill: {args.skill_name}")
            print("Result: FAIL")
            print(f"Error: {exc}")
            if exc.record_path is None:
                print("Run record: Not written because the evidence directory is unavailable")
            else:
                print(f"Run record: {exc.record_path}")
            return 1

        print(result.output, end="")
        print(f"\nRun ID: {result.run_id}")
        if result.session_id:
            print(f"Session ID: {result.session_id}")
        if result.related_start_brief_run_id:
            print(
                "Related start-brief run: "
                f"{result.related_start_brief_run_id}"
            )
        print(f"Run record: {result.record_path}")
        print(f"Output SHA-256: {result.output_sha256}")
        print("Result: PASS")
        return 0
    except (FoundationError, RegistryError) as exc:
        print("Amo OS runtime could not start.")
        print(f"Error: {exc}")
        print("Result: FAIL")
        return 1
