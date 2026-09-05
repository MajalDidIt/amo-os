# AMO OS — FOUNDATION MANIFEST

Version: 0.7
Status: Canonical Active Draft  
Freeze Date: 2026-08-07  
Owner: Amo

## 1. Purpose and Canonical Root

This Manifest records the frozen Foundation package, its Phase 4B Git-controlled state, and its evidence boundary.

Canonical root:

`/Users/amomajal/amo os documents`

The live package contains 89 canonical Markdown documents outside `archive/`: 74 populated required documents and 15 present zero-byte deferred placeholders.

Archive evidence is protected history, not active canonical authority, and is excluded from the 89-document count.

## 2. State Definitions

- `Required Canonical` — populated live authority or operational routing document required by the frozen package.
- `Deferred` — approved zero-byte location retained as a `Deferred Placeholder`.
- `Present` — the path resolves with the exact listed casing.
- `Canonical; no explicit status field` — the populated document is canonical, but its own header does not declare a status.
- `Designing` — a capability definition exists, but no implementation, experiment, activation, or runtime is proven.

There are no optional live documents in this freeze set.

## 3. Canonical File Manifest

| Canonical path | Document type | Package state | Presence | Current document status | Agent/Skill implementation state |
|---|---|---|---|---|---|
| `01-constitution/AMO_OS_CONSTITUTION.md` | Constitution | Required Canonical | Present | Draft | N/A |
| `01-constitution/EMERGENCY_AUTHORITY.md` | Authority policy | Required Canonical | Present | Active Draft | N/A |
| `01-constitution/ETHICS_AND_RESTRICTIONS.md` | Ethics and restrictions | Required Canonical | Present | Active Draft | N/A |
| `01-constitution/GLOBAL_INSTRUCTIONS.md` | Instruction policy | Deferred | Present | Deferred Placeholder | N/A |
| `01-constitution/GOALS_AND_VISION.md` | Goals and vision | Required Canonical | Present | Canonical; no explicit status field | N/A |
| `01-constitution/HUMAN_OVERRIDE_POLICY.md` | Policy | Required Canonical | Present | Active Draft | N/A |
| `01-constitution/USER_PROFILE.md` | Operational profile | Required Canonical | Present | Privacy-Minimized Operational Draft | N/A |
| `02-governance/ACCESS_AND_CREDENTIALS_POLICY.md` | Policy | Deferred | Present | Deferred Placeholder | N/A |
| `02-governance/APPROVAL_MATRIX.md` | Approval matrix | Required Canonical | Present | Canonical; no explicit status field | N/A |
| `02-governance/CHANGE_MANAGEMENT_POLICY.md` | Policy | Required Canonical | Present | Active Draft | N/A |
| `02-governance/DATA_AUTHORITY_POLICY.md` | Authority policy | Required Canonical | Present | Active Draft | N/A |
| `02-governance/DECISION_POLICY.md` | Policy | Required Canonical | Present | Canonical; no explicit status field | N/A |
| `02-governance/GLOSSARY.md` | Glossary | Deferred | Present | Deferred Placeholder | N/A |
| `02-governance/INTERNAL_AUDIT_PROTOCOL.md` | Protocol | Deferred | Present | Deferred Placeholder | N/A |
| `02-governance/MEMORY_CLASSIFICATION.md` | Classification | Required Canonical | Present | Active Draft | N/A |
| `02-governance/ORGANIZATIONAL_QUALITY_STANDARD.md` | Standard | Required Canonical | Present | Canonical; no explicit status field | N/A |
| `02-governance/RISK_MANAGEMENT_POLICY.md` | Policy | Deferred | Present | Deferred Placeholder | N/A |
| `02-governance/SECURITY_REVIEW_STANDARD.md` | Standard | Deferred | Present | Deferred Placeholder | N/A |
| `02-governance/SOURCE_OF_TRUTH_POLICY.md` | Policy | Required Canonical | Present | Canonical; no explicit status field | N/A |
| `02-governance/VERSION_CONTROL_POLICY.md` | Policy | Deferred | Present | Deferred Placeholder | N/A |
| `03-finance/CASH_AND_RUNWAY_POLICY.md` | Policy | Deferred | Present | Deferred Placeholder | N/A |
| `03-finance/ECONOMIC_SURVIVAL_POLICY.md` | Policy | Required Canonical | Present | Canonical; no explicit status field | N/A |
| `03-finance/FINANCIAL_REPORTING_STANDARD.md` | Standard | Deferred | Present | Deferred Placeholder | N/A |
| `04-organization/AGENT_CREATION_STANDARD.md` | Standard | Required Canonical | Present | Canonical; no explicit status field | N/A |
| `04-organization/ORGANIZATION_MAP.md` | Organization map | Required Canonical | Present | Foundational Draft | N/A |
| `04-organization/PROJECT_CLASSIFICATION.md` | Classification | Required Canonical | Present | Canonical; no explicit status field | N/A |
| `04-organization/PROJECT_LIFECYCLE.md` | Lifecycle definition | Required Canonical | Present | Canonical; no explicit status field | N/A |
| `04-organization/PROJECT_PRIORITY_POLICY.md` | Policy | Deferred | Present | Deferred Placeholder | N/A |
| `04-organization/PROJECT_STATUS_STANDARD.md` | Standard | Deferred | Present | Deferred Placeholder | N/A |
| `04-organization/ROLE_CATALOG.md` | Role catalog | Required Canonical | Present | Foundational Draft | N/A |
| `04-organization/SKILL_CREATION_STANDARD.md` | Standard | Required Canonical | Present | Canonical; no explicit status field | N/A |
| `05-operations/COMMUNICATION_POLICY.md` | Policy | Required Canonical | Present | Active Draft | N/A |
| `05-operations/DAILY_OPERATING_PROTOCOL.md` | Protocol | Required Canonical | Present | Active Draft | N/A |
| `05-operations/DEFINITION_OF_DONE.md` | Completion standard | Required Canonical | Present | Active Draft | N/A |
| `05-operations/INCIDENT_RESPONSE_PLAN.md` | Plan | Required Canonical | Present | Active Draft | N/A |
| `05-operations/NOTIFICATION_POLICY.md` | Policy | Required Canonical | Present | Active Draft | N/A |
| `05-operations/PROJECT_DELIVERY_STANDARD.md` | Standard | Required Canonical | Present | Canonical Active Draft | N/A |
| `05-operations/SESSION_START_PROTOCOL.md` | Protocol | Required Canonical | Present | Active Draft | N/A |
| `05-operations/TASK_MANAGEMENT_POLICY.md` | Policy | Required Canonical | Present | Active Draft | N/A |
| `05-operations/WEEKLY_REVIEW_PROTOCOL.md` | Protocol | Required Canonical | Present | Active Draft | N/A |
| `06-continuity/BACKUP_AND_RECOVERY_POLICY.md` | Policy | Required Canonical | Present | Canonical; no explicit status field | N/A |
| `06-continuity/PROJECT_HANDOFF_STANDARD.md` | Standard | Deferred | Present | Deferred Placeholder | N/A |
| `06-continuity/REPOSITORY_RECOVERY_PROTOCOL.md` | Protocol | Required Canonical | Present | Active Draft | N/A |
| `07-registers/AGENT_REGISTRY.md` | Register | Required Canonical | Present | Canonical Active Draft | 17 Agents; 2 Implemented; 15 Designing; 0 Active |
| `07-registers/ASSUMPTION_LOG.md` | Register | Required Canonical | Present | Active Draft | N/A |
| `07-registers/BACKUP_REGISTER.md` | Register | Required Canonical | Present | Active Draft | N/A |
| `07-registers/CHANGE_REGISTER.md` | Register | Required Canonical | Present | Active Draft | N/A |
| `07-registers/DECISION_LOG.md` | Register | Required Canonical | Present | Active Draft | N/A |
| `07-registers/HUMAN_OVERRIDE_REGISTER.md` | Register | Required Canonical | Present | Active Draft | N/A |
| `07-registers/INCIDENT_REGISTER.md` | Register | Required Canonical | Present | Active Draft | N/A |
| `07-registers/LESSONS_LEARNED.md` | Register | Required Canonical | Present | Active Draft | N/A |
| `07-registers/QUALITY_INCIDENT_LOG.md` | Register | Deferred | Present | Deferred Placeholder | N/A |
| `07-registers/RISK_REGISTER.md` | Register | Required Canonical | Present | Active Draft | N/A |
| `07-registers/SKILL_REGISTRY.md` | Register | Required Canonical | Present | Canonical Active Draft | 32 Skills; 5 Implemented; 27 Designing; 0 Active |
| `07-registers/TASK_REGISTER.md` | Register | Required Canonical | Present | Active Draft | N/A |
| `07-registers/TOOL_AND_SUBSCRIPTION_REGISTER.md` | Register | Required Canonical | Present | Active Draft | N/A |
| `08-templates/AGENT_SPEC_TEMPLATE.md` | Template | Required Canonical | Present | Active Draft | N/A |
| `08-templates/BEGINNER_GUIDE_TEMPLATE.md` | Template | Required Canonical | Present | Active Draft | N/A |
| `08-templates/CODEX_TASK_TEMPLATE.md` | Template | Required Canonical | Present | Active Draft | N/A |
| `08-templates/INCIDENT_REPORT_TEMPLATE.md` | Template | Required Canonical | Present | Active Draft | N/A |
| `08-templates/MONETIZATION_PLAN_TEMPLATE.md` | Template | Deferred | Present | Deferred Placeholder | N/A |
| `08-templates/PROJECT_DEFINITION_TEMPLATE.md` | Template | Required Canonical | Present | Active Draft | N/A |
| `08-templates/PROJECT_HANDOFF_TEMPLATE.md` | Template | Required Canonical | Present | Active Draft | N/A |
| `08-templates/SKILL_SPEC_TEMPLATE.md` | Template | Required Canonical | Present | Active Draft | N/A |
| `09-agents/chief-executive-agent/AGENT_SPEC.md` | Agent specification | Required Canonical | Present | Active Draft | Implemented — Local / Manual / Restricted |
| `09-agents/internal-systems-auditor/AGENT_SPEC.md` | Agent specification | Required Canonical | Present | Active Draft | Implemented / Not Active |
| `10-skills/audit-agent-authority/SKILL_SPEC.md` | Skill specification | Required Canonical | Present | Active Draft | Designing |
| `10-skills/audit-backup-evidence/SKILL_SPEC.md` | Skill specification | Required Canonical | Present | Active Draft | Designing |
| `10-skills/audit-completion-claim/SKILL_SPEC.md` | Skill specification | Required Canonical | Present | Active Draft | Implemented / Not Active |
| `10-skills/audit-financial-logic/SKILL_SPEC.md` | Skill specification | Required Canonical | Present | Active Draft | Designing |
| `10-skills/audit-repository-recovery/SKILL_SPEC.md` | Skill specification | Required Canonical | Present | Active Draft | Designing |
| `10-skills/audit-source-of-truth/SKILL_SPEC.md` | Skill specification | Required Canonical | Present | Active Draft | Designing |
| `10-skills/manage-task-lifecycle/SKILL_SPEC.md` | Skill specification | Required Canonical | Present | Active Draft | Implemented — Local / Manual / Restricted |
| `10-skills/prepare-codex-task/SKILL_SPEC.md` | Skill specification | Required Canonical | Present | Active Draft | Designing |
| `10-skills/prepare-project-handoff/SKILL_SPEC.md` | Skill specification | Required Canonical | Present | Active Draft | Designing |
| `10-skills/prepare-session-start-brief/SKILL_SPEC.md` | Skill specification | Required Canonical | Present | Active Draft | Implemented — Local / Manual / Restricted |
| `10-skills/promote-chat-decisions-to-source-of-truth/SKILL_SPEC.md` | Skill specification | Required Canonical | Present | Active Draft | Implemented — Local / Manual / Restricted |
| `10-skills/recover-and-verify-repository/SKILL_SPEC.md` | Skill specification | Required Canonical | Present | Active Draft | Designing |
| `10-skills/session-end-handoff/SKILL_SPEC.md` | Skill specification | Required Canonical | Present | Active Draft | Implemented — Local / Manual / Restricted |
| `10-skills/shared-localization/SKILL_SPEC.md` | Skill specification | Deferred | Present | Deferred Placeholder | Not registered; not implemented |
| `10-skills/verify-backup-package/SKILL_SPEC.md` | Skill specification | Required Canonical | Present | Active Draft | Designing |
| `10-skills/verify-human-override/SKILL_SPEC.md` | Skill specification | Required Canonical | Present | Active Draft | Designing |
| `10-skills/verify-incident-closure/SKILL_SPEC.md` | Skill specification | Required Canonical | Present | Active Draft | Designing |
| `ACTIVE_PROJECTS.md` | Portfolio authority | Required Canonical | Present | Canonical Active Draft | N/A |
| `AGENTS.md` | Codex instruction router | Required Canonical | Present | Canonical instruction router | N/A |
| `CURRENT_STATE.md` | Current-state authority | Required Canonical | Present | Canonical Active Draft | N/A |
| `FOUNDATION_MANIFEST.md` | Foundation manifest | Required Canonical | Present | Canonical Active Draft | N/A |
| `FOUNDATION_V1_INVENTORY.md` | Foundation inventory | Required Canonical | Present | Canonical Active Draft | N/A |
| `README.md` | Orientation | Required Canonical | Present | Canonical Active Draft | N/A |

## 4. Archive Evidence

| Evidence path | State | Authority boundary |
|---|---|---|
| `archive/CANONICALIZATION_REPORT.md` | Present | Phase 3B historical evidence |
| `archive/FOUNDATION_FREEZE_AUDIT.md` | Present | Phase 4A freeze evidence |
| `archive/GIT_FOUNDATION_AUDIT.md` | Present | Phase 4B Git, remote, and clean-clone evidence |
| `archive/exact-duplicates/` | Present — 30 source documents plus hash manifest | Protected duplicate history |
| `archive/superseded/` | Present — 9 source documents plus hash manifest | Protected superseded history |

Archived material must never override a live canonical source.

## 5. Authority Order

1. current explicit Owner decision;
2. `01-constitution/AMO_OS_CONSTITUTION.md`;
3. applicable constitutional or governance policy;
4. `CURRENT_STATE.md`;
5. `ACTIVE_PROJECTS.md`;
6. the subject-specific canonical register;
7. a detailed Agent or Skill specification for capability identity;
8. an approved operational standard or template;
9. protected historical evidence under `archive/`.

Root `AGENTS.md` routes Codex into these authorities and is not a competing policy source.

## 6. Runtime and Repository Boundary

| Component | Verified state |
|---|---|
| Amo OS Git repository | Verified at `/Users/amomajal/amo os documents` |
| Default branch | `main` |
| Amo-controlled GitHub repository | Verified — private `MajalDidIt/amo-os` |
| Remote `main` push | Verified |
| Git clean-clone recovery verification | Verified, including Restricted Runtime v0.1 clean-clone operation |
| Foundation tag | `foundation-v0.1` — final verified Foundation ref |
| Restricted Runtime v0.1 | Verified — Local / Manual / Restricted |
| Runtime mode | Local / Manual / Restricted |
| Skill runner | Implemented — explicit implementation map only |
| Implemented Skills | `prepare-session-start-brief` (`SKL-OPS-001`); `session-end-handoff` (`SKL-OPS-006`); `manage-task-lifecycle` (`SKL-OPS-002`); `promote-chat-decisions-to-source-of-truth` (`SKL-GOV-001`); `audit-completion-claim` (`SKL-AUDIT-001`, read-only) |
| Basic session lifecycle | Implemented for manual local use on `main` at `afbd36c4ea7e42e8e232805983cbca2aa9085901` |
| Controlled task-state writes | Implemented for manual explicit apply on `feat/manage-task-lifecycle`; canonical Task Register only |
| Controlled decision promotion | Implemented for manual proposal plus exact explicit apply on `feat/decision-promotion`; Decision Log plus narrow current-state/portfolio allowlist only |
| Chief Executive Agent runtime | Implemented — Local / Manual / Restricted; explicit four-Skill coordinator only |
| Internal Systems Auditor runtime | Implemented — Local / Manual / Read-Only / Restricted; independent, explicit one-Skill mapping, zero canonical-write authority |
| LLM advisory layer | Implemented — provider-neutral, advisory-only, local loopback configuration only |
| First local model provider | Ollama through `http://localhost:11434` or `http://127.0.0.1:11434`; selected model `qwen3:4b`; cloud model variants rejected |
| Local model evaluation | Phase 7C failed for `qwen3:4b`; evidence: `archive/LOCAL_MODEL_QUALITY_EVALUATION.md`; no model quality release is approved |
| Model authority | Advisory Only; no direct writes, tools, approval, shell, activation, automation, or persistent memory |
| External connections | None |
| Automation | None |
| Persistent runtime memory | None |

## 7. Validation Rule

The Phase 4A freeze passes only when:

- exactly 89 live Markdown documents exist outside `archive/`;
- exactly 74 are populated and 15 are zero-byte deferred placeholders;
- every listed path resolves with exact casing;
- no unexpected populated duplicate exists;
- 17 Agent IDs and 32 Skill IDs are unique;
- every detailed specification path resolves;
- Chief Executive Agent and Internal Systems Auditor are Implemented in their restricted manual modes; the other 15 Agents remain Designing and none is Active;
- `prepare-session-start-brief`, `session-end-handoff`, `manage-task-lifecycle`, `promote-chat-decisions-to-source-of-truth`, and `audit-completion-claim` are Implemented, the other 27 registered Skills remain Designing, and no Skill is Active;
- references, provenance, privacy, and high-confidence secret scans pass;
- the Manifest and Inventory match the filesystem;
- `foundation-v0.1` remains fixed at the verified documentation Foundation while local and remote `main` may advance only through approved runtime changes;
- both recovery copies remain unchanged.
