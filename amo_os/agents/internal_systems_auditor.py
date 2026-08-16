"""Independent, deterministic, read-only coordinator for AGT-AUDIT-001."""

from dataclasses import dataclass, field
from datetime import datetime
import re
from typing import Optional, Sequence, Tuple

from ..foundation import Foundation, FoundationError
from ..skills.audit_completion_claim import AuditCompletionClaimRequest


AGENT_ID = "AGT-AUDIT-001"
AGENT_NAME = "Internal Systems Auditor"
AUDIT_SKILL = "audit-completion-claim"
_SECRET = re.compile(r"(?:-----BEGIN [A-Z ]*PRIVATE KEY-----|\bghp_[A-Za-z0-9]{12,}\b|\bsk-[A-Za-z0-9_-]{12,}\b|\bAKIA[0-9A-Z]{16}\b)")


class AuditorRequestError(RuntimeError):
    """Raised when a request is unsafe, out of scope, or insufficiently specified."""


@dataclass(frozen=True)
class AuditorRequest:
    """Manual audit mandate; the requester is visible but not authenticated by runtime."""

    request_id: str
    requester: str
    objective: str
    operation: str = ""
    audit_id: str = ""
    claim: str = ""
    subject: str = ""
    claimed_status: str = ""
    evidence_references: Sequence[str] = field(default_factory=tuple)
    completion_criteria: str = ""
    definition_of_done_source: str = ""
    test_evidence: Sequence[str] = field(default_factory=tuple)
    approval_references: Sequence[str] = field(default_factory=tuple)
    commit_references: Sequence[str] = field(default_factory=tuple)
    known_limitations: str = ""

    def to_skill_request(self) -> AuditCompletionClaimRequest:
        return AuditCompletionClaimRequest(
            audit_id=self.audit_id,
            claim=self.claim,
            subject=self.subject,
            claimed_status=self.claimed_status,
            evidence_references=tuple(self.evidence_references),
            completion_criteria=self.completion_criteria,
            definition_of_done_source=self.definition_of_done_source,
            test_evidence=tuple(self.test_evidence),
            approval_references=tuple(self.approval_references),
            commit_references=tuple(self.commit_references),
            known_limitations=self.known_limitations,
        )


@dataclass(frozen=True)
class AuditorPlan:
    """Auditable routing decision with no operational authority."""

    selected_skill: Optional[str]
    operation: str
    status: str
    message: str
    next_action: str
    input_sources: Tuple[str, ...]

    def render(self, request: AuditorRequest) -> str:
        return "\n".join((
            "INTERNAL SYSTEMS AUDITOR ROUTING RESULT", "",
            f"Audit Request: {request.audit_id or request.request_id}",
            f"Claim: {request.claim or request.objective}",
            "Requirement: Evidence must support the claimed result; specifications and narratives alone are insufficient.",
            f"Evidence Reviewed: {', '.join(request.evidence_references) or 'None'}",
            "Missing Evidence: Determined by the selected read-only Skill.",
            "Conflicts: Determined by the selected read-only Skill.",
            f"Result: {self.status}",
            "Severity / Importance: Determined from reviewed evidence; the Auditor has no operational authority.",
            f"Recommended Corrective Action: {self.message}",
            "Owner Action Required: Amo remains final authority; findings cannot auto-fix or change canonical records.",
            f"Next Action: {self.next_action}",
        )) + "\n"


class InternalSystemsAuditor:
    """Independent manual router that exposes only SKL-AUDIT-001."""

    def __init__(self, foundation: Foundation) -> None:
        self.foundation = foundation

    def plan(self, request: AuditorRequest, now: Optional[datetime] = None) -> AuditorPlan:
        del now
        if not request.request_id.strip() or request.requester.strip() != "Amo":
            raise AuditorRequestError("Clarification required: request ID and explicit requester Amo are required.")
        if not request.objective.strip():
            raise AuditorRequestError("Clarification required: a manual audit objective is required.")
        if _SECRET.search(request.objective) or any(_SECRET.search(item) for item in request.evidence_references):
            raise AuditorRequestError("Audit request appears to contain a secret; it was not routed or stored.")
        sources = (
            "CURRENT_STATE.md", "ACTIVE_PROJECTS.md", "07-registers/AGENT_REGISTRY.md",
            "07-registers/SKILL_REGISTRY.md", "07-registers/TASK_REGISTER.md",
            "07-registers/DECISION_LOG.md", "07-registers/CHANGE_REGISTER.md",
        )
        try:
            self.foundation.read_many(sources)
        except FoundationError as exc:
            raise AuditorRequestError(f"Required audit source is unavailable: {exc}") from exc
        operation = request.operation.strip().lower() or "audit-completion-claim"
        if operation != "audit-completion-claim":
            return AuditorPlan(None, operation, "CAPABILITY NOT IMPLEMENTED", "Only SKL-AUDIT-001 is implemented; all other audit Skills remain Designing.", "Use audit-completion-claim for a defined evidence-based claim or wait for separately approved scope.", sources)
        if not all((request.audit_id.strip(), request.claim.strip(), request.subject.strip(), request.claimed_status.strip(), request.evidence_references)):
            return AuditorPlan(None, operation, "INSUFFICIENT EVIDENCE", "The audit mandate lacks the required claim ID, claim, subject, status, or evidence references.", "Provide the missing explicit audit inputs; the Auditor will not infer or search beyond approved evidence.", sources)
        return AuditorPlan(AUDIT_SKILL, operation, "ROUTED", "The mandate is routed only to the independent read-only completion-claim Skill.", "Run the selected Skill synchronously; preserve its generated evidence and let Amo decide any follow-up.", sources)
