"""Implementation of SKL-OPS-001: prepare-session-start-brief."""

from dataclasses import dataclass
from datetime import datetime
import re
from typing import Dict, List, Mapping, Optional, Sequence, Tuple

from ..foundation import Foundation


@dataclass(frozen=True)
class SkillOutput:
    """Rendered output plus the canonical inputs that produced it."""

    text: str
    input_sources: Sequence[str]
    transaction: Optional[Mapping[str, object]] = None


@dataclass(frozen=True)
class RegisterRecord:
    """Small normalized view of a Markdown register record."""

    identifier: str
    title: str
    fields: Dict[str, str]
    order: int


INPUT_SOURCES = (
    "CURRENT_STATE.md",
    "ACTIVE_PROJECTS.md",
    "07-registers/TASK_REGISTER.md",
    "07-registers/RISK_REGISTER.md",
    "07-registers/INCIDENT_REGISTER.md",
    "07-registers/CHANGE_REGISTER.md",
    "07-registers/AGENT_REGISTRY.md",
    "07-registers/SKILL_REGISTRY.md",
)

_RECORD_HEADER = re.compile(
    r"^## (?P<id>(?:TSK|RSK|INC|CHG)-[A-Z0-9-]+) — "
    r"(?P<title>.+)$",
    re.MULTILINE,
)
_FIELD_HEADER = re.compile(r"^### (?P<name>.+)$", re.MULTILINE)


def _clean_value(value: str) -> str:
    lines = [line.strip() for line in value.strip().splitlines()]
    meaningful = [line.lstrip("- ").strip() for line in lines if line.strip()]
    return " ".join(meaningful)


def _parse_records(markdown: str, prefix: str) -> List[RegisterRecord]:
    matches = [
        match
        for match in _RECORD_HEADER.finditer(markdown)
        if match.group("id").startswith(prefix)
    ]
    records: List[RegisterRecord] = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(markdown)
        block = markdown[match.end() : end]
        field_matches = list(_FIELD_HEADER.finditer(block))
        fields: Dict[str, str] = {}
        for field_index, field_match in enumerate(field_matches):
            field_end = (
                field_matches[field_index + 1].start()
                if field_index + 1 < len(field_matches)
                else len(block)
            )
            value = block[field_match.end() : field_end]
            fields[field_match.group("name").strip()] = _clean_value(value)
        records.append(
            RegisterRecord(
                identifier=match.group("id"),
                title=match.group("title").strip(),
                fields=fields,
                order=index,
            )
        )
    return records


def _quoted_value_after(content: str, label: str) -> str:
    match = re.search(
        rf"{re.escape(label)}:\s*\n\s*>\s*(?P<value>[^\n]+)",
        content,
        re.IGNORECASE,
    )
    return match.group("value").strip() if match else "Unverified"


def _table_value(content: str, label: str) -> str:
    match = re.search(
        rf"^\|\s*{re.escape(label)}\s*\|\s*(?P<value>[^|]+)\|",
        content,
        re.MULTILINE,
    )
    return match.group("value").strip() if match else "Unverified"


def _portfolio(content: str) -> List[Tuple[int, str, str, str]]:
    rows: List[Tuple[int, str, str, str]] = []
    pattern = re.compile(
        r"^\|\s*(?P<order>\d+)\s*\|\s*(?P<project>[^|]+)\|\s*"
        r"`(?P<id>[^`]+)`\s*\|\s*(?P<status>[^|]+)\|",
        re.MULTILINE,
    )
    for match in pattern.finditer(content):
        rows.append(
            (
                int(match.group("order")),
                match.group("project").strip(),
                match.group("id").strip(),
                match.group("status").strip(),
            )
        )
    return sorted(rows)


def _priority_rank(record: RegisterRecord) -> Tuple[int, int]:
    value = record.fields.get("Priority", "P9")
    match = re.search(r"\bP([0-4])\b", value)
    return (int(match.group(1)) if match else 9, record.order)


def _severity_rank(record: RegisterRecord) -> Tuple[int, int]:
    value = record.fields.get("Severity", record.fields.get("Overall Severity", ""))
    number = re.search(r"\b(\d{1,2})\b", value)
    if number:
        return (-int(number.group(1)), record.order)
    lowered = value.lower()
    ranks = {
        "critical": -25,
        "very high": -20,
        "high": -15,
        "moderate": -9,
        "low": -4,
    }
    for label, rank in ranks.items():
        if label in lowered:
            return (rank, record.order)
    return (0, record.order)


def _open_tasks(records: Sequence[RegisterRecord]) -> List[RegisterRecord]:
    closed = {
        "Completed",
        "Cancelled",
        "Superseded",
        "Failed",
        "Archived",
    }
    return sorted(
        [
            record
            for record in records
            if record.fields.get("Status", "Unverified").rstrip(".") not in closed
        ],
        key=_priority_rank,
    )


def _active_risks(records: Sequence[RegisterRecord]) -> List[RegisterRecord]:
    inactive = {"Closed", "Expired", "Avoided", "Transferred"}
    return sorted(
        [
            record
            for record in records
            if record.fields.get("Status", "Unverified").rstrip(".") not in inactive
        ],
        key=_severity_rank,
    )


def _critical_incidents(records: Sequence[RegisterRecord]) -> List[RegisterRecord]:
    inactive = {"Closed", "Resolved", "False Positive", "Merged"}
    critical: List[RegisterRecord] = []
    for record in records:
        status = record.fields.get("Status", "Unverified").rstrip(".")
        severity = record.fields.get("Severity", "")
        if status not in inactive and ("SEV-1" in severity or "SEV-2" in severity):
            critical.append(record)
    return critical


def _latest_change(records: Sequence[RegisterRecord]) -> Optional[RegisterRecord]:
    return records[-1] if records else None


def _format_records(records: Sequence[RegisterRecord], limit: int) -> List[str]:
    if not records:
        return ["- Unverified"]
    lines = []
    for record in records[:limit]:
        status = record.fields.get("Status", "Unverified").rstrip(".")
        priority = record.fields.get(
            "Priority", record.fields.get("Severity", "Unverified")
        ).rstrip(".")
        lines.append(
            f"- {record.identifier} — {record.title} "
            f"({priority}; {status})"
        )
    return lines


def prepare_session_start_brief(
    foundation: Foundation,
    now: Optional[datetime] = None,
) -> SkillOutput:
    """Create one evidence-based organization-level Session Start Brief."""

    documents = foundation.read_many(INPUT_SOURCES)
    current = documents["CURRENT_STATE.md"].content
    active_projects = documents["ACTIVE_PROJECTS.md"].content

    tasks = _parse_records(documents["07-registers/TASK_REGISTER.md"].content, "TSK-")
    risks = _parse_records(documents["07-registers/RISK_REGISTER.md"].content, "RSK-")
    incidents = _parse_records(
        documents["07-registers/INCIDENT_REGISTER.md"].content, "INC-"
    )
    changes = _parse_records(
        documents["07-registers/CHANGE_REGISTER.md"].content, "CHG-"
    )

    phase = _quoted_value_after(current, "Current phase")
    milestone = _quoted_value_after(current, "Exact next milestone")
    project_rows = _portfolio(active_projects)
    open_tasks = _open_tasks(tasks)
    active_risks = _active_risks(risks)
    critical_incidents = _critical_incidents(incidents)
    latest_change = _latest_change(changes)

    date = (now or datetime.now().astimezone()).date().isoformat()
    state_date_match = re.search(r"^State Date:\s*(.+)$", current, re.MULTILINE)
    state_date = state_date_match.group(1).strip() if state_date_match else "Unverified"
    business_recovery = "Unverified / Recovery Pending"
    if business_recovery not in current:
        business_recovery = "Unverified"

    if critical_incidents:
        critical_alert = "\n".join(
            f"- {record.identifier} — {record.title}"
            for record in critical_incidents
        )
        result_status = "Critical Interrupt"
    else:
        critical_alert = (
            "- No SEV-1 or SEV-2 incident detected in the reviewed canonical "
            "Incident Register."
        )
        result_status = "Ready with Warning"

    if milestone == "Unverified":
        primary_task = (
            f"{open_tasks[0].identifier} — {open_tasks[0].title}"
            if open_tasks
            else "Unverified"
        )
        exact_next_action = (
            open_tasks[0].fields.get("Next Action", "Validate the open task source.")
            if open_tasks
            else "Validate CURRENT_STATE.md and the Task Register."
        )
        objective = (
            open_tasks[0].fields.get("Objective", open_tasks[0].title)
            if open_tasks
            else "Unverified"
        )
    else:
        primary_task = f"Owner review — {milestone}"
        exact_next_action = (
            f"Review the evidence for the current phase ({phase}) and explicitly approve, "
            f"decline, or revise the recorded next milestone: {milestone}"
        )
        objective = milestone

    portfolio_lines = (
        [
            f"{order}. {project} — {status} ({project_id})"
            for order, project, project_id, status in project_rows
        ]
        or ["Unverified"]
    )
    changed = (
        f"{latest_change.identifier} — {latest_change.title}"
        if latest_change
        else "Unverified — no material Change Register record was found."
    )
    runtime_state = _table_value(current, "Minimum local runtime")
    if runtime_state == "Unverified":
        runtime_state = _table_value(current, "Amo OS runtime")

    output_lines = [
        "SESSION START BRIEF",
        "",
        f"Date: {date}",
        "Scope: Amo OS Organization",
        "Session Type: Review and controlled implementation planning",
        f"Result Status: {result_status}",
        (
            "Source Confidence: Medium — Foundation sources are current enough "
            f"for local runtime work (State Date {state_date}); business-project "
            "implementation remains unverified."
        ),
        "",
        "Critical Alert:",
        critical_alert,
        "",
        f"Current Amo OS Phase: {phase}",
        f"Minimum Runtime State: {runtime_state}",
        "",
        "Current Portfolio Order:",
        *portfolio_lines,
        "",
        "Primary Objective:",
        objective,
        "",
        "Why This Matters Now:",
        (
            "The verified Foundation now has a restricted local session lifecycle, "
            "but any next lifecycle expansion still requires evidence and Owner review."
        ),
        "",
        "What Changed:",
        f"- {changed}",
        "",
        "Primary Task:",
        primary_task,
        "",
        "Exact Next Action:",
        exact_next_action,
        "",
        "Done for This Session When:",
        (
            "Amo records an explicit review decision on the next milestone and "
            "the corresponding controlled task is ready or the requested changes "
            "are clearly identified."
        ),
        "",
        "Important Open Tasks:",
        *_format_records(open_tasks, 3),
        "",
        "Relevant Active Risks:",
        *_format_records(active_risks, 3),
        "",
        "Main Blockers:",
        f"- Business-project recovery: {business_recovery}.",
        (
            "- Repository, database, deployment, provider, and project backup "
            "claims remain unavailable until separately inspected."
        ),
        "",
        "Amo Decision Required:",
        f"- Review whether to authorize: {milestone}",
        "",
        "Evidence to Preserve:",
        "- Current-phase unit-test output and real CLI results.",
        "- The generated run record and feature-branch commit.",
        "",
        "Current Operating Restrictions:",
        "- No autonomous Agent execution; AGT-EXEC-001 is Local / Manual / Restricted only.",
        "- No autonomous Skill triggering, scheduling, or background work.",
        "- No network, external provider, database, financial action, or persistent memory.",
        "",
        "Optional Secondary Action:",
        "- None until the Owner review decision is recorded.",
        "",
        "Do Not Work On:",
        (
            "- Agent activation, another Skill implementation, external service "
            "connections, or business-project implementation before its recovery evidence."
        ),
        "",
        "Confidence:",
        "Medium",
        "",
        "Sources:",
        *[f"- {path}" for path in INPUT_SOURCES],
    ]
    return SkillOutput(
        text="\n".join(output_lines).rstrip() + "\n",
        input_sources=INPUT_SOURCES,
    )
