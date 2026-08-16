"""Manual, local, explicitly mapped Skill execution."""

from dataclasses import dataclass, replace
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
from typing import Callable, Dict, Optional
import uuid

from .foundation import Foundation
from .registry import RegistryError, RegistryReader
from .session import SessionContext, SessionError, SessionStore
from .skills import (
    SkillOutput,
    TaskLifecycleRequest,
    DecisionPromotionRequest,
    manage_task_lifecycle,
    promote_chat_decisions,
    prepare_session_start_brief,
    session_end_handoff,
)


SkillImplementation = Callable[
    [Foundation, Optional[datetime], Optional[SessionContext]],
    SkillOutput,
]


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

IMPLEMENTATIONS: Dict[str, SkillImplementation] = {
    "prepare-session-start-brief": _prepare_session_start,
    "session-end-handoff": session_end_handoff,
    "manage-task-lifecycle": _manage_task_lifecycle,
    "promote-chat-decisions-to-source-of-truth": _promote_chat_decisions,
}


class SkillRunFailed(RuntimeError):
    """Raised after an honest failure record has been written."""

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
        self.clock = clock
        self.id_factory = id_factory

    def run_skill(
        self,
        skill_name: str,
        context_file: Optional[Path] = None,
        task_request: Optional[TaskLifecycleRequest] = None,
        decision_request: Optional[DecisionPromotionRequest] = None,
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
