"""Restricted SKL-GOV-001 decision promotion with proposal-first safety."""

from dataclasses import dataclass, field
from datetime import datetime, timezone
import difflib
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile
from typing import Callable, Dict, Mapping, Optional, Sequence, Tuple

from ..foundation import Foundation, FoundationError
from .prepare_session_start_brief import SkillOutput


SKILL_ID = "SKL-GOV-001"
SKILL_NAME = "promote-chat-decisions-to-source-of-truth"
DECISION_LOG_PATH = "07-registers/DECISION_LOG.md"
CURRENT_STATE_PATH = "CURRENT_STATE.md"
ACTIVE_PROJECTS_PATH = "ACTIVE_PROJECTS.md"
ALLOWED_TARGETS = {
    "decision-log": DECISION_LOG_PATH,
    "current-state": CURRENT_STATE_PATH,
    "active-projects": ACTIVE_PROJECTS_PATH,
}
_SECRET = re.compile(r"(?:-----BEGIN [A-Z ]*PRIVATE KEY-----|\bghp_[A-Za-z0-9]{12,}\b|\bsk-[A-Za-z0-9_-]{12,}\b|\bAKIA[0-9A-Z]{16}\b)")
_FACT_CLAIM = re.compile(r"\b(fully recovered|production database|has been recovered|is recovered|deployed|verified|tested|implemented|complete)\b", re.I)
_SPECIAL_ROUTE = (
    (re.compile(r"\btask\b.*\b(completed|status|waiting|blocked|approved)\b", re.I), "manage-task-lifecycle"),
    (re.compile(r"(?:\b(agent|skill)\b.*\b(activate|active|activation|implement|implemented)\b|\b(activate|activation|implement)\b.*\b(agent|skill)\b)", re.I), "a future controlled Agent or Skill lifecycle process"),
    (re.compile(r"\b(balance|transaction|payout|stake|reconciliation|financial)\b", re.I), "the protected financial-record process"),
    (re.compile(r"\b(password|credential|api key|token|secret|access)\b", re.I), "the protected secrets and access-control process"),
    (re.compile(r"\b(constitution|approval matrix|human override policy)\b", re.I), "the stronger foundational-governance change process"),
)


class DecisionPromotionError(RuntimeError):
    """A fail-closed decision-promotion error with transaction evidence."""

    def __init__(self, message: str, transaction: Optional[Mapping[str, object]] = None):
        super().__init__(message)
        self.transaction = dict(transaction or {})


@dataclass(frozen=True)
class DecisionPromotionRequest:
    """One explicit human-supplied decision; chats are never read automatically."""

    decision: str
    target: str
    rationale: str = ""
    source_reference: str = ""
    effective_date: str = ""
    owner_approval_intent: str = ""
    evidence_references: Sequence[str] = field(default_factory=tuple)
    supersedes: str = ""
    apply: bool = False
    proposal_hash: Optional[str] = None
    run_id: Optional[str] = None


@dataclass(frozen=True)
class DecisionPromotionResult:
    output: str
    transaction: Mapping[str, object]


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _clean(value: str) -> str:
    return " ".join(value.strip().split())


def _safe_text(value: str, label: str, *, required: bool = False) -> str:
    cleaned = _clean(value)
    if required and not cleaned:
        raise DecisionPromotionError(f"{label} is required; no proposal was created.")
    if "\n" in value or "\r" in value:
        raise DecisionPromotionError(f"{label} must be a single line; no proposal was created.")
    if _SECRET.search(value):
        raise DecisionPromotionError(f"{label} appears to contain a secret; no proposal was created.")
    return cleaned


def _sentence(value: str) -> str:
    """Render a concise Markdown sentence without multiplying punctuation."""
    return value.rstrip(". ") + "."


def _display(root: Path, path: Path) -> str:
    try:
        return str(path.resolve().relative_to(root.resolve()))
    except ValueError:
        return str(path.resolve())


def _date(now: Optional[datetime], requested: str) -> str:
    if requested:
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", requested):
            raise DecisionPromotionError("Effective date must use YYYY-MM-DD; no proposal was created.")
        return requested
    return (now or datetime.now(timezone.utc)).astimezone(timezone.utc).date().isoformat()


class DecisionPromotionManager:
    """Prepare and atomically apply a narrowly allowed decision-record update."""

    def __init__(
        self,
        foundation: Foundation,
        *,
        transactions_root: Optional[Path] = None,
        replace_func: Callable[[str, str], None] = os.replace,
        before_write_hook: Optional[Callable[[Tuple[Path, ...]], None]] = None,
    ) -> None:
        self.foundation = foundation
        self.replace_func = replace_func
        self.before_write_hook = before_write_hook
        self.transactions_root = Path(
            transactions_root or foundation.root / ".amo-os" / "transactions"
        ).resolve()

    def _target_path(self, target: str) -> Tuple[str, Path]:
        if target not in ALLOWED_TARGETS:
            if target.startswith("archive/") or ".amo-os" in target or "snapshot" in target.lower() or "pre-canonicalization" in target.lower():
                raise DecisionPromotionError("Requested target is generated, archived, or preserved evidence, not a live canonical authority.")
            raise DecisionPromotionError("Unsupported or ambiguous target. Use exactly: decision-log, current-state, or active-projects.")
        relative = ALLOWED_TARGETS[target]
        if relative not in self.foundation.manifest_entries():
            raise DecisionPromotionError(f"Allowed target is not a live canonical Manifest entry: {relative}")
        return relative, self.foundation.resolve_canonical_path(relative)

    def _validate_request(self, request: DecisionPromotionRequest) -> Tuple[str, str, str, str, str, str, str]:
        decision = _safe_text(request.decision, "Decision text", required=True)
        rationale = _safe_text(request.rationale, "Rationale")
        source = _safe_text(request.source_reference, "Source/context reference")
        approval = _safe_text(request.owner_approval_intent, "Owner approval intent", required=True)
        supersedes = _safe_text(request.supersedes, "Superseded decision ID")
        evidence = tuple(_safe_text(item, "Evidence reference", required=True) for item in request.evidence_references)
        for pattern, route in _SPECIAL_ROUTE:
            if pattern.search(decision):
                raise DecisionPromotionError(f"OWNER REVIEW REQUIRED: this decision must be routed to {route}; no proposal was created.")
        if _FACT_CLAIM.search(decision) and not evidence:
            raise DecisionPromotionError("OWNER REVIEW REQUIRED: the decision includes a factual verification claim without evidence; no proposal was created.")
        return decision, rationale, source, approval, supersedes, "; ".join(evidence), _date(None, request.effective_date)

    def _read(self, path: Path) -> bytes:
        try:
            return path.read_bytes()
        except OSError as exc:
            raise DecisionPromotionError(f"Cannot read canonical source {path.name}: {exc}") from exc

    def _routing_conflict(self, decision: str, target_text: str) -> Optional[str]:
        normalized = decision.casefold()
        if normalized in target_text.casefold():
            return "An identical statement already exists in the target authority."
        lower = target_text.casefold()
        if "first" in normalized and "atlas" in lower and "tarane" in normalized:
            return "The proposal contradicts the currently recorded Atlas-first portfolio priority."
        if "first" in normalized and "tarane" in lower and "atlas" in normalized:
            return "The proposal contradicts the currently recorded Tarane-first portfolio priority."
        return None

    def _decision_id(self, decision: str, effective_date: str) -> str:
        digest = hashlib.sha256((effective_date + "\0" + decision).encode("utf-8")).hexdigest()[:8].upper()
        return f"DEC-GOV-{effective_date[:4]}-{digest}"

    def _record(self, decision_id: str, decision: str, rationale: str, source: str, approval: str, evidence: str, supersedes: str, effective_date: str, target: str, proposal_hash: str, transaction_id: str) -> str:
        lines = [
            f"## {decision_id} — Controlled Decision Promotion",
            "",
            "### Date", "", _sentence(effective_date), "",
            "### Owner / Approver", "", "Amo — approval intent/reference supplied by the local operator; identity is not independently verified by the runtime.", "",
            "### Target Authority", "", f"`{target}`.", "",
            "### Decision Statement", "", _sentence(decision), "",
            "### Rationale", "", _sentence(rationale or "Not provided"), "",
            "### Source / Context Reference", "", _sentence(source or "Not provided"), "",
            "### Evidence", "", _sentence(evidence or "Not provided; decision is not a factual verification claim"), "",
            "### Superseded Decision", "", _sentence(supersedes or "None recorded"), "",
            "### Implementation State", "", "Promoted through Local / Manual / Restricted controlled decision promotion.", "",
            "### Promotion Proposal Hash", "", _sentence(proposal_hash), "",
            "### Promotion Transaction", "", _sentence(transaction_id + " (generated evidence under .amo-os/transactions; noncanonical)"), "",
            "### Approval Reference", "", _sentence(approval), "",
            "### Review Trigger", "", "Review if conflicting evidence, authority, or conditions materially change.", "",
        ]
        return "\n".join(lines)

    def _target_update(self, target: str, decision_id: str, decision: str, effective_date: str, proposal_hash: str) -> str:
        if target == DECISION_LOG_PATH:
            return ""
        title = "Owner-Approved Current-State Decisions" if target == CURRENT_STATE_PATH else "Owner-Approved Portfolio Decisions"
        return "\n".join([
            f"## {title}", "",
            f"### {decision_id}", "",
            f"Effective Date: {effective_date}", "",
            f"Decision: {decision}", "",
            f"Decision Log: `{DECISION_LOG_PATH}`", "",
            f"Promotion Proposal Hash: `{proposal_hash}`", "",
        ])

    def _append(self, before: bytes, block: str) -> bytes:
        text = before.decode("utf-8")
        return (text.rstrip() + "\n\n---\n\n" + block.rstrip() + "\n").encode("utf-8")

    def _proposal(self, request: DecisionPromotionRequest, now: Optional[datetime]) -> Tuple[Dict[str, object], Dict[Path, bytes], Dict[Path, bytes]]:
        decision, rationale, source, approval, supersedes, evidence, effective_date = self._validate_request(request)
        _requested_relative, target_path = self._target_path(request.target)
        log_path = self.foundation.resolve_canonical_path(DECISION_LOG_PATH)
        paths = (log_path,) if target_path == log_path else (log_path, target_path)
        before = {path: self._read(path) for path in paths}
        try:
            target_text = before[target_path].decode("utf-8")
            log_text = before[log_path].decode("utf-8")
        except UnicodeDecodeError as exc:
            raise DecisionPromotionError("A target canonical document is not valid UTF-8; no proposal was created.") from exc
        conflict = self._routing_conflict(decision, target_text)
        if conflict:
            raise DecisionPromotionError(f"OWNER REVIEW REQUIRED: {conflict}")
        if supersedes and supersedes not in log_text:
            raise DecisionPromotionError("OWNER REVIEW REQUIRED: supplied superseded Decision ID was not found in the Decision Log.")
        decision_id = self._decision_id(decision, effective_date)
        initial = {
            "skill_id": SKILL_ID, "skill_name": SKILL_NAME, "decision": decision,
            "rationale": rationale, "source_reference": source, "owner_approval_intent": approval,
            "evidence_references": evidence, "supersedes": supersedes, "effective_date": effective_date,
            "target": request.target, "decision_id": decision_id,
            "before_sha256": {str(_display(self.foundation.root, p)): _sha256(v) for p, v in before.items()},
        }
        seed = json.dumps(initial, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        proposal_hash = _sha256(seed)
        transaction_id = f"TXN-{SKILL_ID}-{proposal_hash[:12].upper()}"
        record = self._record(decision_id, decision, rationale, source, approval, evidence, supersedes, effective_date, _requested_relative, proposal_hash, transaction_id)
        after = dict(before)
        after[log_path] = self._append(before[log_path], record)
        if target_path != log_path:
            after[target_path] = self._append(before[target_path], self._target_update(_requested_relative, decision_id, decision, effective_date, proposal_hash))
        transaction: Dict[str, object] = {
            "run_id": request.run_id or "Unassigned", "promotion_id": f"PRM-{SKILL_ID}-{proposal_hash[:12].upper()}",
            "transaction_id": transaction_id,
            "timestamp": (now or datetime.now(timezone.utc)).astimezone(timezone.utc).isoformat().replace("+00:00", "Z"),
            "skill_id": SKILL_ID, "decision_id": decision_id, "proposal_hash": proposal_hash,
            "decision": decision, "rationale": rationale or "Not provided.",
            "source_reference": source or "Not provided.", "supersedes": supersedes or "None recorded.",
            "approval_state": "Proposal only", "target": _requested_relative,
            "affected_files": [_display(self.foundation.root, p) for p in paths],
            "before_sha256": initial["before_sha256"],
            "after_sha256": {str(_display(self.foundation.root, p)): _sha256(v) for p, v in after.items()},
            "conflict_result": "No conflict detected", "success": False, "rollback_result": "Not needed", "error_summary": None,
        }
        return transaction, before, after

    def _write_atomic(self, path: Path, content: bytes) -> None:
        descriptor, temporary = tempfile.mkstemp(prefix=".amo-os-promotion-", dir=str(path.parent))
        try:
            with os.fdopen(descriptor, "wb") as handle:
                handle.write(content)
                handle.flush()
                os.fsync(handle.fileno())
            self.replace_func(temporary, str(path))
        except Exception:
            try:
                os.unlink(temporary)
            except FileNotFoundError:
                pass
            raise

    def _write_json(self, path: Path, data: Mapping[str, object]) -> None:
        path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    def _render(self, transaction: Mapping[str, object], before: Mapping[Path, bytes], after: Mapping[Path, bytes], *, applied: bool) -> str:
        patches = []
        for path in before:
            patches.extend(difflib.unified_diff(before[path].decode("utf-8").splitlines(), after[path].decode("utf-8").splitlines(), fromfile=_display(self.foundation.root, path), tofile=_display(self.foundation.root, path), lineterm=""))
        lines = [
            "DECISION PROMOTION " + ("APPLIED" if applied else "PROPOSAL"), "",
            f"Promotion ID: {transaction['promotion_id']}", f"Skill ID: {SKILL_ID}",
            f"Decision ID: {transaction['decision_id']}", f"Proposed Target Document: {transaction['target']}",
            f"Decision Text: {transaction['decision']}", f"Rationale: {transaction['rationale']}",
            f"Source / Context Reference: {transaction['source_reference']}",
            "Why This Document Is Authoritative: Decision Log is authoritative for approved decisions; the selected target is a policy-defined current-state or portfolio authority.",
            f"Affected Authoritative Files: {', '.join(transaction['affected_files'])}",
            f"Superseded Information: {transaction['supersedes']}",
            f"Conflicts Detected: {transaction['conflict_result']}", f"Risk Level: Controlled / Owner-approved manual promotion", f"Proposal Hash: {transaction['proposal_hash']}",
            "Existing Relevant Content and Proposed Change: shown exactly in the patch below.",
            "", "Exact Patch:", "```diff", *patches, "```", "",
        ]
        if applied:
            lines.extend([f"After SHA-256: {json.dumps(transaction['after_sha256'], sort_keys=True)}", f"Transaction ID: {transaction['transaction_id']}", f"Transaction Evidence: {transaction['transaction_evidence']}", "Result: APPLIED"])
        else:
            lines.extend(["Required Approval: explicit Owner approval reference and this exact proposal hash.", "Result: PROPOSED — no authoritative file was modified.", f"To apply this exact proposal, rerun with --apply --proposal-hash {transaction['proposal_hash']} and --owner-approval-intent '<explicit Amo approval reference>'."])
        return "\n".join(lines) + "\n"

    def execute(self, request: DecisionPromotionRequest, now: Optional[datetime] = None) -> DecisionPromotionResult:
        transaction, before, after = self._proposal(request, now)
        if not request.apply:
            return DecisionPromotionResult(self._render(transaction, before, after, applied=False), transaction)
        if not request.proposal_hash:
            raise DecisionPromotionError("Apply requires --proposal-hash from a successful proposal; no write was performed.", transaction)
        if request.proposal_hash != transaction["proposal_hash"]:
            raise DecisionPromotionError("Proposal hash does not match this reviewed proposal; no write was performed.", transaction)
        transaction_id = str(transaction["transaction_id"])
        directory = self.transactions_root / transaction_id
        evidence = directory / "promotion.json"
        transaction.update({"transaction_evidence": _display(self.foundation.root, evidence), "approval_state": "Explicit apply requested", "before_state_snapshots": {}})
        try:
            directory.mkdir(parents=True, exist_ok=False)
            for index, (path, content) in enumerate(before.items(), start=1):
                snapshot = directory / f"before-{index}-{path.name}"
                snapshot.write_bytes(content)
                transaction["before_state_snapshots"][_display(self.foundation.root, path)] = _display(self.foundation.root, snapshot)
            self._write_json(evidence, transaction)
            if self.before_write_hook:
                self.before_write_hook(tuple(before))
            for path, content in before.items():
                if self._read(path) != content:
                    raise DecisionPromotionError("An authoritative file changed after proposal validation; no overwrite was performed.", transaction)
            written = []
            try:
                for path, content in after.items():
                    self._write_atomic(path, content)
                    written.append(path)
                    if self._read(path) != content:
                        raise OSError(f"post-write content mismatch for {path.name}")
            except Exception as exc:
                rollback_ok = True
                for path in reversed(written):
                    try:
                        self._write_atomic(path, before[path])
                    except Exception:
                        rollback_ok = False
                transaction["rollback_result"] = "Restored all written files" if rollback_ok else "Recovery failed; inspect preserved snapshots"
                raise DecisionPromotionError("Promotion write failed; rollback " + ("restored every written authoritative file." if rollback_ok else "could not be confirmed. Stop and inspect preserved snapshots."), transaction) from exc
            transaction.update({"success": True, "approval_state": "Applied", "rollback_result": "Not needed", "error_summary": None})
            self._write_json(evidence, transaction)
            return DecisionPromotionResult(self._render(transaction, before, after, applied=True), transaction)
        except DecisionPromotionError as exc:
            transaction["success"] = False
            transaction["error_summary"] = str(exc)
            if evidence.exists():
                try: self._write_json(evidence, transaction)
                except OSError: pass
            raise DecisionPromotionError(str(exc), transaction) from exc
        except OSError as exc:
            transaction["success"] = False
            transaction["error_summary"] = str(exc)
            if evidence.exists():
                try: self._write_json(evidence, transaction)
                except OSError: pass
            raise DecisionPromotionError("Promotion transaction could not start; no authoritative file was modified.", transaction) from exc


def promote_chat_decisions(
    foundation: Foundation, now: Optional[datetime], request: object,
) -> SkillOutput:
    if not isinstance(request, DecisionPromotionRequest):
        raise DecisionPromotionError("promote-chat-decisions-to-source-of-truth requires explicit decision-promotion arguments.")
    result = DecisionPromotionManager(foundation).execute(request, now)
    return SkillOutput(text=result.output, input_sources=(DECISION_LOG_PATH, ALLOWED_TARGETS.get(request.target, request.target)), transaction=result.transaction)
