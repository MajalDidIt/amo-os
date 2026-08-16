"""Controlled implementation of SKL-OPS-002: manage-task-lifecycle.

The Task Management Policy remains the source of lifecycle truth. This module
only parses its approved model and performs one explicit, guarded status write
to the canonical Task Register.
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile
from typing import Callable, Dict, List, Mapping, Optional, Sequence, Tuple
import uuid

from ..foundation import Foundation, FoundationError
from .prepare_session_start_brief import SkillOutput


TASK_REGISTER_PATH = "07-registers/TASK_REGISTER.md"
TASK_POLICY_PATH = "05-operations/TASK_MANAGEMENT_POLICY.md"
SKILL_ID = "SKL-OPS-002"
SKILL_NAME = "manage-task-lifecycle"

CANONICAL_STATUSES = (
    "Proposed",
    "Evaluating",
    "Ready",
    "Scheduled",
    "In Progress",
    "Waiting",
    "Blocked",
    "Review Ready",
    "Changes Required",
    "Approved",
    "Completed",
    "Deferred",
    "Cancelled",
    "Superseded",
    "Archived",
)
TERMINAL_STATUSES = {"Completed", "Cancelled", "Superseded", "Archived"}
PRIMARY_TRANSITIONS = {
    ("Proposed", "Evaluating"),
    ("Evaluating", "Ready"),
    ("Ready", "Scheduled"),
    ("Scheduled", "In Progress"),
    ("In Progress", "Review Ready"),
    ("Review Ready", "Approved"),
    ("Approved", "Completed"),
}
ALTERNATE_TRANSITIONS = {
    ("In Progress", "Blocked"),
    ("In Progress", "Waiting"),
    ("Review Ready", "Changes Required"),
    ("Changes Required", "In Progress"),
    ("Ready", "Deferred"),
    ("Completed", "Archived"),
}
_TASK_HEADER = re.compile(
    r"^## (?P<id>TSK-[A-Z0-9]+-[0-9]{4}-[0-9]{3}) — (?P<title>.+)$",
    re.MULTILINE,
)
_FIELD_HEADER = re.compile(r"^### (?P<name>.+)$", re.MULTILINE)
_STATUS_FIELD = re.compile(r"^### Status\s*$", re.MULTILINE)
_SECRET_VALUE = re.compile(
    r"(?:-----BEGIN [A-Z ]*PRIVATE KEY-----|"
    r"\bghp_[A-Za-z0-9]{12,}\b|"
    r"\bgithub_pat_[A-Za-z0-9_]{12,}\b|"
    r"\bxox[baprs]-[A-Za-z0-9-]{12,}\b|"
    r"\bsk-[A-Za-z0-9_-]{12,}\b|"
    r"\bAKIA[0-9A-Z]{16}\b)"
)


@dataclass(frozen=True)
class TaskLifecycleRequest:
    """One manually requested task-state transition."""

    task_id: str
    target_status: str
    reason: str
    evidence_references: Sequence[str] = field(default_factory=tuple)
    apply: bool = False
    expected_sha256: Optional[str] = None
    run_id: Optional[str] = None


@dataclass(frozen=True)
class TaskRecord:
    """One exact Task Register record plus its status replacement span."""

    task_id: str
    title: str
    status: str
    status_span: Tuple[int, int]
    fields: Mapping[str, str]


@dataclass(frozen=True)
class TaskLifecycleResult:
    """Validated preview or completed controlled transaction."""

    output: str
    transaction: Mapping[str, object]


class TaskLifecycleError(RuntimeError):
    """A beginner-readable rejection with optional generated evidence details."""

    def __init__(self, message: str, transaction: Optional[Mapping[str, object]] = None):
        super().__init__(message)
        self.transaction = dict(transaction or {})


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _clean_text(value: str) -> str:
    return " ".join(value.strip().split())


def _clean_status(value: str) -> str:
    return _clean_text(value).rstrip(".").strip()


def _display_path(root: Path, path: Path) -> str:
    try:
        return str(path.resolve().relative_to(root.resolve()))
    except ValueError:
        return str(path.resolve())


def _policy_statuses(policy: str) -> Tuple[str, ...]:
    match = re.search(
        r"^# 10\. Task Statuses\s*$(?P<section>.*?)(?=^# 11\. Status Transition Rules\s*$)",
        policy,
        re.MULTILINE | re.DOTALL,
    )
    if match is None:
        raise TaskLifecycleError(
            "Task Management Policy status section is missing; no transition was applied."
        )
    statuses = tuple(re.findall(r"^## (?P<status>.+?)\s*$", match.group("section"), re.MULTILINE))
    if statuses != CANONICAL_STATUSES:
        raise TaskLifecycleError(
            "Task Management Policy status model is not the approved canonical model; no transition was applied."
        )
    return statuses


def _validate_policy(policy: str) -> None:
    _policy_statuses(policy)
    required_lines = (
        "In Progress → Blocked",
        "In Progress → Waiting",
        "Review Ready → Changes Required",
        "Changes Required → In Progress",
        "Ready → Deferred",
        "Any active status → Cancelled",
        "Any active status → Superseded",
        "Completed → Archived",
    )
    if any(line not in policy for line in required_lines):
        raise TaskLifecycleError(
            "Task Management Policy transition rules are incomplete or changed; no transition was applied."
        )


def _allowed_transition(current: str, target: str) -> bool:
    if (current, target) in PRIMARY_TRANSITIONS | ALTERNATE_TRANSITIONS:
        return True
    return (
        current not in TERMINAL_STATUSES
        and target in {"Cancelled", "Superseded"}
    )


def _parse_fields(block: str, block_start: int) -> Tuple[Dict[str, str], Optional[Tuple[int, int]]]:
    matches = list(_FIELD_HEADER.finditer(block))
    fields: Dict[str, str] = {}
    status_span: Optional[Tuple[int, int]] = None
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(block)
        raw_value = block[match.end() : end]
        name = match.group("name").strip()
        fields[name] = _clean_text(raw_value)
        if name == "Status":
            value_match = re.search(r"\S[^\n]*", raw_value)
            if value_match is not None:
                status_span = (
                    block_start + match.end() + value_match.start(),
                    block_start + match.end() + value_match.end(),
                )
    return fields, status_span


def _parse_tasks(markdown: str) -> List[TaskRecord]:
    matches = list(_TASK_HEADER.finditer(markdown))
    records: List[TaskRecord] = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(markdown)
        block_start = match.end()
        fields, status_span = _parse_fields(markdown[block_start:end], block_start)
        if status_span is None:
            raise TaskLifecycleError(
                f"Task {match.group('id')} has no readable Status field; no transition was applied."
            )
        records.append(
            TaskRecord(
                task_id=match.group("id"),
                title=match.group("title").strip(),
                status=_clean_status(markdown[status_span[0] : status_span[1]]),
                status_span=status_span,
                fields=fields,
            )
        )
    return records


def _resolve_task(markdown: str, task_id: str) -> TaskRecord:
    records = [record for record in _parse_tasks(markdown) if record.task_id == task_id]
    if not records:
        raise TaskLifecycleError(
            f"Unknown Task ID: {task_id}. Use the exact Task ID from the canonical Task Register."
        )
    if len(records) != 1:
        raise TaskLifecycleError(
            f"Duplicate Task ID: {task_id}. Resolve the duplicate before any transition."
        )
    return records[0]


def _first_field(fields: Mapping[str, str], names: Sequence[str]) -> str:
    for name in names:
        value = fields.get(name, "")
        if value:
            return value
    return ""


def _check_request_text(request: TaskLifecycleRequest) -> None:
    if not re.fullmatch(r"TSK-[A-Z0-9]+-[0-9]{4}-[0-9]{3}", request.task_id):
        raise TaskLifecycleError(
            "Task ID must use the exact stable format TSK-DOMAIN-YYYY-NNN."
        )
    if not request.target_status:
        raise TaskLifecycleError("Requested status is required.")
    if not _clean_text(request.reason):
        raise TaskLifecycleError("A clear transition reason is required.")
    values = [request.reason, *request.evidence_references]
    if any(_SECRET_VALUE.search(value or "") for value in values):
        raise TaskLifecycleError("Secret-like values are not allowed in task transition input.")


def _check_completion(record: TaskRecord, request: TaskLifecycleRequest) -> None:
    completion_condition = record.fields.get("Completion Condition", "")
    evidence = _first_field(record.fields, ("Completion Evidence", "Evidence"))
    review = _first_field(record.fields, ("Review Outcome", "Review"))
    source_updates = _first_field(
        record.fields,
        ("Source-of-Truth Updates", "Source of Truth Updates", "Source Updates"),
    )
    limitations = record.fields.get("Known Limitations", "")
    missing: List[str] = []
    if not completion_condition:
        missing.append("task-specific Completion Condition")
    if not evidence:
        missing.append("recorded Completion Evidence or Evidence")
    if not request.evidence_references:
        missing.append("explicit --evidence reference")
    if not review or not review.lower().startswith(("pass", "approved")):
        missing.append("passing Review Outcome")
    if not source_updates:
        missing.append("Source-of-Truth Updates")
    if not limitations:
        missing.append("Known Limitations")
    if missing:
        raise TaskLifecycleError(
            "Completed requires " + ", ".join(missing) + ". No completion was applied."
        )
    evidence_lower = evidence.lower()
    for reference in request.evidence_references:
        if _clean_text(reference).lower() not in evidence_lower:
            raise TaskLifecycleError(
                "Each --evidence reference for Completed must already appear in the canonical task evidence."
            )


class TaskLifecycleManager:
    """Validate previews and execute one guarded canonical Task Register write."""

    def __init__(
        self,
        foundation: Foundation,
        *,
        replace_func: Callable[[str, str], None] = os.replace,
        before_write_hook: Optional[Callable[[Path], None]] = None,
    ) -> None:
        self.foundation = foundation
        self.source_path = foundation.resolve_canonical_path(TASK_REGISTER_PATH)
        self.replace_func = replace_func
        self.before_write_hook = before_write_hook

    def _read_source(self) -> bytes:
        try:
            return self.source_path.read_bytes()
        except OSError as exc:
            raise TaskLifecycleError(
                f"Canonical Task Register cannot be read: {exc.strerror or exc}."
            ) from exc

    def _atomic_replace(self, data: bytes) -> None:
        temporary_path: Optional[Path] = None
        try:
            with tempfile.NamedTemporaryFile(
                mode="wb",
                dir=str(self.source_path.parent),
                prefix=f".{self.source_path.name}.",
                delete=False,
            ) as temporary:
                temporary.write(data)
                temporary.flush()
                os.fsync(temporary.fileno())
                temporary_path = Path(temporary.name)
            self.replace_func(str(temporary_path), str(self.source_path))
            if not temporary_path.exists():
                temporary_path = None
        finally:
            if temporary_path is not None and temporary_path.exists():
                temporary_path.unlink()

    def _transaction_paths(self, transaction_id: str) -> Tuple[Path, Path, Path]:
        directory = self.foundation.root / ".amo-os" / "transactions" / transaction_id
        return directory, directory / "before-task-register.md", directory / "transaction.json"

    def _write_json(self, path: Path, value: Mapping[str, object]) -> None:
        path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    def _restore_before(self, before: bytes, observed_after: bytes) -> bool:
        current = self._read_source()
        if _sha256(current) != _sha256(observed_after):
            return False
        self._atomic_replace(before)
        return self._read_source() == before

    def execute(
        self,
        request: TaskLifecycleRequest,
        now: Optional[datetime] = None,
    ) -> TaskLifecycleResult:
        _check_request_text(request)
        try:
            policy = self.foundation.read_markdown(TASK_POLICY_PATH).content
        except FoundationError as exc:
            raise TaskLifecycleError(str(exc)) from exc
        _validate_policy(policy)
        if request.target_status not in CANONICAL_STATUSES:
            raise TaskLifecycleError(
                f"Invalid requested status: {request.target_status}. Use an exact Task Management Policy status."
            )

        before = self._read_source()
        before_hash = _sha256(before)
        try:
            before_text = before.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise TaskLifecycleError("Canonical Task Register is not valid UTF-8.") from exc
        record = _resolve_task(before_text, request.task_id)
        if record.status not in CANONICAL_STATUSES:
            raise TaskLifecycleError(
                f"Task {record.task_id} has noncanonical current status {record.status!r}; no transition was applied."
            )
        if record.status == request.target_status:
            raise TaskLifecycleError(
                f"Task {record.task_id} is already {request.target_status}; no change is needed."
            )
        if not _allowed_transition(record.status, request.target_status):
            raise TaskLifecycleError(
                f"Policy does not permit {record.status} → {request.target_status} for {record.task_id}."
            )
        if request.target_status == "Completed":
            _check_completion(record, request)

        replacement = request.target_status
        original_value = before_text[record.status_span[0] : record.status_span[1]]
        suffix = "." if original_value.rstrip().endswith(".") else ""
        proposed_text = (
            before_text[: record.status_span[0]]
            + replacement
            + suffix
            + before_text[record.status_span[1] :]
        )
        proposed = proposed_text.encode("utf-8")
        transaction: Dict[str, object] = {
            "run_id": request.run_id or "Unassigned",
            "transaction_id": "Not created for preview",
            "timestamp": (now or datetime.now(timezone.utc)).astimezone(timezone.utc).isoformat().replace("+00:00", "Z"),
            "skill_id": SKILL_ID,
            "skill_name": SKILL_NAME,
            "task_id": record.task_id,
            "previous_status": record.status,
            "requested_status": request.target_status,
            "final_status": record.status,
            "reason": _clean_text(request.reason),
            "evidence_references": list(request.evidence_references),
            "source_path": TASK_REGISTER_PATH,
            "before_sha256": before_hash,
            "after_sha256": before_hash,
            "validation_result": "Passed",
            "success": False,
            "error_summary": None,
        }
        if not request.apply:
            return TaskLifecycleResult(
                output=self._render(record, request, transaction, applied=False),
                transaction=transaction,
            )

        if not request.expected_sha256:
            raise TaskLifecycleError(
                "Apply requires --expected-sha256 from a successful preview; no write was performed.",
                transaction,
            )
        if request.expected_sha256 != before_hash:
            raise TaskLifecycleError(
                "Task Register changed since the reviewed preview hash; no write was performed.",
                transaction,
            )

        transaction_id = (
            f"TXN-{SKILL_ID}-{(now or datetime.now(timezone.utc)).strftime('%Y%m%dT%H%M%SZ')}-"
            f"{uuid.uuid4().hex[:8]}"
        )
        transaction["transaction_id"] = transaction_id
        directory, snapshot_path, evidence_path = self._transaction_paths(transaction_id)
        transaction["before_state_snapshot"] = _display_path(self.foundation.root, snapshot_path)
        transaction["transaction_evidence"] = _display_path(self.foundation.root, evidence_path)
        try:
            directory.mkdir(parents=True, exist_ok=False)
            snapshot_path.write_bytes(before)
            self._write_json(evidence_path, transaction)
            if self.before_write_hook is not None:
                self.before_write_hook(self.source_path)
            current = self._read_source()
            if _sha256(current) != before_hash:
                raise TaskLifecycleError(
                    "Task Register changed after validation and before apply; no overwrite was performed.",
                    transaction,
                )
            self._atomic_replace(proposed)
            after = self._read_source()
            if after != proposed:
                restored = self._restore_before(before, after)
                if not restored:
                    raise TaskLifecycleError(
                        "Written Task Register did not match the approved transition and could not be safely restored; stop and inspect the preserved snapshot.",
                        transaction,
                    )
                raise TaskLifecycleError(
                    "Written Task Register did not match the approved transition; the original was restored from the transaction snapshot.",
                    transaction,
                )
            verified = _resolve_task(after.decode("utf-8"), request.task_id)
            if verified.status != request.target_status:
                restored = self._restore_before(before, after)
                raise TaskLifecycleError(
                    "Post-write task validation failed; the original was restored from the transaction snapshot."
                    if restored
                    else "Post-write task validation failed and restoration could not be confirmed; inspect the preserved snapshot.",
                    transaction,
                )
            transaction.update(
                {
                    "final_status": request.target_status,
                    "after_sha256": _sha256(after),
                    "success": True,
                    "error_summary": None,
                }
            )
            try:
                self._write_json(evidence_path, transaction)
            except OSError as exc:
                transaction["transaction_evidence_error"] = (
                    exc.strerror or str(exc)
                )
            return TaskLifecycleResult(
                output=self._render(record, request, transaction, applied=True),
                transaction=transaction,
            )
        except TaskLifecycleError as exc:
            transaction["error_summary"] = str(exc)
            transaction["success"] = False
            if evidence_path.exists():
                try:
                    self._write_json(evidence_path, transaction)
                except OSError:
                    pass
            raise TaskLifecycleError(str(exc), transaction) from exc
        except OSError as exc:
            transaction["error_summary"] = f"{exc.strerror or exc}"
            transaction["success"] = False
            if evidence_path.exists():
                try:
                    self._write_json(evidence_path, transaction)
                except OSError:
                    pass
            raise TaskLifecycleError(
                "Atomic Task Register write failed; the original remains available from the preserved transaction snapshot.",
                transaction,
            ) from exc

    def _render(
        self,
        record: TaskRecord,
        request: TaskLifecycleRequest,
        transaction: Mapping[str, object],
        *,
        applied: bool,
    ) -> str:
        evidence_requirement = record.fields.get("Evidence Required", "Not recorded for this task.")
        fields = "Status"
        if request.target_status == "Completed":
            fields += ", completion validation"
        lines = [
            "TASK LIFECYCLE " + ("APPLIED" if applied else "PREVIEW"),
            "",
            f"Task ID: {record.task_id}",
            f"Task: {record.title}",
            f"Current Status: {record.status}",
            f"Proposed Status: {request.target_status}",
            "Transition Validity: Valid under Task Management Policy",
            f"Fields That Would Change: {fields}",
            f"Reason: {_clean_text(request.reason)}",
            f"Evidence Requirements: {evidence_requirement}",
            f"Authoritative Source: {TASK_REGISTER_PATH}",
            f"Before SHA-256: {transaction['before_sha256']}",
            "FOLLOW-UP RECOMMENDATION: Review whether CURRENT_STATE.md or the Change Register needs a separate human-approved update.",
        ]
        if applied:
            lines.extend(
                [
                    f"After SHA-256: {transaction['after_sha256']}",
                    f"Transaction ID: {transaction['transaction_id']}",
                    f"Transaction Evidence: {transaction.get('transaction_evidence', 'Unverified')}",
                    "Result: APPLIED",
                ]
            )
        else:
            lines.extend(
                [
                    "Result: PREVIEW ONLY — no authoritative file was modified.",
                    "To apply this exact preview, rerun with --apply --expected-sha256 " + str(transaction["before_sha256"]),
                ]
            )
        return "\n".join(lines) + "\n"


def manage_task_lifecycle(
    foundation: Foundation,
    now: Optional[datetime],
    request: object,
) -> SkillOutput:
    """Run one manual preview or explicit apply for a stable Task ID."""

    if not isinstance(request, TaskLifecycleRequest):
        raise TaskLifecycleError(
            "manage-task-lifecycle requires --task-id, --target-status, and --reason."
        )
    result = TaskLifecycleManager(foundation).execute(request, now)
    return SkillOutput(
        text=result.output,
        input_sources=(TASK_POLICY_PATH, TASK_REGISTER_PATH),
        transaction=result.transaction,
    )
