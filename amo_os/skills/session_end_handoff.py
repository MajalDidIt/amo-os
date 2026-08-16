"""Implementation of SKL-OPS-006: session-end-handoff."""

from datetime import datetime, timezone
import re
from typing import List, Mapping, Optional, Sequence

from ..foundation import Foundation
from ..session import CONTEXT_FIELDS, LIST_FIELDS, SessionContext, SessionError
from .prepare_session_start_brief import SkillOutput


INPUT_SOURCES = (
    "CURRENT_STATE.md",
    "ACTIVE_PROJECTS.md",
    "07-registers/TASK_REGISTER.md",
    "07-registers/CHANGE_REGISTER.md",
)

def _value(data: Mapping[str, object], field: str) -> str:
    value = data.get(field)
    if not isinstance(value, str) or not value.strip():
        return "Unverified — not recorded for this session."
    return " ".join(value.split())


def _items(data: Mapping[str, object], field: str) -> List[str]:
    value = data.get(field)
    if not isinstance(value, list):
        return ["Unverified — not recorded for this session."]
    items = [
        " ".join(item.split())
        for item in value
        if isinstance(item, str) and item.strip()
    ]
    return items or ["None recorded for this controlled session."]


def _format_items(items: Sequence[str]) -> List[str]:
    return [f"- {item}" for item in items]


def _phase(current_state: str) -> str:
    match = re.search(
        r"Current phase:\s*\n\s*>\s*(?P<value>[^\n]+)",
        current_state,
        re.IGNORECASE,
    )
    return match.group("value").strip() if match else "Unverified"


def _latest_change(change_register: str) -> str:
    matches = list(
        re.finditer(
            r"^## (?P<id>CHG-[A-Z0-9-]+) — (?P<title>.+)$",
            change_register,
            re.MULTILINE,
        )
    )
    if not matches:
        return "Unverified — no material Change Register record was found."
    match = matches[-1]
    return f"{match.group('id')} — {match.group('title').strip()}"


def _is_placeholder(value: str) -> bool:
    lowered = value.lower().strip(" .")
    return (
        lowered in {"unverified", "unknown"}
        or "unverified — not recorded for this session" in lowered
        or "to be recorded for this session" in lowered
    )


def _handoff_status(data: Mapping[str, object]) -> str:
    for field in CONTEXT_FIELDS - LIST_FIELDS:
        if _is_placeholder(_value(data, field)):
            return "Draft"
    for field in LIST_FIELDS:
        if any(_is_placeholder(item) for item in _items(data, field)):
            return "Draft"
    next_action = _value(data, "exact_next_action")
    if len(next_action.split()) < 5 or next_action.lower() in {
        "continue later",
        "continue working",
        "keep working on it",
    }:
        return "Draft"
    return "Ready"


def session_end_handoff(
    foundation: Foundation,
    now: Optional[datetime],
    session: Optional[SessionContext],
) -> SkillOutput:
    """Create one compact, truthful handoff from explicit generated context."""

    if session is None:
        raise SessionError(
            "session-end-handoff requires an open session created by "
            "prepare-session-start-brief."
        )

    documents = foundation.read_many(INPUT_SOURCES)
    current = documents["CURRENT_STATE.md"].content
    changes = documents["07-registers/CHANGE_REGISTER.md"].content
    data = session.data
    status = _handoff_status(data)
    timestamp = (now or datetime.now(timezone.utc)).astimezone(timezone.utc)
    timestamp_text = timestamp.isoformat().replace("+00:00", "Z")

    output_lines = [
        "SESSION END HANDOFF",
        "",
        "Session Identity:",
        f"- Session ID: {session.session_id}",
        f"- Timestamp: {timestamp_text}",
        f"- Project: {_value(data, 'project')}",
        f"- Project ID: {_value(data, 'project_id')}",
        f"- Session Owner: {_value(data, 'session_owner')}",
        f"- Related Start-Brief Run: {session.start_run_id}",
        "",
        "Objective:",
        _value(data, "objective"),
        "",
        "Work Context:",
        *_format_items(_items(data, "work_attempted")),
        "",
        "Material Changes:",
        *_format_items(_items(data, "material_changes")),
        f"- Latest canonical change at invocation: {_latest_change(changes)}",
        "",
        "Work Completed:",
        *_format_items(_items(data, "completed_work")),
        "",
        "Work Not Completed:",
        *_format_items(_items(data, "incomplete_work")),
        "",
        "Current State:",
        f"- Amo OS phase at invocation: {_phase(current)}",
        "- Business-project repository, deployment, database, and provider state: "
        "Unverified / Recovery Pending.",
        "- Agents: 1 implemented (AGT-EXEC-001, Local / Manual / Restricted); 0 active.",
        "- External connections: None.",
        "- Automation: None.",
        "- Persistent runtime memory: None.",
        "",
        "Evidence:",
        f"- Start run record: {session.start_run_record}",
        f"- Start output: {session.start_output_location}",
        *_format_items(_items(data, "evidence")),
        "- This handoff output and its run record are generated evidence, not "
        "canonical Foundation authority.",
        "",
        "Decisions:",
        *_format_items(_items(data, "decisions")),
        "",
        "Blockers:",
        *_format_items(_items(data, "blockers")),
        "",
        "Important Warnings and Risks:",
        *_format_items(_items(data, "risks_or_warnings")),
        "- No current financial balance, debt, or reconciliation fact is introduced "
        "by this handoff.",
        "",
        "Files and Branches:",
        *_format_items(_items(data, "files_or_branches")),
        "",
        "Exact Stopping Point:",
        _value(data, "stopping_point"),
        "",
        "Exact Next Action:",
        _value(data, "exact_next_action"),
        "",
        "Completion Condition:",
        _value(data, "completion_condition"),
        "",
        "Source Updates Required:",
        *_format_items(_items(data, "source_updates_required")),
        "",
        f"Session Result: {_value(data, 'result')}",
        f"Handoff Status: {status}",
        "Authority: Generated local evidence only; human approval is required "
        "before any canonical state change.",
        "",
        "Sources:",
        *[f"- {path}" for path in (*INPUT_SOURCES, *session.input_sources)],
    ]
    return SkillOutput(
        text="\n".join(output_lines).rstrip() + "\n",
        input_sources=(*INPUT_SOURCES, *session.input_sources),
    )
