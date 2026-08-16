"""Temporary Foundation fixtures; never modify the live Foundation."""

from pathlib import Path
from typing import Dict


REQUIRED_FILES: Dict[str, str] = {
    "AGENTS.md": "# Test AGENTS\n\nAmo remains the final authority.\n",
    "CURRENT_STATE.md": """# CURRENT STATE

State Date: 2026-08-07

Current phase:

> Minimum Local Runtime — Local / Manual / Restricted

Exact next milestone:

> Phase 5B — Implement session-end-handoff after Owner review.

| Runtime component | Current state |
|---|---|
| Minimum local runtime | Implemented |

Business recovery:

> Unverified / Recovery Pending
""",
    "ACTIVE_PROJECTS.md": """# ACTIVE PROJECTS

| Order | Project | Project ID | Status | Evidence boundary |
|---:|---|---|---|---|
| 1 | Project Atlas | `PRJ-ATLAS-001` | Recovering | Repository remains Unverified |
| 2 | Morteza Carwash | `PRJ-CARWASH-001` | Recovering | Repository remains Unverified |
| 3 | Tarane Tattoo | `PRJ-TARANE-001` | Defining | Implementation remains Unverified |
| 4 | Alireza / Personal Platform | `PRJ-UNIVERSE-001` | Defining | Implementation remains Unverified |
""",
    "07-registers/AGENT_REGISTRY.md": """# AGENT REGISTRY

| Agent ID | Name | Type | Criticality | Lifecycle status | Specification condition | Canonical specification |
|---|---|---|---|---|---|---|
| `AGT-EXEC-001` | Chief Executive Agent | Executive | Tier 1 | Implemented | Detailed | `09-agents/chief-executive-agent/AGENT_SPEC.md` |
| `AGT-AUDIT-001` | Internal Systems Auditor | Independent Audit | Tier 0 | Implemented | Detailed | `09-agents/internal-systems-auditor/AGENT_SPEC.md` |
""",
    "09-agents/chief-executive-agent/AGENT_SPEC.md": (
        "# CHIEF EXECUTIVE AGENT\n\nAgent ID: AGT-EXEC-001\n"
    ),
    "09-agents/internal-systems-auditor/AGENT_SPEC.md": (
        "# INTERNAL SYSTEMS AUDITOR\n\nAgent ID: AGT-AUDIT-001\n"
    ),
    "07-registers/SKILL_REGISTRY.md": """# SKILL REGISTRY

| Skill ID | Name | Lifecycle status | Specification condition | Canonical specification |
|---|---|---|---|---|
| `SKL-OPS-001` | prepare-session-start-brief | Implemented | Detailed | `10-skills/prepare-session-start-brief/SKILL_SPEC.md` |
| `SKL-OPS-002` | manage-task-lifecycle | Implemented | Detailed | `10-skills/manage-task-lifecycle/SKILL_SPEC.md` |
| `SKL-OPS-006` | session-end-handoff | Implemented | Detailed | `10-skills/session-end-handoff/SKILL_SPEC.md` |
| `SKL-GOV-001` | promote-chat-decisions-to-source-of-truth | Implemented | Detailed | `10-skills/promote-chat-decisions-to-source-of-truth/SKILL_SPEC.md` |
| `SKL-AUDIT-001` | audit-completion-claim | Implemented | Detailed | `10-skills/audit-completion-claim/SKILL_SPEC.md` |
""",
    "07-registers/DECISION_LOG.md": """# DECISION LOG

## DEC-ORG-001 — Existing approved direction

### Decision Statement

Atlas remains the first project to recover.
""",
    "10-skills/prepare-session-start-brief/SKILL_SPEC.md": (
        "# PREPARE SESSION START BRIEF\n\nSkill ID: SKL-OPS-001\n"
    ),
    "10-skills/manage-task-lifecycle/SKILL_SPEC.md": (
        "# MANAGE TASK LIFECYCLE\n\nSkill ID: SKL-OPS-002\n"
    ),
    "10-skills/session-end-handoff/SKILL_SPEC.md": (
        "# SESSION END HANDOFF\n\nSkill ID: SKL-OPS-006\n"
    ),
    "10-skills/promote-chat-decisions-to-source-of-truth/SKILL_SPEC.md": (
        "# DECISION PROMOTION\n\nSkill ID: SKL-GOV-001\n"
    ),
    "10-skills/audit-completion-claim/SKILL_SPEC.md": (
        "# AUDIT COMPLETION CLAIM\n\nSkill ID: SKL-AUDIT-001\n"
    ),
    "05-operations/TASK_MANAGEMENT_POLICY.md": """# TASK MANAGEMENT POLICY

# 10. Task Statuses

## Proposed
## Evaluating
## Ready
## Scheduled
## In Progress
## Waiting
## Blocked
## Review Ready
## Changes Required
## Approved
## Completed
## Deferred
## Cancelled
## Superseded
## Archived

# 11. Status Transition Rules

In Progress → Blocked
In Progress → Waiting
Review Ready → Changes Required
Changes Required → In Progress
Ready → Deferred
Any active status → Cancelled
Any active status → Superseded
Completed → Archived
""",
    "07-registers/TASK_REGISTER.md": """# TASK REGISTER

## TSK-OPS-2026-001 — Review minimum runtime evidence

### Priority

P1.

### Status

Ready.

### Objective

Review Phase 5A safely.

### Next Action

Review the unit tests and real command evidence.
""",
    "07-registers/RISK_REGISTER.md": """# RISK REGISTER

## RSK-AGENT-001 — Agent Outputs May Overstate Evidence

### Status

Active with Controls.

### Severity

12 — High.
""",
    "07-registers/INCIDENT_REGISTER.md": """# INCIDENT REGISTER

## INC-DEV-2026-001 — Project Recovery State Unverified

### Severity

SEV-3 — Moderate.

### Status

Active.
""",
    "07-registers/CHANGE_REGISTER.md": """# CHANGE REGISTER

## CHG-RUNTIME-2026-001 — Add Minimum Local Runtime

### Status

Review Ready.
""",
}

DEFERRED_PATH = "01-constitution/GLOBAL_INSTRUCTIONS.md"


def build_foundation(
    root: Path,
    *,
    include_change: bool = True,
    root_name: str = "foundation",
) -> Path:
    """Create a manifest-controlled temporary Foundation."""

    foundation_root = root / root_name
    foundation_root.mkdir()
    (foundation_root / ".git").mkdir()

    files = dict(REQUIRED_FILES)
    if not include_change:
        files["07-registers/CHANGE_REGISTER.md"] = "# CHANGE REGISTER\n"

    manifest_rows = []
    for relative_path, content in files.items():
        if relative_path == "FOUNDATION_MANIFEST.md":
            continue
        path = foundation_root / relative_path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        manifest_rows.append(
            f"| `{relative_path}` | Test document | Required Canonical | "
            "Present | Test | N/A |"
        )

    deferred = foundation_root / DEFERRED_PATH
    deferred.parent.mkdir(parents=True, exist_ok=True)
    deferred.write_bytes(b"")
    manifest_rows.append(
        "| `FOUNDATION_MANIFEST.md` | Test document | Required Canonical | "
        "Present | Test | N/A |"
    )
    manifest_rows.append(
        f"| `{DEFERRED_PATH}` | Test placeholder | Deferred | "
        "Present | Deferred Placeholder | N/A |"
    )

    manifest = """# FOUNDATION MANIFEST

| Canonical path | Document type | Package state | Presence | Status | State |
|---|---|---|---|---|---|
{rows}
""".format(rows="\n".join(sorted(manifest_rows)))
    (foundation_root / "FOUNDATION_MANIFEST.md").write_text(
        manifest,
        encoding="utf-8",
    )
    return foundation_root
