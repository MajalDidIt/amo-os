"""Explicit local session traceability for the restricted Amo OS runtime."""

from dataclasses import dataclass
from datetime import datetime
import json
from pathlib import Path
import re
from typing import Dict, List, Mapping, Optional, Sequence


class SessionError(RuntimeError):
    """Raised when generated session evidence is missing or unsafe."""


CONTEXT_FIELDS = {
    "project",
    "project_id",
    "session_owner",
    "objective",
    "result",
    "work_attempted",
    "material_changes",
    "completed_work",
    "incomplete_work",
    "evidence",
    "decisions",
    "blockers",
    "risks_or_warnings",
    "files_or_branches",
    "stopping_point",
    "exact_next_action",
    "completion_condition",
    "source_updates_required",
}

LIST_FIELDS = {
    "work_attempted",
    "material_changes",
    "completed_work",
    "incomplete_work",
    "evidence",
    "decisions",
    "blockers",
    "risks_or_warnings",
    "files_or_branches",
    "source_updates_required",
}

_SESSION_ID = re.compile(
    r"^SESSION-\d{8}T\d{6}Z-[A-Za-z0-9_-]{4,32}$"
)
_SECRET_KEY = re.compile(
    r"(?:api[_-]?key|password|access[_-]?token|refresh[_-]?token|"
    r"private[_-]?key|recovery[_-]?code|session[_-]?cookie|secret)",
    re.IGNORECASE,
)
_SECRET_VALUE = re.compile(
    r"(?:-----BEGIN [A-Z ]*PRIVATE KEY-----|"
    r"\bghp_[A-Za-z0-9]{12,}\b|"
    r"\bgithub_pat_[A-Za-z0-9_]{12,}\b|"
    r"\bxox[baprs]-[A-Za-z0-9-]{12,}\b|"
    r"\bsk-[A-Za-z0-9_-]{12,}\b|"
    r"\bAKIA[0-9A-Z]{16}\b)"
)
_UNVERIFIED = "Unverified — not recorded for this session."


@dataclass(frozen=True)
class SessionContext:
    """One open generated session and its explicit work context."""

    session_id: str
    created_at: str
    start_run_id: str
    start_run_record: str
    start_output_location: str
    session_record_location: str
    context_location: str
    data: Mapping[str, object]

    @property
    def input_sources(self) -> Sequence[str]:
        return (
            self.session_record_location,
            self.context_location,
            self.start_output_location,
        )


def _read_json(path: Path, label: str) -> Dict[str, object]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise SessionError(f"{label} is missing: {path}") from exc
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise SessionError(f"{label} is not readable valid JSON: {path}") from exc
    if not isinstance(value, dict):
        raise SessionError(f"{label} must contain one JSON object: {path}")
    return value


def _write_json(path: Path, value: Mapping[str, object]) -> None:
    path.write_text(
        json.dumps(value, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


def _extract_section(text: str, label: str) -> str:
    match = re.search(
        rf"^{re.escape(label)}:\s*\n(?P<value>.+?)(?=\n\n|\Z)",
        text,
        re.MULTILINE | re.DOTALL,
    )
    return " ".join(match.group("value").split()) if match else _UNVERIFIED


def _scan_for_secrets(value: object, path: str = "context") -> List[str]:
    problems: List[str] = []
    if isinstance(value, dict):
        for key, child in value.items():
            key_text = str(key)
            if _SECRET_KEY.search(key_text) and child not in (None, "", [], {}):
                problems.append(f"secret-like field is not allowed: {path}.{key_text}")
            problems.extend(_scan_for_secrets(child, f"{path}.{key_text}"))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            problems.extend(_scan_for_secrets(child, f"{path}[{index}]"))
    elif isinstance(value, str) and _SECRET_VALUE.search(value):
        problems.append(f"secret-like value is not allowed: {path}")
    return problems


def _validate_context(value: Mapping[str, object]) -> None:
    unknown = sorted(set(value) - CONTEXT_FIELDS - {"session_id"})
    if unknown:
        raise SessionError(
            "Session context contains unsupported fields: " + ", ".join(unknown)
        )
    for field in LIST_FIELDS:
        if field in value and (
            not isinstance(value[field], list)
            or not all(isinstance(item, str) for item in value[field])
        ):
            raise SessionError(f"Session context field must be a list of text: {field}")
    for field in CONTEXT_FIELDS - LIST_FIELDS:
        if field in value and not isinstance(value[field], str):
            raise SessionError(f"Session context field must be text: {field}")
    problems = _scan_for_secrets(value)
    if problems:
        raise SessionError("; ".join(problems))


class SessionStore:
    """Read and write ignored session evidence without touching authority files."""

    def __init__(self, authority_root: Path, sessions_root: Optional[Path] = None) -> None:
        self.authority_root = Path(authority_root).resolve()
        self.root = Path(
            sessions_root or (self.authority_root / ".amo-os" / "sessions")
        ).resolve()
        self.current_path = self.root / "current.json"

    def _display_path(self, path: Path) -> str:
        try:
            return str(path.resolve().relative_to(self.authority_root))
        except ValueError:
            return str(path.resolve())

    def _session_paths(self, session_id: str) -> Dict[str, Path]:
        if not _SESSION_ID.fullmatch(session_id):
            raise SessionError(f"Invalid generated session ID: {session_id}")
        directory = (self.root / session_id).resolve()
        try:
            directory.relative_to(self.root)
        except ValueError as exc:
            raise SessionError(
                f"Session path escapes generated-data root: {session_id}"
            ) from exc
        return {
            "directory": directory,
            "record": directory / "session.json",
            "context": directory / "context.json",
        }

    def ensure_can_start(self) -> None:
        if not self.current_path.exists():
            return
        current = _read_json(self.current_path, "Current session pointer")
        if current.get("status") == "Open":
            raise SessionError(
                "An open session already exists: "
                f"{current.get('session_id', 'Unverified')}. "
                "Run session-end-handoff before starting another session."
            )

    def start(
        self,
        timestamp: datetime,
        timestamp_text: str,
        start_run_id: str,
        start_run_record: Path,
        start_output_path: Path,
        start_output: str,
    ) -> SessionContext:
        self.ensure_can_start()
        suffix = start_run_id.rsplit("-", 1)[-1]
        session_id = (
            f"SESSION-{timestamp.strftime('%Y%m%dT%H%M%SZ')}-{suffix}"
        )
        paths = self._session_paths(session_id)
        paths["directory"].mkdir(parents=True, exist_ok=False)

        context: Dict[str, object] = {
            "session_id": session_id,
            "project": "Amo OS Organization",
            "project_id": (
                "N/A — Amo OS Foundation is organizational infrastructure, "
                "not a portfolio project."
            ),
            "session_owner": "Amo",
            "objective": _extract_section(start_output, "Primary Objective"),
            "result": _UNVERIFIED,
            "work_attempted": [_UNVERIFIED],
            "material_changes": [_UNVERIFIED],
            "completed_work": [_UNVERIFIED],
            "incomplete_work": [_UNVERIFIED],
            "evidence": [_UNVERIFIED],
            "decisions": [_UNVERIFIED],
            "blockers": [_UNVERIFIED],
            "risks_or_warnings": [_UNVERIFIED],
            "files_or_branches": [_UNVERIFIED],
            "stopping_point": _UNVERIFIED,
            "exact_next_action": _extract_section(start_output, "Exact Next Action"),
            "completion_condition": _UNVERIFIED,
            "source_updates_required": [_UNVERIFIED],
        }
        record: Dict[str, object] = {
            "session_id": session_id,
            "created_at": timestamp_text,
            "status": "Open",
            "runtime_mode": "Local / Manual / Restricted",
            "start_run_id": start_run_id,
            "start_run_record": self._display_path(start_run_record),
            "start_output_location": self._display_path(start_output_path),
            "context_location": self._display_path(paths["context"]),
            "end_run_id": None,
            "end_run_record": None,
            "handoff_output_location": None,
            "handoff_output_sha256": None,
            "external_connections": "None",
            "automation": "None",
            "persistent_memory": "None",
        }
        _write_json(paths["context"], context)
        _write_json(paths["record"], record)
        _write_json(
            self.current_path,
            {"session_id": session_id, "status": "Open"},
        )
        return self._to_context(record, context, paths)

    def _to_context(
        self,
        record: Mapping[str, object],
        context: Mapping[str, object],
        paths: Mapping[str, Path],
    ) -> SessionContext:
        return SessionContext(
            session_id=str(record["session_id"]),
            created_at=str(record["created_at"]),
            start_run_id=str(record["start_run_id"]),
            start_run_record=str(record["start_run_record"]),
            start_output_location=str(record["start_output_location"]),
            session_record_location=self._display_path(paths["record"]),
            context_location=self._display_path(paths["context"]),
            data=dict(context),
        )

    def load_for_end(self, context_file: Optional[Path] = None) -> SessionContext:
        current = _read_json(self.current_path, "Current session pointer")
        if current.get("status") != "Open":
            raise SessionError(
                "No open generated session exists. Run the start brief first."
            )
        session_id = str(current.get("session_id", ""))
        paths = self._session_paths(session_id)
        record = _read_json(paths["record"], "Session record")
        if record.get("status") != "Open":
            raise SessionError(f"Generated session is not open: {session_id}")
        context = _read_json(paths["context"], "Session context")

        if context_file is not None:
            supplied = _read_json(
                Path(context_file).expanduser().resolve(),
                "Context input",
            )
            _validate_context(supplied)
            supplied_id = supplied.get("session_id")
            if supplied_id not in (None, session_id):
                raise SessionError(
                    f"Context input belongs to another session: {supplied_id}"
                )
            context.update(supplied)
            context["session_id"] = session_id
            _write_json(paths["context"], context)

        _validate_context(context)
        return self._to_context(record, context, paths)

    def record_end(
        self,
        context: SessionContext,
        timestamp_text: str,
        end_run_id: str,
        end_run_record: Path,
        output_path: Path,
        output_sha256: str,
        handoff_status: str,
    ) -> None:
        paths = self._session_paths(context.session_id)
        record = _read_json(paths["record"], "Session record")
        if record.get("status") != "Open":
            raise SessionError(f"Generated session is not open: {context.session_id}")
        evidence = {
            "run_id": end_run_id,
            "run_record": self._display_path(end_run_record),
            "output_location": self._display_path(output_path),
            "output_sha256": output_sha256,
            "handoff_status": handoff_status,
            "recorded_at": timestamp_text,
        }
        if handoff_status == "Ready":
            record.update(
                {
                    "status": "Closed",
                    "ended_at": timestamp_text,
                    "end_run_id": end_run_id,
                    "end_run_record": self._display_path(end_run_record),
                    "handoff_output_location": self._display_path(output_path),
                    "handoff_output_sha256": output_sha256,
                    "handoff_status": handoff_status,
                }
            )
            current_status = "Closed"
        else:
            record["last_draft_handoff"] = evidence
            current_status = "Open"
        _write_json(paths["record"], record)
        _write_json(
            self.current_path,
            {"session_id": context.session_id, "status": current_status},
        )
