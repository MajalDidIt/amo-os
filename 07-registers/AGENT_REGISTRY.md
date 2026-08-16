# AMO OS — AGENT REGISTRY

Version: 0.4
Status: Canonical Active Draft  
Registry Date: 2026-08-07  
Owner: Amo

## 1. Purpose

This Registry identifies designed Amo OS Agents and candidate Agent roles. A Registry row does not prove implementation, testing, connection, scheduling, memory, authority, or activation.

Detailed specifications control identity when a legacy Registry row conflicts.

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

- Current detailed Agents: 2.
- Registry-only candidate Agents: 15.
- Total registered Agent identities: 17.
- Implemented Agents: 2 — `AGT-EXEC-001` and `AGT-AUDIT-001`.
- Designing Agents: 15.
- Experimental Agents: 0.
- Active Agents: 0.

## 4. Detailed Agents

| Agent ID | Name | Type | Criticality | Lifecycle status | Specification condition | Canonical specification |
|---|---|---|---|---|---|---|
| `AGT-EXEC-001` | Chief Executive Agent | Executive Coordination Agent | Tier 1 — Delivery Critical | Implemented | Detailed | `09-agents/chief-executive-agent/AGENT_SPEC.md` |
| `AGT-AUDIT-001` | Internal Systems Auditor | Independent Audit and Assurance Agent | Tier 0 — Governance Critical | Implemented | Detailed | `09-agents/internal-systems-auditor/AGENT_SPEC.md` |

The Auditor reports directly to Amo and may coordinate with the Chief without becoming subordinate to it.

Implemented execution modes are recorded separately from lifecycle status:

| Agent | Agent ID | Lifecycle status | Execution mode |
|---|---|---|---|
| Chief Executive Agent | `AGT-EXEC-001` | Implemented | Local / Manual / Restricted |
| Internal Systems Auditor | `AGT-AUDIT-001` | Implemented | Local / Manual / Read-Only / Restricted |

## 5. Registry-Only Candidates

| Agent ID | Name | Lifecycle status | Specification condition | Specification path |
|---|---|---|---|---|
| `AGT-OPS-001` | Task Operations Agent | Designing | Specification Missing | — |
| `AGT-OPS-002` | Notification Agent | Designing | Specification Missing | — |
| `AGT-OPS-003` | Tool and Cost Management Agent | Designing | Specification Missing | — |
| `AGT-OPS-004` | Backup and Recovery Agent | Designing | Specification Missing | — |
| `AGT-INC-001` | Incident Response Coordinator | Designing | Specification Missing | — |
| `AGT-FIN-001` | Finance and Profitability Agent | Designing | Specification Missing | — |
| `AGT-SEC-001` | Security and Access Agent | Designing | Specification Missing | — |
| `AGT-CHANGE-001` | Change Management Agent | Designing | Specification Missing | — |
| `AGT-REVIEW-001` | Weekly Review Agent | Designing | Specification Missing | — |
| `AGT-ATLAS-001` | Atlas Project Manager | Designing | Specification Missing | — |
| `AGT-ATLAS-002` | Atlas Financial Reconciliation Agent | Designing | Specification Missing | — |
| `AGT-UNIVERSE-001` | Alireza Universe Project Manager | Designing | Specification Missing | — |
| `AGT-CARWASH-001` | Morteza Carwash Project Manager | Designing | Specification Missing | — |
| `AGT-TARANE-001` | Tarane Project Manager | Designing | Specification Missing | — |
| `AGT-CREATIVE-001` | Creative Quality Director Agent | Designing | Specification Missing | — |

These candidates have no resolving specification path. No implementation work is implied.

## 6. Registration Requirements

Before an Agent can move beyond Designing, it requires:

- a detailed canonical specification;
- defined mission, scope, non-goals, inputs, outputs, and authority;
- final human authority;
- tool, data, memory, cost, failure, suspension, and shutdown boundaries;
- test and validation evidence;
- independent review where required;
- Owner approval;
- updated Registry evidence.

## 7. Authority Boundary

No Agent may infer authority from its name, criticality, or Registry presence.

The current detailed Agents remain recommendation/read-only oriented according to their specifications. No Agent may spend money, alter ownership, expose protected data, deploy production, or activate another capability without explicit authority.

## 8. Identity Validation

Canonical Agent IDs:

- `AGT-EXEC-001`
- `AGT-AUDIT-001`
- `AGT-OPS-001`
- `AGT-OPS-002`
- `AGT-OPS-003`
- `AGT-OPS-004`
- `AGT-INC-001`
- `AGT-FIN-001`
- `AGT-SEC-001`
- `AGT-CHANGE-001`
- `AGT-REVIEW-001`
- `AGT-ATLAS-001`
- `AGT-ATLAS-002`
- `AGT-UNIVERSE-001`
- `AGT-CARWASH-001`
- `AGT-TARANE-001`
- `AGT-CREATIVE-001`

Expected uniqueness result: 17 IDs, 17 names, no duplicates.

## 9. Change Rule

Identity, mission, authority, status, specification path, tool access, data access, memory, reporting line, or shutdown changes require evidence, a controlled change record, and applicable Owner approval.
