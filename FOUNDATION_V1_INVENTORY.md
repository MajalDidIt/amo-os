# AMO OS — FOUNDATION V1 INVENTORY

Version: 0.7
Status: Canonical Active Draft  
Inventory Date: 2026-08-07  
Owner: Amo

## 1. Inventory Summary

| Area | Populated | Deferred zero-byte | Total |
|---|---:|---:|---:|
| Root | 6 | 0 | 6 |
| `01-constitution` | 6 | 1 | 7 |
| `02-governance` | 7 | 6 | 13 |
| `03-finance` | 1 | 2 | 3 |
| `04-organization` | 6 | 2 | 8 |
| `05-operations` | 9 | 0 | 9 |
| `06-continuity` | 2 | 1 | 3 |
| `07-registers` | 12 | 1 | 13 |
| `08-templates` | 7 | 1 | 8 |
| `09-agents` | 2 | 0 | 2 |
| `10-skills` | 16 | 1 | 17 |
| **Total** | **74** | **15** | **89** |

`archive/` evidence is excluded from these counts.

The 89-document live inventory consists only of canonical documents and deferred placeholders. Archive/history and nonexistent runtime components are recorded separately below.

## 2. Root — 6 populated

- `README.md`
- `AGENTS.md`
- `FOUNDATION_MANIFEST.md`
- `FOUNDATION_V1_INVENTORY.md`
- `CURRENT_STATE.md`
- `ACTIVE_PROJECTS.md`

## 3. Constitution — 6 populated, 1 deferred

Populated:

- `01-constitution/AMO_OS_CONSTITUTION.md`
- `01-constitution/GOALS_AND_VISION.md`
- `01-constitution/USER_PROFILE.md`
- `01-constitution/ETHICS_AND_RESTRICTIONS.md`
- `01-constitution/HUMAN_OVERRIDE_POLICY.md`
- `01-constitution/EMERGENCY_AUTHORITY.md`

Deferred zero-byte:

- `01-constitution/GLOBAL_INSTRUCTIONS.md`

## 4. Governance — 7 populated, 6 deferred

Populated:

- `02-governance/APPROVAL_MATRIX.md`
- `02-governance/DECISION_POLICY.md`
- `02-governance/DATA_AUTHORITY_POLICY.md`
- `02-governance/SOURCE_OF_TRUTH_POLICY.md`
- `02-governance/MEMORY_CLASSIFICATION.md`
- `02-governance/CHANGE_MANAGEMENT_POLICY.md`
- `02-governance/ORGANIZATIONAL_QUALITY_STANDARD.md`

Deferred zero-byte:

- `02-governance/ACCESS_AND_CREDENTIALS_POLICY.md`
- `02-governance/INTERNAL_AUDIT_PROTOCOL.md`
- `02-governance/SECURITY_REVIEW_STANDARD.md`
- `02-governance/GLOSSARY.md`
- `02-governance/RISK_MANAGEMENT_POLICY.md`
- `02-governance/VERSION_CONTROL_POLICY.md`

## 5. Finance — 1 populated, 2 deferred

Populated:

- `03-finance/ECONOMIC_SURVIVAL_POLICY.md`

Deferred zero-byte:

- `03-finance/CASH_AND_RUNWAY_POLICY.md`
- `03-finance/FINANCIAL_REPORTING_STANDARD.md`

## 6. Organization — 6 populated, 2 deferred

Populated:

- `04-organization/ORGANIZATION_MAP.md`
- `04-organization/ROLE_CATALOG.md`
- `04-organization/AGENT_CREATION_STANDARD.md`
- `04-organization/SKILL_CREATION_STANDARD.md`
- `04-organization/PROJECT_CLASSIFICATION.md`
- `04-organization/PROJECT_LIFECYCLE.md`

Deferred zero-byte:

- `04-organization/PROJECT_PRIORITY_POLICY.md`
- `04-organization/PROJECT_STATUS_STANDARD.md`

## 7. Operations — 9 populated

- `05-operations/COMMUNICATION_POLICY.md`
- `05-operations/TASK_MANAGEMENT_POLICY.md`
- `05-operations/DAILY_OPERATING_PROTOCOL.md`
- `05-operations/WEEKLY_REVIEW_PROTOCOL.md`
- `05-operations/SESSION_START_PROTOCOL.md`
- `05-operations/NOTIFICATION_POLICY.md`
- `05-operations/DEFINITION_OF_DONE.md`
- `05-operations/INCIDENT_RESPONSE_PLAN.md`
- `05-operations/PROJECT_DELIVERY_STANDARD.md`

## 8. Continuity — 2 populated, 1 deferred

Populated:

- `06-continuity/BACKUP_AND_RECOVERY_POLICY.md`
- `06-continuity/REPOSITORY_RECOVERY_PROTOCOL.md`

Deferred zero-byte:

- `06-continuity/PROJECT_HANDOFF_STANDARD.md`

## 9. Registers — 12 populated, 1 deferred

Populated:

- `07-registers/AGENT_REGISTRY.md`
- `07-registers/SKILL_REGISTRY.md`
- `07-registers/TASK_REGISTER.md`
- `07-registers/DECISION_LOG.md`
- `07-registers/ASSUMPTION_LOG.md`
- `07-registers/RISK_REGISTER.md`
- `07-registers/CHANGE_REGISTER.md`
- `07-registers/INCIDENT_REGISTER.md`
- `07-registers/BACKUP_REGISTER.md`
- `07-registers/HUMAN_OVERRIDE_REGISTER.md`
- `07-registers/TOOL_AND_SUBSCRIPTION_REGISTER.md`
- `07-registers/LESSONS_LEARNED.md`

Deferred zero-byte:

- `07-registers/QUALITY_INCIDENT_LOG.md`

## 10. Templates — 7 populated, 1 deferred

Populated:

- `08-templates/AGENT_SPEC_TEMPLATE.md`
- `08-templates/BEGINNER_GUIDE_TEMPLATE.md`
- `08-templates/CODEX_TASK_TEMPLATE.md`
- `08-templates/INCIDENT_REPORT_TEMPLATE.md`
- `08-templates/PROJECT_DEFINITION_TEMPLATE.md`
- `08-templates/PROJECT_HANDOFF_TEMPLATE.md`
- `08-templates/SKILL_SPEC_TEMPLATE.md`

Deferred zero-byte:

- `08-templates/MONETIZATION_PLAN_TEMPLATE.md`

## 11. Agents — 2 populated

- `09-agents/chief-executive-agent/AGENT_SPEC.md` — `AGT-EXEC-001` — Implemented; Local / Manual / Restricted
- `09-agents/internal-systems-auditor/AGENT_SPEC.md` — `AGT-AUDIT-001` — Implemented; Local / Manual / Read-Only / Restricted; not Active

## 12. Skills — 16 populated, 1 deferred

Populated:

- `10-skills/audit-completion-claim/SKILL_SPEC.md` — `SKL-AUDIT-001` — Implemented; Local / Manual / Read-Only / Restricted; not Active
- `10-skills/audit-agent-authority/SKILL_SPEC.md` — `SKL-AUDIT-002` — Designing
- `10-skills/audit-source-of-truth/SKILL_SPEC.md` — `SKL-AUDIT-003` — Designing
- `10-skills/audit-backup-evidence/SKILL_SPEC.md` — `SKL-AUDIT-004` — Designing
- `10-skills/audit-repository-recovery/SKILL_SPEC.md` — `SKL-AUDIT-005` — Designing
- `10-skills/audit-financial-logic/SKILL_SPEC.md` — `SKL-AUDIT-006` — Designing
- `10-skills/verify-incident-closure/SKILL_SPEC.md` — `SKL-AUDIT-007` — Designing
- `10-skills/verify-human-override/SKILL_SPEC.md` — `SKL-AUDIT-008` — Designing
- `10-skills/prepare-session-start-brief/SKILL_SPEC.md` — `SKL-OPS-001` — Implemented; Local / Manual / Restricted
- `10-skills/manage-task-lifecycle/SKILL_SPEC.md` — `SKL-OPS-002` — Implemented; Local / Manual / Restricted
- `10-skills/prepare-project-handoff/SKILL_SPEC.md` — `SKL-OPS-005` — Designing
- `10-skills/session-end-handoff/SKILL_SPEC.md` — `SKL-OPS-006` — Implemented; Local / Manual / Restricted
- `10-skills/prepare-codex-task/SKILL_SPEC.md` — `SKL-DEV-001` — Designing
- `10-skills/promote-chat-decisions-to-source-of-truth/SKILL_SPEC.md` — `SKL-GOV-001` — Implemented; Local / Manual / Restricted
- `10-skills/verify-backup-package/SKILL_SPEC.md` — `SKL-REC-001` — Designing
- `10-skills/recover-and-verify-repository/SKILL_SPEC.md` — `SKL-REC-002` — Designing

Deferred zero-byte:

- `10-skills/shared-localization/SKILL_SPEC.md` — no ID; not registered

## 13. Archive Boundary

`archive/` contains protected historical evidence:

- `archive/CANONICALIZATION_REPORT.md` — Phase 3B evidence;
- `archive/FOUNDATION_FREEZE_AUDIT.md` — Phase 4A evidence;
- `archive/GIT_FOUNDATION_AUDIT.md` — Phase 4B Git, remote, and clean-clone evidence;
- `archive/exact-duplicates/` — 30 exact-duplicate source documents and `SOURCE_HASHES.sha256`;
- `archive/superseded/` — 9 superseded source documents and `SOURCE_HASHES.sha256`.

Archive files are history/evidence, not current canonical authority, and are not included in the 89-document inventory.

## 14. Repository Control and Runtime Boundary

Verified repository controls:

- Amo OS Git repository — verified at `/Users/amomajal/amo os documents`;
- default branch — `main`;
- Amo-controlled GitHub repository — verified private `MajalDidIt/amo-os`;
- remote `main` push — verified;
- Git clean-clone recovery verification — `Passed`;
- Foundation tag — `foundation-v0.1`, the final verified Foundation ref.

Verified minimum runtime controls:

- minimum local runtime — `Implemented`; Phase 5A merged into `main`;
- runtime mode — `Local / Manual / Restricted`;
- implemented Skills — `prepare-session-start-brief` (`SKL-OPS-001`), `session-end-handoff` (`SKL-OPS-006`), `manage-task-lifecycle` (`SKL-OPS-002`), and `promote-chat-decisions-to-source-of-truth` (`SKL-GOV-001`);
- explicit implementation mapping — four Skills only;
- basic session lifecycle — implemented for manual local use on `main` at `afbd36c4ea7e42e8e232805983cbca2aa9085901`;
- controlled task-state writes — implemented for manual explicit apply on `feat/manage-task-lifecycle`; canonical Task Register only;
- controlled decision promotion — implemented for manual proposal plus exact explicit apply on `feat/decision-promotion`; Decision Log plus narrow current-state/portfolio allowlist only;
- external connections — `None`;
- generated evidence — ignored `.amo-os/runs/`, `.amo-os/sessions/`, and `.amo-os/transactions/`, not canonical authority.

The following capabilities remain unimplemented:

- Chief Executive Agent runtime — `Implemented`; Local / Manual / Restricted; explicit four-Skill coordinator only;
- Internal Systems Auditor runtime — `Implemented`; Local / Manual / Read-Only / Restricted; explicit one-Skill independent auditor, zero canonical-write authority;
- automation — `None`;
- persistent runtime memory — `None`.

Specifications, Registries, templates, and root `AGENTS.md` do not constitute runtime implementation for any other capability.

## 15. Inventory Classification

- Populated paths in Sections 2–12 are required canonical documents.
- The fifteen explicitly labeled zero-byte paths are `Deferred Placeholder`, not missing.
- Archive paths are protected evidence and not active authorities.
- No optional live document or new placeholder is included in this freeze.
