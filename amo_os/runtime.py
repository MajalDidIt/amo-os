"""Manual, local, explicitly mapped Skill execution."""

from dataclasses import dataclass, replace
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
from typing import Callable, Dict, Optional
import uuid

from .foundation import Foundation
from .llm import AdvisoryRouter
from .registry import RegistryError, RegistryReader
from .session import SessionContext, SessionError, SessionStore
from .agents import (
    AgentPlan,
    AgentRequest,
    AuditorPlan,
    AuditorRequest,
    ChiefExecutiveAgent,
    InternalSystemsAuditor,
)
from .skills import (
    AuditCompletionClaimRequest,
    SkillOutput,
    TaskLifecycleRequest,
    DecisionPromotionRequest,
    manage_task_lifecycle,
    promote_chat_decisions,
    audit_completion_claim,
    prepare_session_start_brief,
    session_end_handoff,
)


SkillImplementation = Callable[
    [Foundation, Optional[datetime], Optional[SessionContext]],
    SkillOutput,
]
AgentImplementation = Callable[[Foundation, Optional[datetime], object], object]


def _prepare_session_start(
    foundation: Foundation,
    now: Optional[datetime],
    session: Optional[SessionContext],
) -> SkillOutput:
    return prepare_session_start_brief(foundation, now)


def _manage_task_lifecycle(
    foundation: Foundation,
    now: Optional[datetime],
    request: object,
) -> SkillOutput:
    return manage_task_lifecycle(foundation, now, request)


def _promote_chat_decisions(
    foundation: Foundation,
    now: Optional[datetime],
    request: object,
) -> SkillOutput:
    return promote_chat_decisions(foundation, now, request)


def _chief_executive(
    foundation: Foundation,
    now: Optional[datetime],
    request: AgentRequest,
) -> AgentPlan:
    return ChiefExecutiveAgent(foundation).plan(request, now)


def _internal_systems_auditor(
    foundation: Foundation,
    now: Optional[datetime],
    request: AuditorRequest,
) -> AuditorPlan:
    return InternalSystemsAuditor(foundation).plan(request, now)

IMPLEMENTATIONS: Dict[str, SkillImplementation] = {
    "prepare-session-start-brief": _prepare_session_start,
    "session-end-handoff": session_end_handoff,
    "manage-task-lifecycle": _manage_task_lifecycle,
    "promote-chat-decisions-to-source-of-truth": _promote_chat_decisions,
    "audit-completion-claim": audit_completion_claim,
}

AGENT_IMPLEMENTATIONS: Dict[str, AgentImplementation] = {
    "Chief Executive Agent": _chief_executive,
    "Internal Systems Auditor": _internal_systems_auditor,
}
AGENT_COMMAND_ALIASES = {
    "chief-executive": "Chief Executive Agent",
    "internal-systems-auditor": "Internal Systems Auditor",
}


class SkillRunFailed(RuntimeError):
    """Raised after an honest failure record has been written."""

    def __init__(self, message: str, record_path: Optional[Path]) -> None:
        super().__init__(message)
        self.record_path = record_path


class AgentRunFailed(RuntimeError):
    """Raised after a restricted Agent failure record has been written."""

    def __init__(self, message: str, record_path: Optional[Path]) -> None:
        super().__init__(message)
        self.record_path = record_path


@dataclass(frozen=True)
class SkillRunResult:
    """Successful manual Skill invocation."""

    run_id: str
    output: str
    output_path: Path
    record_path: Path
    output_sha256: str
    session_id: Optional[str]
    related_start_brief_run_id: Optional[str]


@dataclass(frozen=True)
class AgentRunResult:
    """One synchronous manual Agent execution and its evidence."""

    run_id: str
    output: str
    output_path: Path
    record_path: Path
    success: bool


def _utc_now() -> datetime:
    return datetime.now(timezone.utc)


class Runtime:
    """Restricted local runtime with no autonomous trigger or dynamic loading."""

    def __init__(
        self,
        foundation: Foundation,
        implementations: Optional[Dict[str, SkillImplementation]] = None,
        runs_root: Optional[Path] = None,
        sessions_root: Optional[Path] = None,
        advisory_router: Optional[AdvisoryRouter] = None,
        clock: Callable[[], datetime] = _utc_now,
        id_factory: Callable[[], str] = lambda: uuid.uuid4().hex[:8],
    ) -> None:
        self.foundation = foundation
        self.implementations = dict(
            IMPLEMENTATIONS if implementations is None else implementations
        )
        self.runs_root = Path(
            runs_root or (foundation.root / ".amo-os" / "runs")
        ).resolve()
        self.session_store = SessionStore(foundation.root, sessions_root)
        self.advisory_router = advisory_router
        self.clock = clock
        self.id_factory = id_factory

    def run_agent(
        self,
        agent_name: str,
        agent_request: object,
    ) -> AgentRunResult:
        """Run one explicitly mapped Agent; no background continuation exists."""

        timestamp = self.clock().astimezone(timezone.utc)
        timestamp_text = timestamp.isoformat().replace("+00:00", "Z")
        entry = None
        error_summary = None
        try:
            registry = RegistryReader(self.foundation)
            canonical_name = AGENT_COMMAND_ALIASES.get(agent_name, agent_name)
            entry = registry.agent(canonical_name)
            specification_path = registry.validate_agent_specification(entry)
            implementation = AGENT_IMPLEMENTATIONS.get(entry.name)
            if implementation is None:
                raise RegistryError(
                    f"Agent has no explicit implementation mapping: {entry.name}"
                )
            if entry.status != "Implemented":
                raise RegistryError(
                    f"Agent is not Implemented in the Registry: {entry.name}"
                )
        except Exception as exc:
            error_summary = str(exc)
            specification_path = "Unverified"
            implementation = None

        agent_id = entry.identifier if entry else "UNVERIFIED"
        run_id = f"RUN-{agent_id}-{timestamp.strftime('%Y%m%dT%H%M%SZ')}-{self.id_factory()}"
        run_directory = (self.foundation.root / ".amo-os" / "agents" / run_id).resolve()
        try:
            run_directory.mkdir(parents=True, exist_ok=False)
        except OSError as exc:
            reason = exc.strerror or str(exc)
            raise AgentRunFailed(
                f"Cannot create local Agent evidence under {run_directory.parent}: {reason}", None
            ) from exc
        output_path = run_directory / "output.md"
        record_path = run_directory / "agent.json"
        record = {
            "agent_run_id": run_id,
            "agent_id": agent_id,
            "agent_name": agent_name,
            "timestamp": timestamp_text,
            "request_id": getattr(agent_request, "request_id", "Unverified"),
            "requester": getattr(agent_request, "requester", "Unverified"),
            "objective": (
                "[REDACTED: possible secret]"
                if any(marker in getattr(agent_request, "objective", "") for marker in ("ghp_", "sk-", "AKIA", "PRIVATE KEY"))
                else getattr(agent_request, "objective", "Unverified")
            ),
            "target_project": getattr(agent_request, "target_project", "") or None,
            "approval_state": getattr(agent_request, "approval_state", "Read-only audit only"),
            "specification_path": specification_path,
            "selected_skill": None,
            "skill_run_id": None,
            "read_write_classification": None,
            "result": "FAIL",
            "success": False,
            "error_category": "startup" if error_summary else None,
            "error_summary": error_summary,
            "runtime_mode": "Local / Manual / Restricted",
            "external_connections": "None",
            "automation": "None",
            "persistent_memory": "None",
            "llm_advisory": "Not requested",
            "llm_authority": "None",
            "model_direct_write_authority": "None",
        }
        if isinstance(agent_request, AuditorRequest):
            record.update({
                "audit_id": agent_request.audit_id,
                "claim": agent_request.claim,
                "evidence_references": list(agent_request.evidence_references),
                "audit_result": None,
                "missing_evidence": None,
                "conflicts": None,
                "recommendation": None,
            })
        if implementation is None:
            record_path.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            raise AgentRunFailed(error_summary or "Agent execution refused.", record_path)
        plan = None
        try:
            if entry and entry.name == "Chief Executive Agent":
                plan = ChiefExecutiveAgent(
                    self.foundation, advisory_router=self.advisory_router
                ).plan(agent_request, timestamp)
            else:
                plan = implementation(self.foundation, timestamp, agent_request)
            output = plan.render(agent_request)
            skill_result = None
            if plan.selected_skill and plan.status in {"ROUTED", "APPROVAL REQUIRED"}:
                if plan.operation == "session-brief":
                    skill_result = self.run_skill(plan.selected_skill)
                elif plan.operation == "session-end":
                    skill_result = self.run_skill(plan.selected_skill)
                elif plan.operation == "task-transition":
                    skill_result = self.run_skill(
                        plan.selected_skill,
                        task_request=TaskLifecycleRequest(
                            task_id=agent_request.task_id,
                            target_status=agent_request.target_status,
                            reason=agent_request.reason,
                            evidence_references=tuple(agent_request.task_evidence),
                            apply=False,
                        ),
                    )
                elif plan.operation == "decision-promotion":
                    skill_result = self.run_skill(
                        plan.selected_skill,
                        decision_request=DecisionPromotionRequest(
                            decision=agent_request.decision,
                            target=agent_request.promotion_target,
                            rationale=agent_request.rationale,
                            source_reference=agent_request.source_reference,
                            effective_date=agent_request.effective_date,
                            owner_approval_intent=agent_request.owner_approval_intent,
                            evidence_references=tuple(agent_request.promotion_evidence),
                            supersedes=agent_request.supersedes,
                            apply=False,
                        ),
                    )
                elif plan.operation == "audit-completion-claim":
                    assert isinstance(agent_request, AuditorRequest)
                    skill_result = self.run_skill(
                        plan.selected_skill,
                        audit_request=agent_request.to_skill_request(),
                    )
            if skill_result is not None:
                output += "\nSELECTED SKILL RESULT\n\n" + skill_result.output
            output_path.write_text(output, encoding="utf-8")
            success = plan.status in {"ROUTED", "APPROVAL REQUIRED"}
            record.update({
                "selected_skill": plan.selected_skill,
                "skill_run_id": skill_result.run_id if skill_result else None,
                "read_write_classification": getattr(
                    plan, "write_classification", "Read-only generated audit evidence only"
                ),
                "result": plan.status,
                "success": success,
                "error_category": None if success else "refused_or_unavailable",
                "error_summary": None if success else plan.message,
            })
            if isinstance(agent_request, AgentRequest) and plan.advisory:
                advisory = plan.advisory
                recommendation = advisory.recommendation
                record.update({
                    "llm_advisory": "Requested",
                    "advisory_request_id": advisory.request_id,
                    "advisory_provider": advisory.provider,
                    "advisory_model_identifier": advisory.model_identifier,
                    "advisory_locality": advisory.locality,
                    "advisory_context_categories": list(advisory.context_categories),
                    "advisory_response_schema_valid": advisory.response_schema_valid,
                    "advisory_recommended_action": recommendation.recommended_action if recommendation else None,
                    "advisory_recommended_skill": recommendation.recommended_skill if recommendation else None,
                    "advisory_authority_validation": advisory.authority_validation,
                    "advisory_final_routing_result": plan.status,
                    "advisory_failure_category": advisory.failure_category or None,
                })
            if isinstance(agent_request, AuditorRequest):
                audit_text = skill_result.output if skill_result else ""

                def audit_section(label: str, next_labels: tuple[str, ...]) -> str:
                    marker = f"{label}:\n"
                    if marker not in audit_text:
                        return "Unverified"
                    value = audit_text.split(marker, 1)[1]
                    for next_label in next_labels:
                        for separator in (
                            f"\n{next_label}:\n",
                            f"\n{next_label}: ",
                        ):
                            value = value.split(separator, 1)[0]
                    return value.strip()

                def audit_line(label: str) -> str:
                    marker = f"{label}: "
                    if marker not in audit_text:
                        return "Unverified"
                    return audit_text.split(marker, 1)[1].splitlines()[0].strip()

                record.update({
                    "audit_result": audit_line("Result"),
                    "missing_evidence": audit_section("Missing Evidence", ("Conflicts",)),
                    "conflicts": audit_section("Conflicts", ("Result",)),
                    "recommendation": audit_line("Recommended Corrective Action"),
                })
            record_path.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            return AgentRunResult(run_id, output, output_path, record_path, success)
        except Exception as exc:
            record["error_category"] = "execution"
            record["error_summary"] = str(exc)
            if plan is not None:
                record.update({
                    "selected_skill": getattr(plan, "selected_skill", None),
                    "read_write_classification": getattr(
                        plan, "write_classification", "Read-only generated audit evidence only"
                    ),
                    "result": getattr(plan, "status", "FAIL"),
                })
                if isinstance(agent_request, AgentRequest) and getattr(plan, "advisory", None):
                    advisory = plan.advisory
                    recommendation = advisory.recommendation
                    record.update({
                        "llm_advisory": "Requested",
                        "advisory_request_id": advisory.request_id,
                        "advisory_provider": advisory.provider,
                        "advisory_model_identifier": advisory.model_identifier,
                        "advisory_locality": advisory.locality,
                        "advisory_context_categories": list(advisory.context_categories),
                        "advisory_response_schema_valid": advisory.response_schema_valid,
                        "advisory_recommended_action": recommendation.recommended_action if recommendation else None,
                        "advisory_recommended_skill": recommendation.recommended_skill if recommendation else None,
                        "advisory_authority_validation": advisory.authority_validation,
                        "advisory_final_routing_result": getattr(plan, "status", "FAIL"),
                        "advisory_failure_category": advisory.failure_category or None,
                    })
            record_path.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            raise AgentRunFailed(str(exc), record_path) from exc

    def run_skill(
        self,
        skill_name: str,
        context_file: Optional[Path] = None,
        task_request: Optional[TaskLifecycleRequest] = None,
        decision_request: Optional[DecisionPromotionRequest] = None,
        audit_request: Optional[AuditCompletionClaimRequest] = None,
    ) -> SkillRunResult:
        """Run one explicitly mapped Skill and preserve a structured record."""

        timestamp = self.clock().astimezone(timezone.utc)
        timestamp_text = timestamp.isoformat().replace("+00:00", "Z")
        entry = None
        specification_path = "Unverified"
        input_sources = []
        error_summary = None
        session_context: Optional[SessionContext] = None

        try:
            registry = RegistryReader(self.foundation)
            entry = registry.skill(skill_name)
            specification_path = registry.validate_specification(entry)
            implementation = self.implementations.get(entry.name)
            if implementation is None:
                raise RegistryError(
                    f"Skill has no explicit implementation mapping: {entry.name}"
                )
            if context_file is not None and entry.name != "session-end-handoff":
                raise SessionError(
                    "--context-file is supported only for session-end-handoff."
                )
            if task_request is not None and entry.name != "manage-task-lifecycle":
                raise RegistryError(
                    "Task transition arguments are supported only for manage-task-lifecycle."
                )
            if decision_request is not None and entry.name != "promote-chat-decisions-to-source-of-truth":
                raise RegistryError(
                    "Decision-promotion arguments are supported only for promote-chat-decisions-to-source-of-truth."
                )
            if audit_request is not None and entry.name != "audit-completion-claim":
                raise RegistryError(
                    "Audit arguments are supported only for audit-completion-claim."
                )
            if entry.name == "prepare-session-start-brief":
                self.session_store.ensure_can_start()
            elif entry.name == "session-end-handoff":
                session_context = self.session_store.load_for_end(context_file)
            elif entry.name == "manage-task-lifecycle" and task_request is None:
                raise RegistryError(
                    "manage-task-lifecycle requires task transition arguments."
                )
            elif entry.name == "promote-chat-decisions-to-source-of-truth" and decision_request is None:
                raise RegistryError(
                    "promote-chat-decisions-to-source-of-truth requires decision-promotion arguments."
                )
            elif entry.name == "audit-completion-claim" and audit_request is None:
                raise RegistryError(
                    "audit-completion-claim requires explicit audit arguments."
                )
        except Exception as exc:
            error_summary = str(exc)
            implementation = None

        skill_id = entry.identifier if entry else "UNVERIFIED"
        safe_id = skill_id.replace("/", "-")
        run_id = (
            f"RUN-{safe_id}-{timestamp.strftime('%Y%m%dT%H%M%SZ')}-"
            f"{self.id_factory()}"
        )
        run_directory = self.runs_root / run_id
        try:
            run_directory.mkdir(parents=True, exist_ok=False)
        except OSError as exc:
            reason = exc.strerror or str(exc)
            raise SkillRunFailed(
                f"Cannot create local run evidence under {self.runs_root}: {reason}",
                None,
            ) from exc
        output_path = run_directory / "output.md"
        record_path = run_directory / "run.json"

        record = {
            "run_id": run_id,
            "timestamp": timestamp_text,
            "skill_id": skill_id,
            "skill_name": skill_name,
            "skill_status_at_invocation": (
                entry.status if entry else "Unverified"
            ),
            "specification_path": specification_path,
            "input_source_paths": input_sources,
            "success": False,
            "output_location": None,
            "output_sha256": None,
            "error_summary": error_summary,
            "runtime_mode": "Local / Manual / Restricted",
            "external_connections": "None",
            "session_id": (
                session_context.session_id if session_context else None
            ),
            "related_start_brief_run_id": (
                session_context.start_run_id if session_context else None
            ),
            "session_record_location": (
                session_context.session_record_location
                if session_context
                else None
            ),
            "session_context_location": (
                session_context.context_location
                if session_context
                else None
            ),
            "transaction": None,
        }

        if implementation is None:
            record_path.write_text(
                json.dumps(record, indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
            raise SkillRunFailed(error_summary or "Skill execution refused.", record_path)

        try:
            execution_context: object = session_context
            if entry and entry.name == "manage-task-lifecycle":
                assert task_request is not None
                execution_context = replace(task_request, run_id=run_id)
            elif entry and entry.name == "promote-chat-decisions-to-source-of-truth":
                assert decision_request is not None
                execution_context = replace(decision_request, run_id=run_id)
            elif entry and entry.name == "audit-completion-claim":
                assert audit_request is not None
                execution_context = audit_request
            result = implementation(
                self.foundation,
                timestamp,
                execution_context,
            )
            input_sources = list(result.input_sources)
            output_path.write_text(result.text, encoding="utf-8")
            output_hash = hashlib.sha256(
                result.text.encode("utf-8")
            ).hexdigest()
            if entry and entry.name == "prepare-session-start-brief":
                session_context = self.session_store.start(
                    timestamp=timestamp,
                    timestamp_text=timestamp_text,
                    start_run_id=run_id,
                    start_run_record=record_path,
                    start_output_path=output_path,
                    start_output=result.text,
                )
            elif entry and entry.name == "session-end-handoff":
                assert session_context is not None
                handoff_status = (
                    "Ready"
                    if "Handoff Status: Ready" in result.text
                    else "Draft"
                )
                self.session_store.record_end(
                    context=session_context,
                    timestamp_text=timestamp_text,
                    end_run_id=run_id,
                    end_run_record=record_path,
                    output_path=output_path,
                    output_sha256=output_hash,
                    handoff_status=handoff_status,
                )
            record.update(
                {
                    "input_source_paths": input_sources,
                    "success": True,
                    "output_location": str(
                        output_path.relative_to(self.foundation.root)
                        if self.foundation.root in output_path.parents
                        else output_path
                    ),
                    "output_sha256": output_hash,
                    "error_summary": None,
                    "session_id": (
                        session_context.session_id
                        if session_context
                        else None
                    ),
                    "related_start_brief_run_id": (
                        session_context.start_run_id
                        if session_context
                        else None
                    ),
                    "session_record_location": (
                        session_context.session_record_location
                        if session_context
                        else None
                    ),
                    "session_context_location": (
                        session_context.context_location
                        if session_context
                        else None
                    ),
                    "transaction": (
                        dict(result.transaction) if result.transaction else None
                    ),
                }
            )
            record_path.write_text(
                json.dumps(record, indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
            return SkillRunResult(
                run_id=run_id,
                output=result.text,
                output_path=output_path,
                record_path=record_path,
                output_sha256=output_hash,
                session_id=(
                    session_context.session_id if session_context else None
                ),
                related_start_brief_run_id=(
                    session_context.start_run_id
                    if session_context
                    else None
                ),
            )
        except Exception as exc:
            record["input_source_paths"] = input_sources
            record["error_summary"] = str(exc)
            transaction = getattr(exc, "transaction", None)
            if transaction:
                record["transaction"] = dict(transaction)
            record_path.write_text(
                json.dumps(record, indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
            raise SkillRunFailed(str(exc), record_path) from exc
