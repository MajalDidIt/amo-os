"""Implementation of SKL-AUDIT-001: deterministic completion-claim audit."""

from dataclasses import dataclass
from datetime import datetime
import re
from typing import Dict, List, Optional, Sequence, Tuple

from ..foundation import Foundation, FoundationError
from .prepare_session_start_brief import SkillOutput


AUDIT_SKILL_ID = "SKL-AUDIT-001"
_SECRET = re.compile(
    r"(?:-----BEGIN [A-Z ]*PRIVATE KEY-----|\bghp_[A-Za-z0-9]{12,}\b|"
    r"\bsk-[A-Za-z0-9_-]{12,}\b|\bAKIA[0-9A-Z]{16}\b)"
)


class AuditRequestError(RuntimeError):
    """Raised before an audit when its mandated evidence is unsafe or incomplete."""


@dataclass(frozen=True)
class AuditCompletionClaimRequest:
    """Explicit, manual audit mandate. Evidence references are never fetched remotely."""

    audit_id: str
    claim: str
    subject: str
    claimed_status: str
    evidence_references: Sequence[str]
    completion_criteria: str = ""
    definition_of_done_source: str = ""
    test_evidence: Sequence[str] = ()
    approval_references: Sequence[str] = ()
    commit_references: Sequence[str] = ()
    known_limitations: str = ""


def _read_evidence(foundation: Foundation, reference: str) -> Tuple[str, str]:
    """Read only approved canonical or generated local evidence, never an external path."""

    if _SECRET.search(reference):
        raise AuditRequestError("Evidence reference appears to contain a secret.")
    if reference.startswith(".amo-os/"):
        path = (foundation.root / reference).resolve()
        try:
            path.relative_to((foundation.root / ".amo-os").resolve())
        except ValueError as exc:
            raise AuditRequestError(f"Unsafe generated evidence path: {reference}") from exc
        if not path.is_file():
            raise AuditRequestError(f"Generated evidence is unavailable: {reference}")
        return reference, path.read_text(encoding="utf-8")
    try:
        document = foundation.read_markdown(reference)
    except FoundationError as exc:
        raise AuditRequestError(
            f"Evidence must be a live canonical source or local .amo-os record: {reference}"
        ) from exc
    return document.relative_path, document.content


def _status_from_registry(content: str, subject: str) -> Optional[str]:
    for line in content.splitlines():
        if line.startswith("|") and subject.casefold() in line.casefold():
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            if len(cells) >= 5:
                return cells[4].strip("`")
    return None


def _claim_kind(request: AuditCompletionClaimRequest) -> str:
    text = " ".join((request.claim, request.subject, request.claimed_status)).casefold()
    if ("agent" in text or "agt-" in text) and "active" in text:
        return "agent-active"
    if "repository" in text and ("recover" in text or "recovery" in text):
        return "repository-recovered"
    if "backup" in text or "restore" in text:
        return "backup-verified"
    if "task" in text and ("complete" in text or "completed" in text):
        return "task-complete"
    if "test" in text and ("pass" in text or "passed" in text):
        return "test-passed"
    return "general"


def _result(
    request: AuditCompletionClaimRequest,
    evidence: Sequence[Tuple[str, str]],
) -> Tuple[str, str, List[str], List[str], str, str]:
    """Return authoritative result, support label, missing evidence, conflicts, status, action."""

    kind = _claim_kind(request)
    combined = "\n".join(content for _, content in evidence)
    missing: List[str] = []
    conflicts: List[str] = []
    if kind == "agent-active":
        registry = next((content for path, content in evidence if path.endswith("AGENT_REGISTRY.md")), "")
        actual = _status_from_registry(registry, request.subject)
        if actual is None:
            missing.append("Canonical Agent Registry status for the stated subject")
            return "More Evidence Required", "INSUFFICIENT EVIDENCE", missing, conflicts, "Unverified", "Provide the canonical Agent Registry row and implementation/test evidence."
        claim_text = f"{request.claim} {request.claimed_status}".casefold()
        if "not active" in claim_text:
            if actual.casefold() != "implemented":
                conflicts.append(f"Canonical Agent Registry says {actual}, not Implemented.")
                return "Status Reduction Required", "NOT SUPPORTED", missing, conflicts, actual, "Use the Registry-supported status and correct the claim."
            if not any(path.startswith(".amo-os/agents/") for path, _ in evidence):
                missing.append("Local Agent run evidence for the implemented-but-not-active claim")
                return "More Evidence Required", "INSUFFICIENT EVIDENCE", missing, conflicts, "Implemented — activation unverified", "Provide the relevant local Agent run record; a specification and Registry row alone do not prove execution."
            return "Pass", "SUPPORTED", missing, conflicts, "Implemented — not Active", "No corrective action required by this narrow audit."
        if actual.casefold() != "active":
            conflicts.append(f"Canonical Agent Registry says {actual}, not Active.")
            return "Status Reduction Required", "NOT SUPPORTED", missing, conflicts, actual, "Use the Registry-supported status; do not claim Active without activation evidence."
        if not request.test_evidence:
            missing.append("Test evidence required for an Active Agent claim")
            return "More Evidence Required", "INSUFFICIENT EVIDENCE", missing, conflicts, "Active pending verification", "Provide current test, permission, override, monitoring, and activation-approval evidence."
        return "Pass", "SUPPORTED", missing, conflicts, "Active", "No corrective action required by this narrow audit."
    if kind == "repository-recovered":
        if "Unverified / Recovery Pending" in combined or "Unverified" in combined:
            conflicts.append("Canonical Current State records repository recovery as Unverified / Recovery Pending.")
            return "Status Reduction Required", "NOT SUPPORTED", missing, conflicts, "Unverified / Recovery Pending", "Gather source preservation, clean-clone, branch/tag, and recovery evidence before claiming recovery."
        missing.append("Current canonical recovery evidence")
        return "More Evidence Required", "INSUFFICIENT EVIDENCE", missing, conflicts, "Verification Pending", "Provide current recovery evidence from approved local sources."
    if kind == "backup-verified":
        if "restore" not in combined.casefold() or "passed" not in combined.casefold():
            missing.append("Restore-test evidence matching the backup claim")
            return "More Evidence Required", "INSUFFICIENT EVIDENCE", missing, conflicts, "Exists / restore unverified", "Provide a successful restore-test record; an archive alone is insufficient."
        return "Pass", "SUPPORTED", missing, conflicts, "Verified", "No corrective action required by this narrow audit."
    if kind == "task-complete":
        if "### Status\n\nCompleted" not in combined and "| Completed |" not in combined:
            conflicts.append("The supplied task evidence does not show a canonical Completed status.")
            return "Status Reduction Required", "NOT SUPPORTED", missing, conflicts, "In Progress / verification pending", "Provide completed-scope, test, approval, and canonical Task Register evidence."
        if not request.test_evidence or not request.approval_references:
            missing.extend(["Test evidence", "Approval evidence"])
            return "More Evidence Required", "INSUFFICIENT EVIDENCE", missing, conflicts, "Review Ready", "Provide the missing completion evidence before calling the task complete."
        return "Pass", "SUPPORTED", missing, conflicts, "Completed", "No corrective action required by this narrow audit."
    if all(path.endswith("_SPEC.md") for path, _ in evidence):
        missing.extend(["Independent implementation evidence", "Test or run evidence"])
        return "More Evidence Required", "INSUFFICIENT EVIDENCE", missing, conflicts, "Designing", "A specification alone cannot establish implementation, testing, or Active status."
    passes = "Result: PASS" in combined or "Ran " in combined and "OK" in combined
    failures = "Result: FAIL" in combined or "FAILED" in combined
    if passes and failures:
        conflicts.append("Supplied evidence includes both passing and failing result statements.")
        return "Fail", "CONFLICT DETECTED", missing, conflicts, "Conflict unresolved", "Resolve the conflicting test evidence before making the claim."
    if passes:
        return "Pass", "SUPPORTED", missing, conflicts, request.claimed_status, "No corrective action required by this narrow audit."
    missing.append("Direct, reviewable evidence that matches the claim")
    return "More Evidence Required", "INSUFFICIENT EVIDENCE", missing, conflicts, "Verification Pending", "Provide claim-specific independent evidence; narrative alone is insufficient."


def audit_completion_claim(
    foundation: Foundation,
    now: Optional[datetime],
    request: object,
) -> SkillOutput:
    """Audit one explicit claim without changing any canonical source."""

    if not isinstance(request, AuditCompletionClaimRequest):
        raise AuditRequestError("audit-completion-claim requires an explicit audit request.")
    required = (request.audit_id, request.claim, request.subject, request.claimed_status)
    if not all(value.strip() for value in required):
        raise AuditRequestError("Audit ID, claim, subject, and claimed status are required.")
    if not request.evidence_references:
        raise AuditRequestError("At least one evidence reference is required; no conclusion was made.")
    if _SECRET.search(request.claim) or _SECRET.search(request.subject):
        raise AuditRequestError("Audit request appears to contain a secret.")
    evidence = [_read_evidence(foundation, reference) for reference in request.evidence_references]
    result, support, missing, conflicts, truthful_status, action = _result(request, evidence)
    requirement = request.completion_criteria or request.definition_of_done_source or "Claim-specific evidence, tests, approvals, and authoritative status must support the claim."
    reviewed = "\n".join(f"- {path}" for path, _ in evidence)
    missing_text = "\n".join(f"- {item}" for item in missing) or "- None identified within this narrow scope."
    conflicts_text = "\n".join(f"- {item}" for item in conflicts) or "- None detected in reviewed evidence."
    text = "\n".join((
        "COMPLETION CLAIM AUDIT", "",
        f"Audit Request: {request.audit_id}",
        f"Claim: {request.claim}",
        f"Subject: {request.subject}",
        f"Claimed Status: {request.claimed_status}",
        f"Requirement: {requirement}",
        "Evidence Reviewed:", reviewed,
        "Missing Evidence:", missing_text,
        "Conflicts:", conflicts_text,
        f"Result: {result}",
        f"Claim Support: {support}",
        f"Truthful Status: {truthful_status}",
        "Severity / Importance: Observation — restricted, read-only completion-claim audit.",
        f"Recommended Corrective Action: {action}",
        "Owner Action Required: Amo must decide whether to accept the conclusion or request more evidence; this audit changes no authority.",
        "Next Action: Preserve the generated audit evidence and pursue only the stated corrective action if Amo approves.",
    )) + "\n"
    return SkillOutput(text, tuple(path for path, _ in evidence))
