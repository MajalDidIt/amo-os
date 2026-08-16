# AMO OS — SKILL REGISTRY

Version: 0.7
Status: Canonical Active Draft  
Registry Date: 2026-08-16
Owner: Amo

## 1. Purpose

This Registry identifies designed Amo OS Skills and candidate Skill concepts. A Registry row does not prove implementation, testing, connection, or activation.

Detailed Skill specifications control identity when a legacy Registry row conflicts.

## 2. Lifecycle Vocabulary

Permitted lifecycle statuses:

- Designing
- Implemented
- Experimental
- Active
- Suspended
- Retired

`Specification Missing` is a condition, not a lifecycle status.

## 3. Current Truth

- Detailed Skills: 16.
- Registry-only candidate Skills: 16.
- Total registered Skill identities: 32.
- Designing Skills: 27.
- Implemented Skills: 5 — `SKL-AUDIT-001`, `SKL-GOV-001`, `SKL-OPS-001`, `SKL-OPS-002`, and `SKL-OPS-006`.
- Experimental Skills: 0.
- Active Skills: 0.
- `shared-localization` is not registered and has no ID.

Implemented execution modes are recorded separately from lifecycle status:

| Skill | Skill ID | Lifecycle status | Execution mode |
|---|---|---|---|
| prepare-session-start-brief | `SKL-OPS-001` | Implemented | Local / Manual / Restricted |
| manage-task-lifecycle | `SKL-OPS-002` | Implemented | Local / Manual / Restricted |
| session-end-handoff | `SKL-OPS-006` | Implemented | Local / Manual / Restricted |
| promote-chat-decisions-to-source-of-truth | `SKL-GOV-001` | Implemented | Local / Manual / Restricted |
| audit-completion-claim | `SKL-AUDIT-001` | Implemented | Local / Manual / Read-Only / Restricted |

## 4. Detailed Skills

| Skill ID | Name | Lifecycle status | Specification condition | Canonical specification |
|---|---|---|---|---|
| `SKL-AUDIT-001` | audit-completion-claim | Implemented | Detailed | `10-skills/audit-completion-claim/SKILL_SPEC.md` |
| `SKL-AUDIT-002` | audit-agent-authority | Designing | Detailed | `10-skills/audit-agent-authority/SKILL_SPEC.md` |
| `SKL-AUDIT-003` | audit-source-of-truth | Designing | Detailed | `10-skills/audit-source-of-truth/SKILL_SPEC.md` |
| `SKL-AUDIT-004` | audit-backup-evidence | Designing | Detailed | `10-skills/audit-backup-evidence/SKILL_SPEC.md` |
| `SKL-AUDIT-005` | audit-repository-recovery | Designing | Detailed | `10-skills/audit-repository-recovery/SKILL_SPEC.md` |
| `SKL-AUDIT-006` | audit-financial-logic | Designing | Detailed | `10-skills/audit-financial-logic/SKILL_SPEC.md` |
| `SKL-AUDIT-007` | verify-incident-closure | Designing | Detailed | `10-skills/verify-incident-closure/SKILL_SPEC.md` |
| `SKL-AUDIT-008` | verify-human-override | Designing | Detailed | `10-skills/verify-human-override/SKILL_SPEC.md` |
| `SKL-OPS-001` | prepare-session-start-brief | Implemented | Detailed | `10-skills/prepare-session-start-brief/SKILL_SPEC.md` |
| `SKL-OPS-002` | manage-task-lifecycle | Implemented | Detailed | `10-skills/manage-task-lifecycle/SKILL_SPEC.md` |
| `SKL-OPS-005` | prepare-project-handoff | Designing | Detailed | `10-skills/prepare-project-handoff/SKILL_SPEC.md` |
| `SKL-OPS-006` | session-end-handoff | Implemented | Detailed | `10-skills/session-end-handoff/SKILL_SPEC.md` |
| `SKL-DEV-001` | prepare-codex-task | Designing | Detailed | `10-skills/prepare-codex-task/SKILL_SPEC.md` |
| `SKL-GOV-001` | promote-chat-decisions-to-source-of-truth | Implemented | Detailed | `10-skills/promote-chat-decisions-to-source-of-truth/SKILL_SPEC.md` |
| `SKL-REC-001` | verify-backup-package | Designing | Detailed | `10-skills/verify-backup-package/SKILL_SPEC.md` |
| `SKL-REC-002` | recover-and-verify-repository | Designing | Detailed | `10-skills/recover-and-verify-repository/SKILL_SPEC.md` |

## 5. Registry-Only Candidates

| Skill ID | Name | Lifecycle status | Specification condition | Specification path |
|---|---|---|---|---|
| `SKL-OPS-003` | run-daily-operating-cycle | Designing | Specification Missing | — |
| `SKL-OPS-004` | run-weekly-operating-review | Designing | Specification Missing | — |
| `SKL-OPS-007` | classify-and-route-notification | Designing | Specification Missing | — |
| `SKL-CHANGE-001` | manage-controlled-change | Designing | Specification Missing | — |
| `SKL-INC-001` | run-incident-response | Designing | Specification Missing | — |
| `SKL-TOOLS-001` | evaluate-tool-and-subscription | Designing | Specification Missing | — |
| `SKL-PROJ-001` | consolidate-project-requirements | Designing | Specification Missing | — |
| `SKL-DEV-002` | audit-repository-readiness | Designing | Specification Missing | — |
| `SKL-QA-001` | verify-end-to-end-user-flow | Designing | Specification Missing | — |
| `SKL-FIN-002` | create-accountant-ready-export | Designing | Specification Missing | — |
| `SKL-DESIGN-001` | review-video-creative-structure | Designing | Specification Missing | — |
| `SKL-DESIGN-002` | verify-image-aspect-ratio | Designing | Specification Missing | — |
| `SKL-DESIGN-003` | review-mobile-and-desktop-ux | Designing | Specification Missing | — |
| `SKL-QA-002` | verify-definition-of-done | Designing | Specification Missing | — |
| `SKL-MON-001` | create-monetization-plan | Designing | Specification Missing | — |
| `SKL-DOC-001` | prepare-beginner-guide | Designing | Specification Missing | — |

These candidates have no resolving specification path. No implementation work is implied.

## 6. Collision Resolution

| Legacy claim | Canonical result |
|---|---|
| `SKL-OPS-002` — run-daily-operating-cycle | Reassigned to `SKL-OPS-003` |
| `SKL-OPS-003` — manage-task-lifecycle | Replaced by detailed `SKL-OPS-002` |
| `SKL-OPS-005` — classify-and-route-notification | Reassigned to `SKL-OPS-007` |
| `SKL-FIN-001` — audit-financial-logic | Replaced by detailed `SKL-AUDIT-006` |
| `SKL-RECOVERY-001` — prepare-project-handoff | Replaced by detailed `SKL-OPS-005` |
| `SKL-RECOVERY-002` — verify-backup-package | Replaced by detailed `SKL-REC-001` |
| `SKL-DOC-002` — promote-chat-decisions-to-source-of-truth | Replaced by detailed `SKL-GOV-001` |

Replaced legacy rows are not aliases in the canonical inventory.

## 7. Audit Family

The audit family is fixed:

1. `SKL-AUDIT-001` — audit-completion-claim
2. `SKL-AUDIT-002` — audit-agent-authority
3. `SKL-AUDIT-003` — audit-source-of-truth
4. `SKL-AUDIT-004` — audit-backup-evidence
5. `SKL-AUDIT-005` — audit-repository-recovery
6. `SKL-AUDIT-006` — audit-financial-logic
7. `SKL-AUDIT-007` — verify-incident-closure
8. `SKL-AUDIT-008` — verify-human-override

## 8. Registration Requirements

Before a Skill can move beyond Designing, it requires:

- a detailed canonical specification;
- explicit trigger and non-trigger conditions;
- inputs, procedure, outputs, validation, and failure behavior;
- tool/data/approval boundaries;
- test evidence;
- version and maintainer;
- independent review where required;
- Owner approval;
- updated Registry evidence.

## 9. Identity Validation

Expected uniqueness result:

- 32 IDs;
- 32 names;
- no duplicate ID;
- no conflicting name;
- sixteen resolving detailed specification paths;
- zero paths invented for specification-missing candidates.

## 10. Change Rule

Identity, trigger, authority, status, specification path, tool access, data access, or failure behavior changes require evidence, controlled change, and applicable approval.
