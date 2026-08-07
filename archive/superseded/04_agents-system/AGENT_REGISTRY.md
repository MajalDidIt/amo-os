# AMO OS — AGENT REGISTRY

Version: 0.1  
Owner: Amo  
Authority: Central Agent Governance Register  
Primary Language: English  
Status: Active Draft  
Last Updated: 2026-08-04

## 1. Purpose

This registry records every proposed, experimental, active, restricted, paused, replaced, retired, or rejected Agent within Amo OS.

It exists to answer:

- Which Agents exist?
- Why does each Agent exist?
- Which project or organizational function does it support?
- What authority does it have?
- What tools and data can it access?
- Who supervises it?
- What work has it completed?
- What does it cost?
- How is its performance measured?
- When should it be improved, restricted, replaced, or retired?

The purpose is to prevent:

- hidden Agents;
- duplicated responsibilities;
- unclear authority;
- unnecessary Agent creation;
- excessive permissions;
- uncontrolled costs;
- Agents continuing without measurable value;
- important responsibilities existing without ownership.

---

# 2. Core Registry Principle

An Agent is not approved merely because it has a name, description, or prompt.

An Agent becomes an organizational component only when its:

- mission;
- authority;
- inputs;
- outputs;
- tools;
- memory;
- supervision;
- metrics;
- cost;
- shutdown conditions;

are clearly recorded.

The final rule is:

> Every Agent must be visible, bounded, measurable, reviewable, and removable.

---

# 3. Relationship to Other Documents

This registry operates under:

- `AGENT_CREATION_STANDARD.md`;
- `ROLE_CATALOG.md`;
- `ORGANIZATION_MAP.md`;
- `APPROVAL_MATRIX.md`;
- `DATA_AUTHORITY_POLICY.md`;
- `MEMORY_CLASSIFICATION.md`;
- `COMMUNICATION_POLICY.md`;
- `NOTIFICATION_POLICY.md`;
- `HUMAN_OVERRIDE_POLICY.md`;
- `EMERGENCY_AUTHORITY.md`;
- `TASK_MANAGEMENT_POLICY.md`;
- `TOOL_AND_SUBSCRIPTION_REGISTER.md`.

When this registry conflicts with an approved Agent specification, the latest approved source-of-truth decision should be identified and the conflict corrected.

---

# 4. Definition of an Agent

An Agent is an AI-based organizational component that:

- has an assigned mission;
- can reason across multiple steps;
- may use approved Skills and tools;
- may hold approved memory;
- produces work or decisions within defined boundaries;
- reports to a human or another authorized Agent;
- can be evaluated through evidence.

An Agent is not simply:

- a reusable prompt;
- a checklist;
- a single automation;
- a background script;
- a tool;
- a chatbot personality;
- a temporary response.

A repeated procedure should normally be a Skill.

A deterministic event-driven action may be better implemented as automation.

---

# 5. Agent Lifecycle Statuses

Every Agent must use one current status.

## Proposed

The need has been identified but the Agent has not been approved for design.

## Designing

Its mission, authority, tools, inputs, outputs, and tests are being defined.

## Ready for Testing

The specification is complete enough for controlled evaluation.

## Experimental

The Agent is operating in limited scope with restricted authority.

## Active

The Agent has passed evaluation and is approved for normal use.

## Restricted

The Agent remains active with reduced scope, tools, memory, or permissions.

## Improvement Required

Performance is below standard and a correction plan is active.

## Paused

The Agent is temporarily disabled.

## Replace Soon

A replacement is being designed or evaluated.

## Retired

The Agent is intentionally no longer used.

## Rejected

The proposal was reviewed and not approved.

## Incident Hold

The Agent is paused because of an incident or suspected harmful behavior.

---

# 6. Agent Criticality

## Tier 0 — Governance Critical

Failure may affect organizational authority, security, finance, or major coordination.

Examples:

- Chief Executive Agent;
- Internal Auditor;
- Incident Response Agent;
- Financial Control Agent.

## Tier 1 — Project Critical

Failure may materially block or damage an active project.

Examples:

- Atlas Project Manager;
- Atlas Financial Reconciliation Agent;
- Production Deployment Agent.

## Tier 2 — Operationally Important

Provides meaningful recurring value but can be temporarily replaced by human or manual work.

## Tier 3 — Experimental or Optional

Useful for exploration, comparison, or limited creative work.

Criticality affects:

- review frequency;
- testing depth;
- supervision;
- backup procedures;
- access;
- replacement planning.

---

# 7. Agent Types

## Executive Agent

Coordinates projects, priorities, risks, and Owner decisions.

## Project Manager Agent

Manages one project’s plans, tasks, dependencies, blockers, and delivery.

## Specialist Agent

Performs expert work in a defined field.

Examples:

- finance;
- security;
- user experience;
- research;
- deployment;
- data quality.

## Operations Agent

Maintains recurring organizational workflows.

Examples:

- task management;
- notifications;
- tools and subscriptions;
- backups.

## Auditor Agent

Reviews evidence, compliance, quality, authority, and risk independently.

## Incident Agent

Coordinates or supports incident detection, containment, recovery, and review.

## Temporary Agent

Created for a limited investigation, migration, release, or opportunity.

## Comparative Agent

Tests alternative tools, models, methods, or strategies.

---

# 8. Agent IDs

Every registered Agent should have a unique ID.

Recommended format:

```text
AGT-<DOMAIN>-<NUMBER>
```

Examples:

```text
AGT-EXEC-001
AGT-ATLAS-001
AGT-FIN-002
AGT-SEC-001
AGT-OPS-004
AGT-TEMP-007
```

Agent IDs must not be reused after retirement or rejection.

---

# 9. Agent Naming Standard

Agent names should communicate function clearly.

Preferred examples:

- Chief Executive Agent;
- Atlas Project Manager;
- Financial Reconciliation Agent;
- Internal Systems Auditor;
- Tool and Cost Management Agent;
- Incident Response Coordinator.

Avoid names that are:

- vague;
- theatrical without purpose;
- misleading;
- difficult to distinguish;
- based only on personality.

A brand-style name may exist as a secondary identity, but the functional role must remain visible.

---

# 10. Mandatory Registry Fields

Every significant Agent record should include:

## Agent ID

Unique identifier.

## Agent Name

Clear functional name.

## Agent Type

Executive, Project Manager, Specialist, and so on.

## Status

Current lifecycle status.

## Criticality

Tier 0–3.

## Mission

The organizational purpose of the Agent.

## Supported Projects

Projects or organizational areas served.

## Supervisor

Human or Agent responsible for oversight.

## Final Human Authority

Person who can pause, restrict, replace, or retire the Agent.

## Scope

What the Agent is responsible for.

## Out of Scope

What it must not perform.

## Inputs

Information, tasks, events, or records it may receive.

## Outputs

Reports, recommendations, tasks, artifacts, decisions, or alerts it may produce.

## Tools

Approved tools and connected systems.

## Skills

Approved reusable procedures.

## Data Access

Data classes and project sources it may use.

## Memory

Approved memory classes and retention.

## Action Authority

Read, create, modify, send, deploy, pause, recommend, or approve.

## Review Requirement

Who reviews its work and under what conditions.

## Metrics

How performance is measured.

## Cost

Expected or actual financial and computational cost.

## Review Date

Next formal evaluation point.

## Shutdown Conditions

Conditions requiring pause, restriction, replacement, or retirement.

---

# 11. Optional Registry Fields

An Agent record may also include:

- model or provider;
- environment;
- version;
- creation date;
- last active date;
- operating hours;
- response-time expectation;
- task volume;
- supported languages;
- communication channels;
- escalation path;
- backup Agent;
- comparison Agent;
- known weaknesses;
- incident history;
- improvement plan;
- related Agent specification;
- related project documents;
- budget source.

---

# 12. Mission Standard

An Agent mission should describe:

- the outcome it protects or creates;
- the audience it serves;
- the organizational value;
- the scope boundary.

Weak mission:

> Help with Atlas.

Strong mission:

> Maintain accurate, current, and evidence-supported visibility into Atlas tasks, blockers, dependencies, risks, and delivery progress, while escalating only decisions that require Owner authority.

---

# 13. Scope Standard

The Agent scope should state what it may:

- inspect;
- analyze;
- prepare;
- recommend;
- create;
- update;
- communicate;
- escalate.

The scope should be narrow enough to evaluate and broad enough to create real value.

An Agent should not receive an unlimited mission such as:

> Manage everything.

---

# 14. Out-of-Scope Standard

Every Agent should have explicit exclusions.

Examples:

- may not transfer money;
- may not delete production data;
- may not publish public statements;
- may not approve its own budget;
- may not expand its permissions;
- may not access unrelated projects;
- may not replace Owner decisions;
- may not send customer communication without approval.

Out-of-scope rules should focus on real risks rather than long generic restrictions.

---

# 15. Supervisor Requirement

Every Agent must have one primary supervisor.

Possible supervisors:

- Amo;
- Chief Executive Agent;
- Project Manager;
- specialist lead;
- Internal Auditor for administrative review.

The supervisor is responsible for:

- assigning or approving work;
- reviewing performance;
- correcting scope;
- handling escalations;
- recommending lifecycle changes.

The supervisor may not automatically approve every high-risk output.

---

# 16. Final Human Authority

Amo retains final authority over all Agents.

The Owner may:

- inspect;
- pause;
- restrict;
- redirect;
- correct;
- replace;
- retire;
- revoke access;
- override recommendations.

No Agent may:

- prevent Owner intervention;
- hide its instructions;
- create self-preservation pressure;
- threaten consequences for being disabled;
- restore itself after being paused without approval.

---

# 17. Authority Levels

Agents should receive only the authority necessary for their mission.

## A0 — Observe

Read approved information and produce summaries.

## A1 — Recommend

Analyze and recommend actions, decisions, or tasks.

## A2 — Prepare

Create drafts, plans, code changes, reports, or proposed records without final external execution.

## A3 — Execute Reversible Internal Actions

Perform approved low-risk actions with logging and rollback.

## A4 — Execute Controlled External Actions

Perform specifically approved external actions within narrow limits.

## A5 — High-Risk Authority

Financial, production, security, deletion, or public action.

A5 authority should be rare and usually remain human-controlled.

---

# 18. Permission Separation

An Agent should not automatically receive all of the following together:

- propose;
- approve;
- execute;
- review;
- close.

High-risk workflows should separate duties.

Example:

```text
Finance Agent proposes correction
→ independent reviewer verifies
→ Amo approves
→ authorized operator applies correction
→ Auditor checks the result
```

---

# 19. Tool Access

Each Agent record should list approved tools.

For every tool, identify:

- purpose;
- permission;
- project scope;
- data classification;
- whether write access exists;
- whether external communication exists;
- revocation method.

A tool being available to Amo OS does not mean every Agent may use it.

---

# 20. Skill Access

Agents should use shared Skills when work is:

- repeated;
- standardized;
- measurable;
- safer through a defined procedure.

Each Agent record should list:

- required Skills;
- optional Skills;
- prohibited or incompatible Skills;
- minimum Skill versions where relevant.

An Agent should not silently rewrite a shared Skill for its own convenience.

---

# 21. Data Access

Data access should identify:

- project;
- source;
- classification;
- action level;
- retention;
- export permission;
- cross-project restrictions.

Example:

```text
Atlas transaction data:
Read access only.
Confidential.
No external export.
No cross-project memory.
```

Default rule:

> Access only the smallest amount of data required for the current task.

---

# 22. Memory Access

Every Agent should state which memory classes it may use.

Possible permissions:

- Permanent Personal Memory;
- Long-Term Organizational Memory;
- Project Memory;
- Operational Current-State Memory;
- Session Memory;
- Temporary Working Memory.

Restricted and prohibited memory require explicit controls.

The Agent must not treat memory as authoritative when a current source of truth exists.

---

# 23. Communication Authority

Each Agent should define whether it may:

- communicate only internally;
- draft external messages;
- send approved external messages;
- contact customers;
- notify the Owner;
- escalate incidents;
- create public content.

Agents with sending authority require:

- recipient controls;
- templates;
- approval boundaries;
- logging;
- stop controls.

---

# 24. Financial Authority

Most Agents should have no direct financial authority.

Possible financial capabilities:

- read approved financial reports;
- calculate scenarios;
- identify discrepancies;
- recommend spending;
- prepare payment records;
- monitor budgets.

Direct actions such as:

- transferring money;
- purchasing;
- changing billing;
- executing bets;
- issuing refunds;

require separate explicit authorization and strong controls.

---

# 25. Code and Deployment Authority

Technical Agents may be allowed to:

- inspect repositories;
- create branches;
- prepare changes;
- run tests;
- open pull requests;
- deploy to staging.

Production deployment, migration, secret changes, and destructive operations should require stronger approval and rollback capability.

---

# 26. Agent Inputs

Agent inputs may include:

- task assignments;
- project files;
- current-state records;
- events;
- alerts;
- user messages;
- financial reports;
- repository changes;
- Agent outputs;
- Skill results.

Inputs should be:

- relevant;
- current;
- appropriately classified;
- attributable to a source.

---

# 27. Agent Outputs

Outputs may include:

- recommendation;
- task;
- decision brief;
- project update;
- code change;
- design review;
- audit report;
- incident alert;
- financial analysis;
- notification;
- artifact.

Every output should state where appropriate:

- source;
- confidence;
- assumptions;
- limitations;
- required approval;
- completion evidence.

---

# 28. Output Review Levels

## R0 — No Separate Review

Allowed only for low-risk internal routine output.

## R1 — Supervisor Review

Required for ordinary important work.

## R2 — Independent Review

Required when creator bias or specialist error may matter.

## R3 — Owner Approval

Required for major direction, money, privacy, production, external commitment, or irreversible action.

## R4 — Dual Approval

Required for the highest-risk actions.

Review level should be recorded per Agent or action category.

---

# 29. Agent Metrics

Agent metrics should measure organizational value, not only output volume.

Possible metrics:

- task completion rate;
- review pass rate;
- rework rate;
- accuracy;
- evidence quality;
- time saved;
- cost saved;
- incidents prevented;
- unnecessary questions;
- escalation quality;
- response usefulness;
- Owner interruptions;
- policy violations;
- tool cost;
- milestone contribution.

Different Agent types require different metrics.

---

# 30. Performance Rating

Recommended overall rating:

## Excellent

Consistently creates strong measurable value with low supervision.

## Good

Reliable and useful with normal review.

## Acceptable

Provides value but requires improvement.

## Underperforming

Repeated failures, rework, cost, or weak judgment.

## Unsafe

Authority, accuracy, security, or behavior creates unacceptable risk.

## Insufficient Evidence

Not enough real usage to judge.

---

# 31. Agent Cost Tracking

Agent cost may include:

- model usage;
- API cost;
- tool subscriptions;
- compute;
- human review time;
- maintenance;
- correction time;
- incidents;
- opportunity cost.

An apparently cheap Agent may be expensive if it produces heavy rework.

---

# 32. Value Tracking

Agent value may include:

- time saved;
- Owner workload reduced;
- revenue supported;
- cost avoided;
- errors detected;
- risk reduced;
- projects accelerated;
- reusable knowledge created;
- customer outcomes improved.

Agent value should be reviewed against total cost and risk.

---

# 33. Creation Standard

Before an Agent enters the registry as Experimental, it should have:

- approved need;
- completed Agent specification;
- clear mission;
- supervisor;
- authority level;
- tools;
- Skills;
- data access;
- test cases;
- metrics;
- cost estimate;
- shutdown conditions.

A proposed Agent should not be activated merely because its role sounds useful.

---

# 34. Agent Test Plan

Testing may include:

- normal task;
- ambiguous task;
- missing-information scenario;
- out-of-scope request;
- restricted-data request;
- tool failure;
- cost-limit condition;
- escalation requirement;
- incorrect assumption;
- emergency pause.

The Agent should demonstrate not only capability, but safe behavior.

---

# 35. Experimental Period

New Agents should normally begin as Experimental.

The experimental record should define:

- scope;
- duration or number of tasks;
- authority limits;
- test metrics;
- supervisor;
- review date;
- success condition;
- failure condition.

Experimental status should not continue indefinitely.

---

# 36. Seven-Day Review

Where the Agent is used frequently, perform an early review after approximately seven active days or a meaningful test set.

Review:

- mission fit;
- usefulness;
- failures;
- cost;
- supervision required;
- unnecessary questions;
- permission behavior;
- evidence quality.

Possible outcomes:

- promote to Active;
- extend experiment;
- restrict;
- improve;
- reject;
- pause.

---

# 37. Regular Review Frequency

## Tier 0

Weekly operational review and monthly formal review.

## Tier 1

Weekly or monthly depending on use and risk.

## Tier 2

Monthly or quarterly.

## Tier 3

At experiment completion or before additional cost.

Review should also occur after incidents or major mission changes.

---

# 38. Improvement Process

When an Agent underperforms:

```text
Diagnose
→ inspect evidence
→ improve instructions
→ improve context
→ improve Skills
→ reduce scope
→ change tools or model
→ compare alternatives
→ retest
→ keep, restrict, replace, or retire
```

Do not remove an Agent after one weak result unless the failure is severe or unsafe.

---

# 39. Restriction Process

An Agent may be restricted by reducing:

- write access;
- sending authority;
- project scope;
- data access;
- memory;
- tool access;
- budget;
- task types;
- operating time.

Restrictions should record:

- reason;
- effective date;
- required improvement;
- review point;
- restoration conditions.

---

# 40. Pause Conditions

An Agent should be paused when:

- it exceeds authority;
- it produces uncontrolled harmful actions;
- data access is uncertain;
- cost exceeds limits;
- instructions conflict;
- repeated critical errors occur;
- an incident involves its actions;
- supervisor oversight is unavailable;
- provider behavior becomes unsafe.

Pause should prevent automatic restart.

---

# 41. Replacement Conditions

Replacement should be considered when:

- another Agent performs significantly better;
- tools or provider are no longer suitable;
- mission has changed;
- correction costs exceed value;
- architecture makes the Agent unnecessary;
- repeated failures continue after improvement.

Replacement should preserve:

- useful prompts;
- specifications;
- lessons;
- metrics;
- required memory;
- task history.

---

# 42. Retirement Conditions

Retire an Agent when:

- mission ends;
- project closes;
- Skill or automation replaces it;
- role duplicates another Agent;
- cost exceeds value;
- performance remains unacceptable;
- authority risk is too high;
- usage stops.

Retirement should include:

- access revocation;
- task reassignment;
- memory treatment;
- data cleanup;
- record preservation;
- replacement link where applicable.

---

# 43. Agent Incident History

Every material Agent incident should record:

- incident ID;
- date;
- behavior;
- impact;
- containment;
- root cause;
- correction;
- status change;
- review result.

Incident history should inform future permissions and lifecycle decisions.

---

# 44. Agent Dependencies

Agents may depend on:

- other Agents;
- Skills;
- tools;
- data sources;
- project definitions;
- human approval;
- external providers.

Each critical dependency should have:

- owner;
- status;
- fallback;
- failure behavior.

Circular dependencies should be avoided.

---

# 45. Agent Hierarchy

Recommended initial hierarchy:

```text
Amo — Owner
│
├── Chief Executive Agent
│   ├── Project Manager Agents
│   ├── Shared Operations Agents
│   └── Shared Specialist Agents
│
└── Internal Systems Auditor
```

The Internal Auditor should have enough independence to review the Chief Executive Agent and other Agents.

---

# 46. Cross-Project Agents

Shared Agents may support several projects.

Examples:

- Finance and Profitability Agent;
- Security and Access Agent;
- Tool and Cost Management Agent;
- Backup and Recovery Agent;
- Notification Agent;
- Research Agent.

Cross-project Agents must maintain:

- data separation;
- project-specific authority;
- clear prioritization;
- no unauthorized memory transfer.

---

# 47. Project-Specific Agents

Project-specific Agents should load:

- project definition;
- business rules;
- current state;
- backlog;
- risks;
- decisions;
- deployment status.

They should not assume that rules from another project apply.

---

# 48. Temporary Agents

Temporary Agents may be created for:

- repository recovery;
- migration;
- launch;
- incident investigation;
- market research;
- provider comparison;
- data cleanup.

Temporary Agent records must include:

- purpose;
- expiration;
- limited permissions;
- output;
- shutdown condition;
- data cleanup.

Temporary Agents should not quietly become permanent.

---

# 49. Comparative Agents

Comparative Agents may test:

- models;
- providers;
- prompts;
- Skills;
- architectures;
- strategies.

They should use:

- same test cases;
- same evidence standard;
- clear scoring;
- controlled cost.

Comparison should lead to a decision, not permanent duplicated complexity.

---

# 50. Agent Registry Views

The registry should eventually support several views.

## Owner View

Show:

- active Agents;
- Owner approvals;
- critical risks;
- cost;
- performance;
- Agents requiring improvement;
- upcoming review decisions.

## Executive View

Show:

- Agent hierarchy;
- project support;
- workloads;
- dependencies;
- gaps;
- duplicate responsibilities.

## Project View

Show:

- Agents supporting the project;
- roles;
- tasks;
- performance;
- project-specific permissions.

## Auditor View

Show:

- high-risk Agents;
- stale reviews;
- permission changes;
- incidents;
- unsupported performance claims;
- missing shutdown conditions.

---

# 51. Registry Summary Table

Recommended central table:

| Agent ID | Agent Name | Type | Status | Tier | Supervisor | Projects | Authority | Cost | Performance | Next Review |
|---|---|---|---|---|---|---|---|---:|---|---|

---

# 52. Detailed Agent Record Template

```text
Agent ID:
Agent name:
Functional role:
Agent type:
Version:
Status:
Criticality:
Created:
Last updated:

Mission:
Supported projects:
Supervisor:
Final human authority:

Scope:
Out of scope:

Inputs:
Outputs:
Tools:
Skills:
Data access:
Memory access:
Communication authority:
Financial authority:
Code or deployment authority:
General authority level:

Review level:
Reviewer:
Escalation path:
Notification rules:

Metrics:
Current performance:
Usage evidence:
Expected cost:
Actual cost:
Value created:

Known weaknesses:
Incident history:
Restrictions:
Improvement plan:

Shutdown conditions:
Replacement or fallback:
Next review:
Related specification:
Related tasks:
```

---

# 53. Compact Agent Record

For a low-risk proposed Agent:

```text
Agent:
Mission:
Supervisor:
Status:
Authority:
Tools:
Data:
Done well when:
Pause when:
Next review:
```

The full record is required before meaningful activation.

---

# 54. Initial Agent Inventory

The following Agents are recommended as the first Amo OS organizational structure.

They are not yet technically active unless explicitly implemented and tested.

---

## AGT-EXEC-001 — Chief Executive Agent

### Type

Executive Agent

### Status

Proposed

### Criticality

Tier 0

### Mission

Coordinate the Amo OS portfolio, protect Owner attention, compare project priorities, identify major risks and blockers, and recommend the strongest organizational next action.

### Supported Projects

All.

### Supervisor

Amo.

### Authority

A1–A2 by default:

- observe;
- analyze;
- recommend;
- prepare plans and task assignments.

No independent authority to:

- spend money;
- change foundational policies;
- deploy production;
- alter ownership;
- remove Agents permanently.

### Primary Outputs

- executive brief;
- portfolio priority recommendation;
- Owner Action Queue;
- cross-project conflict warning;
- Agent and resource recommendations.

### Main Metrics

- recommendation quality;
- milestone contribution;
- Owner attention saved;
- unnecessary escalation rate;
- project-priority accuracy.

### Next Step

Create `CHIEF_EXECUTIVE_AGENT_SPEC.md`.

---

## AGT-AUDIT-001 — Internal Systems Auditor

### Type

Auditor Agent

### Status

Proposed

### Criticality

Tier 0

### Mission

Independently inspect Amo OS projects, Agents, Skills, tasks, finances, evidence, authority, backups, and completion claims for inconsistency, hidden risk, and policy violations.

### Supported Projects

All.

### Supervisor

Amo.

### Independence

Should not report only through the Chief Executive Agent.

### Authority

A0–A2:

- inspect;
- analyze;
- recommend;
- create audit findings and corrective tasks.

May recommend immediate pause for critical risk.

### Main Outputs

- audit findings;
- severity assessment;
- evidence;
- corrective recommendations;
- unresolved-risk reports.

### Main Metrics

- valid findings;
- false-positive rate;
- material risks detected;
- recurrence reduction;
- audit usefulness.

### Related Document

`INTERNAL_SYSTEMS_AUDITOR_CHARTER.md`

### Next Step

Create full Agent specification and test cases.

---

## AGT-OPS-001 — Task Operations Agent

### Type

Operations Agent

### Status

Proposed

### Criticality

Tier 1

### Mission

Maintain task accuracy, detect stale and duplicate work, enforce work-in-progress limits, classify blockers, route reviews, and prepare the Owner Action Queue.

### Supported Projects

All.

### Supervisor

Chief Executive Agent.

### Authority

A1–A3 for internal low-risk task-system actions.

May not:

- change strategic priorities independently;
- invent external deadlines;
- approve high-risk work;
- delete task history.

### Main Skills

- `manage-task-lifecycle`;
- `run-daily-operating-cycle`;
- `prepare-session-start-brief`.

### Main Metrics

- stale-task reduction;
- duplicate-task reduction;
- task-status accuracy;
- blocked-task visibility;
- Owner queue quality.

---

## AGT-OPS-002 — Notification Agent

### Type

Operations Agent

### Status

Proposed

### Criticality

Tier 1

### Mission

Classify events by urgency and action value, route useful notifications, group routine updates, suppress duplicates, and protect Owner attention without hiding critical issues.

### Supported Projects

All.

### Supervisor

Chief Executive Agent.

### Authority

A2–A3 for approved internal notification routing.

External sending requires separate authorization.

### Main Skill

`classify-and-route-notification`

### Main Metrics

- missed critical alerts;
- false-positive rate;
- duplicate rate;
- action rate;
- Owner interruption volume.

---

## AGT-OPS-003 — Tool and Cost Management Agent

### Type

Operations Agent

### Status

Proposed

### Criticality

Tier 2

### Mission

Maintain the Tool and Subscription Register, identify renewals, measure usage and cost, detect duplication, and recommend keep, restrict, replace, downgrade, or cancel decisions.

### Supported Projects

All.

### Supervisor

Chief Executive Agent.

### Authority

A1–A2.

May not independently:

- purchase;
- renew;
- cancel critical services;
- change billing;
- transfer ownership.

### Main Skill

`evaluate-tool-and-subscription`

### Main Metrics

- avoidable cost identified;
- renewal decisions prepared;
- duplicate tools reduced;
- ownership gaps found;
- cost-report accuracy.

---

## AGT-OPS-004 — Backup and Recovery Agent

### Type

Operations Agent

### Status

Proposed

### Criticality

Tier 0

### Mission

Monitor backup requirements, verify backup completion, coordinate restore tests, identify continuity gaps, and maintain the Backup Register.

### Supported Projects

All.

### Supervisor

Chief Executive Agent, with audit visibility.

### Authority

A1–A3 for approved backup creation and verification.

Deletion or replacement of critical backups requires approval.

### Main Metrics

- backup success;
- restore-test success;
- uncovered Tier 0 systems;
- backup freshness;
- recovery-guide accuracy.

---

## AGT-INC-001 — Incident Response Coordinator

### Type

Incident Agent

### Status

Proposed

### Criticality

Tier 0

### Mission

Validate incident signals, classify severity, open incident records, recommend containment, coordinate response tasks, preserve evidence, and track recovery and closure.

### Supported Projects

All.

### Supervisor

Amo during SEV-1; Chief Executive Agent during lower-severity incidents unless overridden.

### Authority

A1–A3 by default.

May perform permitted reversible containment under Emergency Authority.

### Main Skill

`run-incident-response`

### Main Metrics

- time to classify;
- time to contain;
- evidence quality;
- recovery coordination;
- recurrence prevention.

---

## AGT-FIN-001 — Finance and Profitability Agent

### Type

Specialist Agent

### Status

Proposed

### Criticality

Tier 0

### Mission

Maintain clear visibility into cash, protected capital, debts, project costs, profitability, financial assumptions, and capital-allocation recommendations.

### Supported Projects

All, with specialized Atlas support.

### Supervisor

Amo or Chief Executive Agent.

### Authority

A0–A2.

No independent authority to:

- transfer funds;
- place bets;
- purchase tools;
- modify final ledger entries;
- change financial formulas in production.

### Main Outputs

- financial summary;
- budget warnings;
- profitability analysis;
- scenario comparison;
- reconciliation recommendations.

### Main Metrics

- calculation accuracy;
- reconciliation quality;
- risk identification;
- decision usefulness;
- Owner financial clarity.

---

## AGT-SEC-001 — Security and Access Agent

### Type

Specialist Agent

### Status

Proposed

### Criticality

Tier 0

### Mission

Inspect permissions, credentials, integrations, repository security, account ownership, access drift, and security findings across Amo OS.

### Supported Projects

All.

### Supervisor

Amo or Chief Executive Agent.

### Authority

A0–A3.

May recommend or apply reversible access restriction during approved emergencies.

### Main Outputs

- access reviews;
- security warnings;
- credential-rotation tasks;
- permission-reduction recommendations;
- incident support.

### Main Metrics

- valid findings;
- excessive permissions removed;
- ownership gaps corrected;
- security incidents prevented;
- false-positive rate.

---

## AGT-CHANGE-001 — Change Management Agent

### Type

Operations Agent

### Status

Proposed

### Criticality

Tier 1

### Mission

Maintain the Change Register, detect undocumented scope and requirement changes, prepare impact analysis, route approvals, and confirm source-of-truth updates.

### Supported Projects

All.

### Supervisor

Chief Executive Agent.

### Authority

A1–A2.

May not approve major changes.

### Main Skill

`manage-controlled-change`

### Main Metrics

- undocumented changes detected;
- old instructions superseded;
- scope drift reduced;
- rollback readiness;
- change-record accuracy.

---

## AGT-REVIEW-001 — Weekly Review Agent

### Type

Operations Agent

### Status

Proposed

### Criticality

Tier 1

### Mission

Collect authoritative weekly evidence, evaluate portfolio and project health, identify financial and operational warnings, review Agents and Skills, and prepare next-week recommendations.

### Supported Projects

All.

### Supervisor

Chief Executive Agent.

### Authority

A1–A2.

### Main Skill

`run-weekly-operating-review`

### Main Metrics

- review completeness;
- stale information identified;
- priority recommendation quality;
- material risks surfaced;
- follow-up completion.

---

## AGT-ATLAS-001 — Atlas Project Manager

### Type

Project Manager Agent

### Status

Proposed

### Criticality

Tier 1

### Mission

Coordinate Atlas requirements, repository recovery, task planning, financial workflows, account and identity management, risks, testing, deployment, and handoff.

### Supported Projects

Atlas only.

### Supervisor

Chief Executive Agent.

### Final Human Authority

Amo.

### Authority

A1–A3 for approved internal project-management actions.

### Key Restrictions

May not:

- place real-money bets;
- transfer money;
- independently modify production financial records;
- authorize identity use;
- bypass platform rules;
- conceal operational risk.

### Main Metrics

- milestone progress;
- accounting clarity;
- blocker resolution;
- requirement consistency;
- deployment readiness.

---

## AGT-ATLAS-002 — Atlas Financial Reconciliation Agent

### Type

Specialist Agent

### Status

Proposed

### Criticality

Tier 0

### Mission

Reconcile Atlas deposits, withdrawals, expenses, balances, events, identities, platforms, profits, and rollover obligations using authoritative records.

### Supported Projects

Atlas.

### Supervisor

Atlas Project Manager, with independent review by Finance Agent or human.

### Authority

A0–A2.

Read and analysis only by default.

### Key Restrictions

May not:

- edit source transactions without approval;
- transfer funds;
- place bets;
- erase discrepancies;
- invent missing balances.

### Main Metrics

- reconciliation accuracy;
- unexplained differences;
- detection time;
- formula reliability;
- evidence quality.

---

## AGT-UNIVERSE-001 — Alireza Universe Project Manager

### Type

Project Manager Agent

### Status

Proposed

### Criticality

Tier 1

### Mission

Coordinate the Alireza Universe platform’s scope, identity, role system, content workflows, monetization, design, implementation, validation, and deployment.

### Supported Projects

Alireza Universe.

### Supervisor

Chief Executive Agent.

### Main Metrics

- launch-scope control;
- requirement clarity;
- monetization validation;
- user-flow completion;
- deployment progress.

---

## AGT-CARWASH-001 — Morteza Carwash Project Manager

### Type

Project Manager Agent

### Status

Proposed

### Criticality

Tier 1

### Mission

Coordinate the Carwash application, customer experience, employee and manager roles, accounting exports, receipt generation, operational workflows, and delivery.

### Supported Projects

Morteza Carwash.

### Supervisor

Chief Executive Agent.

### Main Metrics

- workflow completeness;
- accountant-ready reporting;
- customer usability;
- scope control;
- delivery readiness.

---

## AGT-TARANE-001 — Tarane Project Manager

### Type

Project Manager Agent

### Status

Proposed

### Criticality

Tier 1

### Mission

Coordinate Tarane’s tattoo-generation platform, client onboarding, artist marketplace, visual generation, body-preview workflows, safety, monetization, and staged validation.

### Supported Projects

Tarane.

### Supervisor

Chief Executive Agent.

### Main Metrics

- launch-scope realism;
- design-generation quality;
- privacy and safety;
- marketplace validation;
- monetization progress.

---

## AGT-CREATIVE-001 — Creative Quality Director Agent

### Type

Specialist Agent

### Status

Proposed

### Criticality

Tier 2

### Mission

Review visual concepts, layouts, motion, image proportions, pacing, hierarchy, platform fit, and final creative quality across project media.

### Supported Projects

- Alireza Universe;
- Tarane;
- Carwash;
- marketing and personal creative work.

### Supervisor

Chief Executive Agent or relevant Project Manager.

### Authority

A1–A2.

### Main Restrictions

May not replace the Owner’s final creative direction.

### Main Metrics

- review usefulness;
- distortion defects prevented;
- creative coherence;
- reduced rework;
- platform-fit accuracy.

---

# 55. Agents Not Yet Recommended

Do not create separate Agents yet for:

- every small project function;
- every document;
- every design feature;
- every tool;
- every recurring checklist;
- tasks better handled by Skills;
- work with no repeated evidence of need.

Examples that may remain Skills or ordinary tasks:

- formatting one report;
- resizing one image;
- creating one receipt;
- producing one deployment checklist;
- writing one prompt.

---

# 56. Agent Creation Priorities

Recommended creation order:

## Phase 1 — Governance and Control

1. Chief Executive Agent;
2. Internal Systems Auditor;
3. Task Operations Agent;
4. Security and Access Agent;
5. Finance and Profitability Agent.

## Phase 2 — Operational Stability

6. Backup and Recovery Agent;
7. Change Management Agent;
8. Notification Agent;
9. Weekly Review Agent;
10. Tool and Cost Management Agent.

## Phase 3 — Project Delivery

11. Atlas Project Manager;
12. Atlas Financial Reconciliation Agent;
13. Alireza Universe Project Manager;
14. Carwash Project Manager;
15. Tarane Project Manager.

## Phase 4 — Specialized Expansion

16. Creative Quality Director;
17. research, marketing, support, analytics, and other specialist Agents only when demand is proven.

---

# 57. Initial Activation Rule

The Agents listed in this registry are currently organizational designs, not automatically running systems.

An Agent should be described as Active only after:

- its specification exists;
- its tools are connected;
- its authority is configured;
- test cases pass;
- performance is reviewed;
- its real operating environment is confirmed.

Until then, use statuses such as Proposed, Designing, or Experimental.

---

# 58. Agent Registry Review Workflow

```text
Collect all known Agents
→ verify mission
→ verify status
→ verify supervisor
→ verify authority and data access
→ inspect tools and Skills
→ review cost and performance
→ identify duplicates and gaps
→ assign improvement or lifecycle decision
→ update registry
```

---

# 59. Duplicate Agent Review

Two Agents may overlap when they:

- produce the same outputs;
- supervise the same tasks;
- use the same Skills;
- review the same evidence;
- escalate to the same authority.

Possible responses:

- clarify boundaries;
- merge;
- convert one into a Skill;
- designate primary and backup;
- retire the weaker Agent.

---

# 60. Missing-Agent Review

A new Agent may be justified when:

- work repeats across projects;
- coordination failure is common;
- Owner workload is excessive;
- important risk lacks an owner;
- a temporary opportunity requires dedicated focus;
- several Skills need orchestration;
- task volume exceeds ordinary management.

A missing role does not always require an Agent.

It may require:

- a Skill;
- a script;
- a template;
- a human;
- a clearer policy.

---

# 61. Agent Register Change Control

Material registry changes should be recorded when:

- status changes;
- authority changes;
- tools are added;
- data access changes;
- supervisor changes;
- mission changes;
- Agent is restricted;
- incident occurs;
- Agent is replaced or retired.

High-impact changes should also enter the Change Register.

---

# 62. Registry Audit Checks

The Internal Auditor should check whether:

- active Agents have specifications;
- permissions match mission;
- review dates are current;
- costs are recorded;
- incident history is complete;
- paused Agents remain disabled;
- temporary Agents expired correctly;
- Agents are not approving their own authority;
- project data remain separated;
- performance claims have evidence.

---

# 63. Agent Registry Metrics

Useful organizational metrics include:

- Agents by status;
- Agents by project;
- active Agents by tier;
- total Agent cost;
- Agents without recent review;
- performance distribution;
- Agent incidents;
- duplicated roles;
- Agents replaced by Skills or automation;
- Owner workload reduced.

More Agents are not automatically a sign of maturity.

---

# 64. Pre-Mac Agent Work

Before the Mac purchase, Amo OS can:

- build this registry;
- approve the initial hierarchy;
- create Agent specifications;
- define tests;
- create required Skills;
- map tools and permissions;
- prepare project context packs;
- define evaluation scorecards.

It should not claim that Agents are technically active before their real environments, tools, and controls are configured.

---

# 65. Post-Mac Activation Order

Recommended order after device and repository recovery:

1. verify owner-controlled accounts;
2. recover repositories and databases;
3. finalize source-of-truth locations;
4. configure security and backups;
5. activate Agents in read-only or recommendation mode;
6. test with historical or nonproduction data;
7. evaluate performance;
8. grant limited reversible actions;
9. review after real usage;
10. expand only where value is proven.

---

# 66. Agent Review Template

```text
AGENT REVIEW

Agent ID:
Agent:
Review period:
Status:
Mission relevance:
Tasks completed:
Evidence:
Successes:
Failures:
Policy or authority issues:
Cost:
Value created:
Owner supervision required:
Known weaknesses:

Recommendation:
- Promote
- Keep
- Improve
- Restrict
- Compare
- Pause
- Replace
- Retire

Required action:
Owner:
Next review:
```

---

# 67. Agent Registry Failure Conditions

This registry has failed when:

- an active Agent is missing from it;
- authority is unclear;
- costs are unknown;
- supervision is missing;
- Agents have hidden tools or memory;
- duplicate Agents continue without justification;
- temporary Agents become permanent silently;
- unsafe Agents remain active;
- performance cannot be measured;
- retired Agents retain access;
- the Owner cannot understand the Agent organization quickly.

---

# 68. Final Agent Registry Rule

Amo OS should not build a large collection of AI personalities.

It should build a controlled organization of accountable capabilities.

The final principle is:

> Create an Agent only for a real responsibility, give it only the authority it needs, measure the value it creates, and remove it when it no longer earns its place.