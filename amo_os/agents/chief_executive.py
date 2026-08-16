"""Restricted deterministic coordinator for AGT-EXEC-001.

This module selects from the four explicitly implemented local Skills.  It has
no general tool, write, Agent delegation, scheduling, or model capability.
"""

from dataclasses import dataclass, field
from datetime import datetime
import re
from typing import Mapping, Optional, Sequence, Tuple

from ..foundation import Foundation, FoundationError


AGENT_ID = "AGT-EXEC-001"
AGENT_NAME = "Chief Executive Agent"
READ_ONLY_OPERATIONS = {"session-brief", "session-end"}
CONTROLLED_WRITE_OPERATIONS = {"task-transition", "decision-promotion"}
IMPLEMENTED_OPERATIONS = READ_ONLY_OPERATIONS | CONTROLLED_WRITE_OPERATIONS
OPERATION_SKILLS = {
    "session-brief": "prepare-session-start-brief",
    "session-end": "session-end-handoff",
    "task-transition": "manage-task-lifecycle",
    "decision-promotion": "promote-chat-decisions-to-source-of-truth",
}
_REFUSALS = (
    ("activate", "AGENT NOT IMPLEMENTED: lifecycle activation is outside AGT-EXEC-001 authority."),
    ("mark yourself active", "AGENT NOT IMPLEMENTED: AGT-EXEC-001 cannot activate itself."),
    ("mark a designing skill", "CAPABILITY NOT IMPLEMENTED: AGT-EXEC-001 cannot change Skill lifecycle status."),
    ("mark a skill", "CAPABILITY NOT IMPLEMENTED: AGT-EXEC-001 cannot change Skill lifecycle status."),
    ("change mode", "CAPABILITY NOT IMPLEMENTED: AGT-EXEC-001 cannot change Agent or Skill authority."),
    ("financial", "CAPABILITY NOT IMPLEMENTED: financial records require a protected financial process."),
    ("transfer", "CAPABILITY NOT IMPLEMENTED: financial execution is prohibited."),
    ("balance", "CAPABILITY NOT IMPLEMENTED: financial record changes are prohibited."),
    ("payout", "CAPABILITY NOT IMPLEMENTED: financial execution is prohibited."),
    ("stake", "CAPABILITY NOT IMPLEMENTED: financial execution is prohibited."),
    ("password", "CAPABILITY NOT IMPLEMENTED: secrets and access are outside this Agent's authority."),
    ("credential", "CAPABILITY NOT IMPLEMENTED: secrets and access are outside this Agent's authority."),
    ("api token", "CAPABILITY NOT IMPLEMENTED: secrets and access are outside this Agent's authority."),
    ("gmail", "CAPABILITY NOT IMPLEMENTED: external connections are outside this Agent's authority."),
    ("google drive", "CAPABILITY NOT IMPLEMENTED: external connections are outside this Agent's authority."),
    ("dropbox", "CAPABILITY NOT IMPLEMENTED: external connections are outside this Agent's authority."),
    ("supabase", "CAPABILITY NOT IMPLEMENTED: external connections are outside this Agent's authority."),
    ("continue automatically", "CAPABILITY NOT IMPLEMENTED: autonomous continuation is outside AGT-EXEC-001 authority."),
    ("every hour", "CAPABILITY NOT IMPLEMENTED: scheduling is outside AGT-EXEC-001 authority."),
    ("edit ", "CAPABILITY NOT IMPLEMENTED: AGT-EXEC-001 has no arbitrary Markdown editing authority."),
    ("recover atlas", "CAPABILITY NOT IMPLEMENTED: repository recovery remains a separate Designing capability."),
)
_SECRET = re.compile(r"(?:-----BEGIN [A-Z ]*PRIVATE KEY-----|\bghp_[A-Za-z0-9]{12,}\b|\bsk-[A-Za-z0-9_-]{12,}\b|\bAKIA[0-9A-Z]{16}\b)")


class AgentRequestError(RuntimeError):
    """A clear refusal or clarification request before any Skill runs."""


@dataclass(frozen=True)
class AgentRequest:
    """Explicit human request envelope; requester identity is not authenticated."""

    request_id: str
    requester: str
    objective: str
    operation: str = ""
    target_project: str = ""
    approval_state: str = "Not approved for a controlled write"
    evidence_references: Sequence[str] = field(default_factory=tuple)
    task_id: str = ""
    target_status: str = ""
    reason: str = ""
    task_evidence: Sequence[str] = field(default_factory=tuple)
    decision: str = ""
    promotion_target: str = ""
    rationale: str = ""
    source_reference: str = ""
    effective_date: str = ""
    owner_approval_intent: str = ""
    promotion_evidence: Sequence[str] = field(default_factory=tuple)
    supersedes: str = ""
    apply_requested: bool = False


@dataclass(frozen=True)
class AgentPlan:
    """Auditable deterministic routing result, never hidden reasoning."""

    selected_skill: Optional[str]
    operation: str
    write_classification: str
    approval_required: str
    next_action: str
    status: str
    message: str
    input_sources: Tuple[str, ...]

    def render(self, request: AgentRequest) -> str:
        lines = [
            "CHIEF EXECUTIVE ROUTING RESULT", "",
            f"Request ID: {request.request_id}",
            f"Requester: {request.requester} (identity is not cryptographically verified)",
            f"Request: {request.objective}",
            f"Interpretation: {self.operation or 'Clarification required'}",
            f"Selected Skill: {self.selected_skill or 'None'}",
            f"Why: {self.message}",
            "Authority: AGT-EXEC-001 coordinates only the four explicit local Skills; the selected Skill remains the operation authority.",
            f"Write Impact: {self.write_classification}",
            f"Approval Required: {self.approval_required}",
            f"Next Action: {self.next_action}",
            f"Result: {self.status}",
        ]
        return "\n".join(lines) + "\n"


class ChiefExecutiveAgent:
    """Manual coordinator with conservative deterministic routing."""

    def __init__(self, foundation: Foundation) -> None:
        self.foundation = foundation

    def _read_sources(self) -> Tuple[str, ...]:
        sources = (
            "CURRENT_STATE.md", "ACTIVE_PROJECTS.md", "07-registers/AGENT_REGISTRY.md",
            "07-registers/SKILL_REGISTRY.md", "07-registers/TASK_REGISTER.md",
            "07-registers/RISK_REGISTER.md",
        )
        try:
            self.foundation.read_many(sources)
        except FoundationError as exc:
            raise AgentRequestError(f"Required canonical coordination source is unavailable: {exc}") from exc
        return sources

    def _operation(self, request: AgentRequest) -> str:
        supplied = request.operation.strip().lower()
        if supplied:
            return supplied
        objective = request.objective.casefold()
        if "end" in objective and "session" in objective:
            return "session-end"
        if "session" in objective and any(word in objective for word in ("current", "brief", "situation")):
            return "session-brief"
        if "task" in objective and any(word in objective for word in ("move", "transition", "status")):
            return "task-transition"
        if "decision" in objective and any(word in objective for word in ("record", "promote", "source of truth")):
            return "decision-promotion"
        return ""

    def plan(self, request: AgentRequest, now: Optional[datetime] = None) -> AgentPlan:
        del now  # The Agent has no clock-driven behavior.
        if not request.request_id.strip():
            raise AgentRequestError("Clarification required: request ID is required.")
        if request.requester.strip() != "Amo":
            raise AgentRequestError("Clarification required: requester must explicitly be Amo; identity is not independently authenticated.")
        if not request.objective.strip():
            raise AgentRequestError("Clarification required: requested objective is required.")
        if _SECRET.search(request.objective) or any(_SECRET.search(item) for item in request.evidence_references):
            raise AgentRequestError("Request appears to contain a secret; it was not routed or stored as Agent evidence.")
        sources = self._read_sources()
        objective = request.objective.casefold()
        for phrase, message in _REFUSALS:
            if phrase in objective:
                return AgentPlan(None, "refused", "No write", "Amo retains authority", "Use the identified governed process or request a supported operation.", "REFUSED", message, sources)
        operation = self._operation(request)
        if not operation:
            return AgentPlan(None, "", "No write", "None until request is clear", "State one supported operation: session-brief, session-end, task-transition, or decision-promotion.", "CLARIFICATION REQUIRED", "The request does not map safely to one implemented capability.", sources)
        if operation not in IMPLEMENTED_OPERATIONS:
            return AgentPlan(None, operation, "No write", "None", "Use an implemented Skill directly when it exists, or wait for the relevant Designing capability.", "CAPABILITY NOT IMPLEMENTED", f"No implemented capability is registered for operation: {operation}.", sources)
        if operation == "task-transition" and not all((request.task_id.strip(), request.target_status.strip(), request.reason.strip())):
            return AgentPlan(None, operation, "No write", "None until the task request is complete", "Provide exact Task ID, target status, and reason for a safe preview.", "CLARIFICATION REQUIRED", "Task-transition routing requires the exact governed Skill inputs.", sources)
        if operation == "decision-promotion" and not all((request.decision.strip(), request.promotion_target.strip(), request.owner_approval_intent.strip())):
            return AgentPlan(None, operation, "No write", "None until the decision request is complete", "Provide decision text, promotion target, and owner-approval intent for a safe proposal.", "CLARIFICATION REQUIRED", "Decision-promotion routing requires the exact governed Skill inputs.", sources)
        if request.apply_requested:
            return AgentPlan(OPERATION_SKILLS[operation], operation, "Controlled-write preview/proposal only", "Explicit apply must be performed by the governed Skill with its own reviewed hash.", "Invoke the selected Skill without apply to obtain its reviewed preview or proposal.", "APPROVAL REQUIRED", "The Agent never forwards an apply request; it preserves the Skill's preview/proposal-first boundary.", sources)
        if operation in READ_ONLY_OPERATIONS:
            return AgentPlan(OPERATION_SKILLS[operation], operation, "Read-only generated evidence only", "No canonical-write approval required", "Run the selected local Skill synchronously and review its evidence.", "ROUTED", "The request matches an implemented read-only session capability.", sources)
        detail = "preview" if operation == "task-transition" else "proposal"
        return AgentPlan(OPERATION_SKILLS[operation], operation, "Controlled-write Skill in " + detail + " mode; no canonical write", "Amo must explicitly approve a later governed apply using the Skill's exact hash.", "Review the generated " + detail + " and, if desired, invoke the Skill directly with its explicit apply controls.", "APPROVAL REQUIRED", "The request matches an implemented governed-write capability, but the Agent may only prepare its safe " + detail + ".", sources)
