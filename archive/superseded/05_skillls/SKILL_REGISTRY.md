# AMO OS — SKILL REGISTRY

Version: 0.1  
Owner: Amo  
Authority: Central Skill Governance Register  
Primary Language: English  
Status: Active Draft  
Last Updated: 2026-08-04

## 1. Purpose

This registry records every proposed, experimental, active, deprecated, replaced, retired, or rejected Skill used within Amo OS.

It exists to answer:

- Which Skills exist?
- What repeated procedure does each Skill perform?
- When should it trigger?
- Which Agents or people may use it?
- What tools and data does it require?
- What output should it produce?
- How is success verified?
- Which version is current?
- What failures have occurred?
- Should it be improved, replaced, merged, or retired?

The purpose is to prevent:

- repeated reinvention;
- inconsistent execution;
- outdated procedures;
- duplicate Skills;
- undocumented tool use;
- hidden dependencies;
- Agents following different methods for the same task;
- failed procedures remaining active without review.

---

# 2. Core Skill Principle

A Skill should convert a repeated task into a reliable, testable, reusable procedure.

A Skill is not valuable merely because it contains detailed instructions.

It must:

- trigger at the correct time;
- receive the right inputs;
- perform the correct sequence;
- respect authority and data limits;
- produce a predictable output;
- pass validation;
- improve through versioning.

The final rule is:

> Every repeated procedure should become easier, safer, more consistent, and more measurable each time it is used.

---

# 3. Relationship to Other Documents

This registry operates under:

- `SKILL_CREATION_STANDARD.md`;
- `AGENT_REGISTRY.md`;
- `ROLE_CATALOG.md`;
- `APPROVAL_MATRIX.md`;
- `DATA_AUTHORITY_POLICY.md`;
- `MEMORY_CLASSIFICATION.md`;
- `TASK_MANAGEMENT_POLICY.md`;
- `CHANGE_MANAGEMENT_POLICY.md`;
- `DEFINITION_OF_DONE.md`;
- `SOURCE_OF_TRUTH_POLICY.md`;
- `TOOL_AND_SUBSCRIPTION_REGISTER.md`.

A Skill may support an Agent, human, task, automation, or project.

A Skill does not independently receive organizational authority.

---

# 4. Definition of a Skill

A Skill is a reusable operating procedure that:

- has a clear trigger;
- solves a recurring problem;
- follows a defined sequence;
- uses approved tools and inputs;
- produces a known type of output;
- includes validation;
- can be versioned and improved.

Examples:

- prepare a session-start brief;
- audit a financial formula;
- verify a backup;
- prepare a Codex task;
- review a mobile interface;
- classify and route a notification.

A Skill is not:

- a full organizational role;
- an entire project;
- a vague prompt;
- a one-time task;
- a simple static fact;
- an unlimited Agent mission.

---

# 5. Skill Lifecycle Statuses

Every Skill should use one current status.

## Proposed

A recurring need has been identified.

## Designing

The trigger, process, inputs, outputs, and validation are being defined.

## Ready for Testing

The Skill is complete enough for controlled evaluation.

## Experimental

The Skill is being tested on limited real or simulated work.

## Active

The Skill has passed evaluation and is approved for normal use.

## Restricted

The Skill may be used only in specific projects, environments, or conditions.

## Improvement Required

The Skill remains useful but has known problems requiring correction.

## Deprecated

Still supported temporarily, but should not be used for new work.

## Replace Soon

A replacement Skill is being prepared.

## Retired

No longer approved for use.

## Rejected

The Skill proposal was reviewed and not approved.

## Incident Hold

Temporarily disabled because of a related incident or unsafe result.

---

# 6. Skill Criticality

## Tier 0 — Governance or Safety Critical

Failure may affect:

- finance;
- security;
- privacy;
- production;
- emergency response;
- organizational authority.

Examples:

- incident response;
- financial reconciliation;
- backup verification;
- access review.

## Tier 1 — Delivery Critical

Failure may materially delay or damage an active project.

Examples:

- repository audit;
- deployment verification;
- project handoff;
- requirement consolidation.

## Tier 2 — Operationally Important

Provides recurring value but can be replaced temporarily through manual work.

## Tier 3 — Optional or Experimental

Supports creative, exploratory, or low-risk work.

---

# 7. Skill Types

## Governance Skill

Applies policies, approvals, reviews, or authority checks.

## Operational Skill

Runs a recurring organizational workflow.

## Project Management Skill

Supports planning, task management, handoff, or review.

## Technical Skill

Supports code, repository, database, deployment, testing, or infrastructure work.

## Financial Skill

Supports budgets, reconciliation, formulas, reporting, or profitability.

## Security Skill

Supports permissions, credentials, incidents, or risk analysis.

## Research Skill

Collects, compares, verifies, and synthesizes information.

## Design Skill

Supports interface, media, layout, creative, accessibility, or visual review.

## Communication Skill

Creates, reviews, routes, or sends approved messages.

## Data Skill

Supports validation, cleaning, migration, modeling, or reporting.

## Recovery Skill

Supports backup, restoration, continuity, or handoff.

---

# 8. Skill IDs

Every Skill should have a unique ID.

Recommended format:

```text
SKL-<DOMAIN>-<NUMBER>
```

Examples:

```text
SKL-OPS-001
SKL-FIN-003
SKL-SEC-002
SKL-DEV-004
SKL-DESIGN-006
```

IDs should not be reused after retirement or rejection.

---

# 9. Skill Naming Standard

Skill names should be:

- action-oriented;
- specific;
- understandable;
- easy to search;
- consistent with their function.

Preferred naming style:

```text
verb-object
```

Examples:

- `prepare-session-start-brief`;
- `manage-task-lifecycle`;
- `audit-financial-logic`;
- `verify-backup-package`;
- `review-mobile-and-desktop-ux`;
- `prepare-project-handoff`.

Avoid vague names such as:

- `helper`;
- `advanced-process`;
- `final-check`;
- `magic-review`;
- `general-skill`.

---

# 10. Mandatory Registry Fields

Every significant Skill record should include:

## Skill ID

Unique identifier.

## Skill Name

Functional reusable name.

## Skill Type

Governance, technical, design, and so on.

## Status

Current lifecycle state.

## Criticality

Tier 0–3.

## Purpose

What recurring problem the Skill solves.

## Trigger

When it should run.

## Non-Trigger

When it should not run.

## Users

Which Agents, roles, humans, or workflows may invoke it.

## Supported Projects

Projects or organizational areas where it applies.

## Inputs

Information, files, records, or decisions required.

## Procedure

The ordered steps the Skill performs.

## Outputs

Expected result or artifact.

## Validation

How success is checked.

## Tools

Approved tools required or optionally used.

## Data Access

Data classifications and source boundaries.

## Approval Requirements

What requires human or higher authority.

## Failure Behavior

What happens if the Skill cannot complete safely.

## Version

Current approved version.

## Maintainer

Person, Agent, or role responsible for updates.

## Review Date

Next evaluation point.

---

# 11. Optional Registry Fields

A Skill record may also include:

- creation date;
- last updated date;
- model or environment compatibility;
- estimated cost;
- estimated time saved;
- average execution time;
- success rate;
- review failure rate;
- known limitations;
- examples;
- test cases;
- related policies;
- related Agents;
- related tools;
- replacement Skill;
- incident history;
- usage count;
- deprecation deadline.

---

# 12. Purpose Standard

A Skill purpose should state:

- the repeated problem;
- the desired result;
- the organizational value.

Weak:

> Help with backups.

Strong:

> Verify that a backup contains all required source files, opens successfully, can be restored, and has been entered into the Backup Register.

---

# 13. Trigger Standard

A trigger should describe the exact condition for use.

Examples:

- when a serious work session begins;
- when a task reaches Review Ready;
- before a production deployment;
- when a new paid tool is proposed;
- when a financial formula changes;
- when a project is handed to a new owner;
- when a critical backup is created.

A Skill should not depend only on someone remembering it exists.

---

# 14. Non-Trigger Standard

Every important Skill should state when not to use it.

Examples:

- do not run a full incident process for a minor cosmetic bug;
- do not perform a production deployment review for a local prototype;
- do not run a market-research Skill when the user only wants internal drafting;
- do not use financial reconciliation against unverified source data.

Non-triggers reduce overuse and unnecessary complexity.

---

# 15. Users and Invokers

A Skill may be used by:

- Owner;
- Chief Executive Agent;
- Project Manager;
- specialist Agent;
- Codex;
- team member;
- approved automation;
- another Skill.

The user of a Skill remains responsible for operating within assigned authority.

A Skill does not grant new authority merely because it includes an action.

---

# 16. Skill Inputs

Inputs should be explicit.

Possible inputs:

- project definition;
- task record;
- repository;
- change request;
- financial ledger;
- incident signal;
- user message;
- design source;
- backup archive;
- tool proposal;
- current-state record.

Inputs should define:

- source;
- required format;
- freshness;
- minimum completeness;
- data classification.

---

# 17. Missing Input Behavior

When inputs are incomplete, the Skill should determine whether it can:

- continue safely with a stated assumption;
- produce a partial result;
- request only material missing information;
- reduce scope;
- stop and escalate.

It should not invent critical:

- balances;
- permissions;
- identities;
- customer facts;
- test results;
- deployment state.

---

# 18. Procedure Standard

A Skill procedure should:

- use ordered steps;
- begin with source and authority checks;
- minimize unnecessary actions;
- define decision points;
- identify escalation;
- preserve evidence;
- end with validation and source updates.

A Skill should be detailed enough to execute consistently but not filled with irrelevant explanation.

---

# 19. Output Standard

Outputs should specify:

- format;
- required sections;
- evidence;
- confidence;
- limitations;
- next action;
- approval status;
- source-of-truth destination.

Examples:

- task record;
- audit report;
- approval brief;
- deployment report;
- reviewed export;
- notification;
- backup-verification record.

---

# 20. Validation Standard

Every Skill must define how to determine whether it worked.

Validation may include:

- checklist;
- automated test;
- reviewer approval;
- reconciliation;
- file-opening test;
- source comparison;
- role test;
- restore test;
- user-flow test;
- completion criteria.

A Skill without validation is only an instruction set.

---

# 21. Failure Behavior

Failure behavior should state:

- when to stop;
- what partial work to preserve;
- what evidence to record;
- whom to notify;
- whether rollback is required;
- whether retry is allowed;
- whether the related task becomes Blocked;
- whether an incident should be opened.

Skills must fail visibly.

---

# 22. Tool Access

Every Skill should list the tools it may use.

For each tool, identify:

- required or optional;
- permission needed;
- data sent;
- cost exposure;
- fallback;
- failure behavior.

A Skill should not use a newly available tool automatically without compatibility and authority review.

---

# 23. Data Access

A Skill should define:

- data source;
- classification;
- read or write authority;
- project boundaries;
- retention;
- export rules.

Example:

```text
Atlas financial reconciliation:
Confidential data.
Read-only by default.
No external export.
Corrections require approval.
```

---

# 24. Memory Behavior

A Skill should state whether it may:

- use organizational memory;
- use project memory;
- use only current session data;
- create a proposed memory update;
- write to a source of truth.

Skills should not silently promote temporary or unverified information into permanent memory.

---

# 25. Approval Requirements

A Skill should identify steps requiring approval.

Examples:

- sending an external message;
- changing production;
- modifying financial records;
- deleting data;
- purchasing a tool;
- expanding permissions;
- closing an incident;
- changing foundational policy.

The Skill may prepare these actions without executing them.

---

# 26. Skill Versions

Use semantic versioning where practical:

```text
Major.Minor.Patch
```

Example:

```text
1.0.0
```

## Major

Breaking change to trigger, procedure, output, authority, or compatibility.

## Minor

New compatible capability or meaningful improvement.

## Patch

Correction or clarification without changing expected behavior materially.

---

# 27. Version Records

Each Skill version should record:

- version number;
- date;
- author or maintainer;
- reason;
- changes;
- compatibility;
- migration notes;
- test status.

Agents should use approved versions rather than arbitrary copied prompts.

---

# 28. Breaking Changes

A breaking change may affect:

- input format;
- output format;
- trigger;
- tool;
- permissions;
- validation;
- dependent Agent behavior.

Breaking changes require:

- impact review;
- major version update;
- dependent Agent notification;
- retesting;
- old-version deprecation plan.

---

# 29. Skill Dependencies

A Skill may depend on:

- another Skill;
- tool;
- template;
- policy;
- data source;
- human approval;
- Agent.

Each dependency should record:

- minimum version;
- fallback;
- failure behavior.

Avoid deep Skill chains that become difficult to inspect.

---

# 30. Skill Composition

Skills may be combined into larger workflows.

Example:

```text
prepare-session-start-brief
→ manage-task-lifecycle
→ run-daily-operating-cycle
→ prepare-session-end-summary
```

A composed workflow should still define:

- responsibility;
- order;
- failure behavior;
- shared evidence;
- final completion condition.

---

# 31. Skill Testing

Skill tests should cover:

- normal case;
- missing input;
- stale input;
- conflicting source;
- unauthorized request;
- tool failure;
- ambiguous trigger;
- incomplete output;
- high-risk condition;
- cancellation or rollback.

High-criticality Skills require stronger tests.

---

# 32. Experimental Period

A new Skill should normally begin as Experimental.

The experiment should define:

- test cases;
- users;
- projects;
- usage limit;
- success criteria;
- failure criteria;
- review date.

Experimental Skills should not silently become standard.

---

# 33. Promotion to Active

A Skill may become Active when:

- trigger is reliable;
- procedure produces consistent results;
- validation passes;
- users understand the output;
- authority boundaries work;
- cost is acceptable;
- known failures are controlled;
- documentation is complete.

---

# 34. Skill Metrics

Possible metrics include:

- usage count;
- success rate;
- validation pass rate;
- review failure rate;
- time saved;
- cost per use;
- rework reduction;
- Agent adoption;
- Owner corrections required;
- false-trigger rate;
- completion time;
- incident count.

Metrics should fit the Skill’s purpose.

---

# 35. Performance Ratings

## Excellent

Reliable, efficient, low correction, strong value.

## Good

Useful and consistent with ordinary review.

## Acceptable

Provides value but has known improvement needs.

## Underperforming

Frequent errors, rework, or trigger problems.

## Unsafe

Creates unacceptable authority, data, financial, or production risk.

## Insufficient Evidence

Not enough real usage to evaluate.

---

# 36. Skill Improvement Process

When a Skill underperforms:

```text
Inspect failures
→ verify trigger
→ inspect inputs
→ improve procedure
→ improve examples
→ change tool or fallback
→ strengthen validation
→ reduce scope
→ retest
→ activate, restrict, replace, or retire
```

The procedure itself should be corrected rather than repeatedly fixing outputs manually.

---

# 37. Restriction

A Skill may be restricted by:

- project;
- Agent;
- data class;
- tool;
- environment;
- action type;
- execution mode.

Example:

> Deployment Skill may run only against staging until production validation is approved.

Restrictions should include restoration conditions.

---

# 38. Deprecation

A Skill should be deprecated when:

- a better replacement exists;
- its tool is being retired;
- its process conflicts with current policy;
- its outputs are outdated;
- its maintenance cost is high.

Deprecated Skills should not be used for new work unless a documented exception exists.

---

# 39. Retirement

Retire a Skill when:

- no active workflow uses it;
- another Skill fully replaces it;
- the underlying project ends;
- risk exceeds value;
- its tool or format is obsolete.

Retirement should include:

- dependent Agent review;
- task-template updates;
- reference cleanup;
- version preservation;
- replacement link.

---

# 40. Duplicate Skill Review

Skills may overlap when they:

- have the same trigger;
- produce the same output;
- use the same procedure;
- serve the same users.

Possible decisions:

- merge;
- clarify boundaries;
- create one general Skill with project adapters;
- retain one as a specialist variant;
- retire the weaker Skill.

---

# 41. General Versus Project-Specific Skills

## Shared Skill

Used across several projects.

Example:

- `prepare-project-handoff`.

## Project Adapter

Applies a shared procedure to a project’s special rules.

Example:

- `audit-financial-logic` with an Atlas-specific rules file.

## Project-Specific Skill

Used only where the workflow is unique.

Example:

- `calculate-atlas-arbitrage-allocation`.

Prefer shared Skills where the core procedure is genuinely the same.

Do not force unrelated workflows into one overly general Skill.

---

# 42. Human-Readable Documentation

Every active Skill should include:

- purpose;
- trigger;
- inputs;
- steps;
- outputs;
- validation;
- limitations;
- examples.

A person should be able to understand what the Skill does without inspecting hidden implementation details.

---

# 43. Machine-Usable Definition

Where the platform allows it, Skills should also define:

- structured inputs;
- tool calls;
- conditions;
- output schema;
- error states;
- version;
- dependency references.

Human documentation and machine behavior should remain aligned.

---

# 44. Skill Ownership

Every Skill should have one primary maintainer.

The maintainer is responsible for:

- review;
- versioning;
- tests;
- compatibility;
- known issues;
- dependent Agent communication;
- retirement decisions.

Shared ownership should not hide responsibility.

---

# 45. Skill Review Frequency

## Tier 0

Review after material use, incidents, or major system change; formal monthly review where active.

## Tier 1

Monthly or after major project phases.

## Tier 2

Quarterly or when performance declines.

## Tier 3

At experiment completion or before further investment.

---

# 46. Skill Incident History

Material Skill failures should record:

- date;
- Skill version;
- user or Agent;
- input;
- failure;
- impact;
- containment;
- correction;
- retest result;
- related incident.

Recurring failures should trigger improvement or retirement.

---

# 47. Registry Summary Table

Recommended central table:

| Skill ID | Skill Name | Type | Status | Tier | Version | Maintainer | Users | Projects | Success Rate | Next Review |
|---|---|---|---|---|---|---|---|---|---:|---|

---

# 48. Detailed Skill Record Template

```text
Skill ID:
Skill name:
Skill type:
Status:
Criticality:
Version:
Created:
Last updated:

Purpose:
Trigger:
Non-trigger:
Users:
Supported projects:
Maintainer:

Inputs:
Input freshness:
Procedure:
Outputs:
Validation:
Failure behavior:

Tools:
Data access:
Memory behavior:
Approval requirements:
Dependencies:
Compatibility:

Test cases:
Current performance:
Usage count:
Success rate:
Known limitations:
Incident history:
Improvement plan:

Replacement:
Deprecation date:
Next review:
Related policies:
Related Agents:
```

---

# 49. Compact Skill Record

For a low-risk proposed Skill:

```text
Skill:
Purpose:
Trigger:
Users:
Inputs:
Steps:
Output:
Done when:
Maintainer:
Status:
Next review:
```

The full record is required before high-impact use.

---

# 50. Initial Skill Inventory

The following Skills are already identified from the current Amo OS documents.

They are not technically active until their actual definitions, tests, and environments exist.

---

## SKL-OPS-001 — prepare-session-start-brief

### Type

Operational Skill

### Status

Proposed

### Criticality

Tier 1

### Purpose

Prepare a concise, evidence-supported session briefing identifying critical alerts, Owner decisions, blockers, priority project, next action, defer list, objective, and completion condition.

### Trigger

At the beginning of a serious work session or when the Owner asks what should happen next.

### Users

- Chief Executive Agent;
- Task Operations Agent;
- Amo.

### Inputs

- current state;
- active projects;
- decisions;
- risks;
- tasks;
- relevant project status.

### Output

Quick, Full, or Emergency Session Start Brief.

### Validation

The Owner should know:

- what matters;
- what to do;
- what success looks like.

### Related Document

`SESSION_START_PROTOCOL.md`

---

## SKL-OPS-002 — run-daily-operating-cycle

### Type

Operational Skill

### Status

Proposed

### Criticality

Tier 1

### Purpose

Convert an approved session objective into assigned tasks, execution, evidence, review, source updates, and a clear next action.

### Trigger

After a session objective is selected.

### Users

- Task Operations Agent;
- Project Managers;
- Chief Executive Agent.

### Output

Controlled daily execution cycle and operating summary.

### Related Document

`DAILY_OPERATING_PROTOCOL.md`

---

## SKL-OPS-003 — manage-task-lifecycle

### Type

Project Management Skill

### Status

Proposed

### Criticality

Tier 1

### Purpose

Create, classify, prioritize, assign, track, review, complete, defer, cancel, and archive tasks consistently.

### Trigger

When meaningful work enters the organization or a tracked task changes status.

### Users

- Task Operations Agent;
- Project Managers;
- authorized humans.

### Output

Valid task record with accurate lifecycle state.

### Related Document

`TASK_MANAGEMENT_POLICY.md`

---

## SKL-OPS-004 — run-weekly-operating-review

### Type

Governance and Operational Skill

### Status

Proposed

### Criticality

Tier 1

### Purpose

Review portfolio health, finances, projects, tasks, risks, Agents, Skills, backups, monetization, and next-week priorities.

### Trigger

At the weekly review point or after major operational change.

### Users

- Weekly Review Agent;
- Chief Executive Agent;
- Internal Auditor;
- Amo.

### Output

Weekly Review Record.

### Related Document

`WEEKLY_REVIEW_PROTOCOL.md`

---

## SKL-OPS-005 — classify-and-route-notification

### Type

Communication and Operational Skill

### Status

Proposed

### Criticality

Tier 1

### Purpose

Determine notification level, recipient, channel, grouping, escalation, and closure based on impact and required action.

### Trigger

When an operational event may require notification.

### Users

- Notification Agent;
- incident workflows;
- monitoring systems.

### Output

N0–N4 notification decision and routed message or silent record.

### Related Document

`NOTIFICATION_POLICY.md`

---

## SKL-CHANGE-001 — manage-controlled-change

### Type

Governance Skill

### Status

Proposed

### Criticality

Tier 1

### Purpose

Classify a proposed change, locate current authority, analyze impact, route approval, create implementation tasks, verify testing, and update sources of truth.

### Trigger

When an approved requirement, workflow, system, permission, budget, or policy may change.

### Users

- Change Management Agent;
- Project Managers;
- Chief Executive Agent.

### Output

Change request, decision, implementation controls, and completion record.

### Related Document

`CHANGE_MANAGEMENT_POLICY.md`

---

## SKL-INC-001 — run-incident-response

### Type

Incident and Governance Skill

### Status

Proposed

### Criticality

Tier 0

### Purpose

Validate incident signals, classify severity, coordinate containment, preserve evidence, support investigation, recovery, monitoring, and closure.

### Trigger

When an incident signal reaches formal incident criteria.

### Users

- Incident Response Coordinator;
- Security Agent;
- Finance Agent;
- Project Managers;
- Amo.

### Output

Incident record, response actions, recovery status, and post-incident review.

### Related Document

`INCIDENT_RESPONSE_PLAN.md`

---

## SKL-TOOLS-001 — evaluate-tool-and-subscription

### Type

Operational and Financial Skill

### Status

Proposed

### Criticality

Tier 2

### Purpose

Evaluate a tool’s purpose, cost, usage, data access, alternatives, lock-in, and keep-or-cancel decision.

### Trigger

When a new tool is proposed, a renewal approaches, or value becomes unclear.

### Users

- Tool and Cost Management Agent;
- Project Managers;
- Finance Agent.

### Output

Tool Review and register update.

### Related Document

`TOOL_AND_SUBSCRIPTION_REGISTER.md`

---

## SKL-PROJ-001 — consolidate-project-requirements

### Type

Project Management Skill

### Status

Proposed

### Criticality

Tier 1

### Purpose

Collect requirements from conversations, prompts, files, and decisions, resolve conflicts, and produce one current project specification.

### Trigger

Before major implementation, recovery, redesign, or project handoff.

### Users

- Project Managers;
- Chief Executive Agent;
- Codex task preparation workflow.

### Output

Approved consolidated project definition and list of superseded sources.

### Main Value

Prevents requirement drift and repeated explanation.

---

## SKL-DEV-001 — prepare-codex-task

### Type

Technical and Project Management Skill

### Status

Proposed

### Criticality

Tier 1

### Purpose

Prepare a complete Codex task with repository context, objective, constraints, files, tests, evidence, approval boundaries, and Definition of Done.

### Trigger

Before assigning substantial repository work to Codex.

### Users

- Project Managers;
- technical Agents;
- Amo.

### Output

Structured Codex task package.

---

## SKL-DEV-002 — audit-repository-readiness

### Type

Technical Skill

### Status

Proposed

### Criticality

Tier 1

### Purpose

Inspect repository ownership, structure, branches, dependencies, secrets, setup, tests, documentation, deployment, and continuity readiness.

### Trigger

After repository recovery or before major implementation and deployment.

### Users

- Codex;
- technical Agents;
- Security Agent;
- Project Managers.

### Output

Repository Readiness Audit.

---

## SKL-QA-001 — verify-end-to-end-user-flow

### Type

Quality Assurance Skill

### Status

Proposed

### Criticality

Tier 1

### Purpose

Verify a complete user journey from entry and permission through data processing, storage, result, error handling, and confirmation.

### Trigger

When a feature claims functional completion.

### Users

- Project Managers;
- Codex;
- QA or review Agent.

### Output

User-flow test report with pass, fail, and evidence.

---

## SKL-FIN-001 — audit-financial-logic

### Type

Financial Skill

### Status

Proposed

### Criticality

Tier 0

### Purpose

Review formulas, assumptions, rounding, edge cases, sample calculations, historical effects, and reconciliation requirements.

### Trigger

Before approving or changing logic with real-money impact.

### Users

- Finance and Profitability Agent;
- Atlas Financial Reconciliation Agent;
- human reviewer.

### Output

Financial Logic Audit.

---

## SKL-FIN-002 — create-accountant-ready-export

### Type

Financial and Data Skill

### Status

Proposed

### Criticality

Tier 1

### Purpose

Transform operational records into a structured, understandable, reconciled, print-friendly financial export.

### Trigger

When financial or operational data must be delivered to an accountant, owner, or manager.

### Users

- Finance Agent;
- Carwash Project Manager;
- Atlas Project Manager.

### Output

Accountant-ready spreadsheet or report with totals, categories, warnings, and generation metadata.

---

## SKL-DESIGN-001 — review-video-creative-structure

### Type

Design Skill

### Status

Proposed

### Criticality

Tier 2

### Purpose

Review a video’s concept, opening, layout, rhythm, pacing, climax, ending, music relationship, and intended emotional effect.

### Trigger

Before final creative approval or after dissatisfaction with an edit.

### Users

- Creative Quality Director;
- media editor;
- relevant Project Manager.

### Output

Creative review and prioritized corrections.

---

## SKL-DESIGN-002 — verify-image-aspect-ratio

### Type

Design and Quality Skill

### Status

Proposed

### Criticality

Tier 2

### Purpose

Detect and prevent stretching, distortion, incorrect cropping, and poor framing across media outputs.

### Trigger

When images are placed into video, social, profile, or responsive layouts.

### Users

- Creative Quality Director;
- design Agents;
- media workflows.

### Output

Aspect-ratio and framing validation.

---

## SKL-DESIGN-003 — review-mobile-and-desktop-ux

### Type

Design and Quality Skill

### Status

Proposed

### Criticality

Tier 1

### Purpose

Review layouts, navigation, touch targets, tables, forms, modals, responsiveness, accessibility, and performance across screen sizes.

### Trigger

Before a feature or project passes design completion.

### Users

- Creative Quality Director;
- Project Managers;
- Codex;
- QA workflow.

### Output

Responsive UX Review.

---

## SKL-RECOVERY-001 — prepare-project-handoff

### Type

Recovery and Project Management Skill

### Status

Proposed

### Criticality

Tier 1

### Purpose

Package project state, repositories, databases, documentation, decisions, tasks, credentials references, known problems, and next actions for a new owner or device.

### Trigger

Before transfer, contractor exit, device migration, or project pause.

### Users

- Project Managers;
- Backup and Recovery Agent;
- Amo.

### Output

Project Handoff Package.

---

## SKL-RECOVERY-002 — verify-backup-package

### Type

Recovery Skill

### Status

Proposed

### Criticality

Tier 0

### Purpose

Verify backup completeness, readability, integrity, restoration capability, registration, and owner access.

### Trigger

After creation of a critical backup or during recovery review.

### Users

- Backup and Recovery Agent;
- Internal Auditor;
- technical operator.

### Output

Backup Verification Record.

---

## SKL-QA-002 — verify-definition-of-done

### Type

Governance and Quality Skill

### Status

Proposed

### Criticality

Tier 1

### Purpose

Compare actual work against approved scope, evidence, testing, documentation, deployment, recovery, and handoff criteria.

### Trigger

When a task, milestone, feature, or project claims completion.

### Users

- Project Managers;
- Internal Auditor;
- review Agents;
- Amo.

### Output

Completion Report with pass, warnings, or changes required.

---

## SKL-MON-001 — create-monetization-plan

### Type

Business and Financial Skill

### Status

Proposed

### Criticality

Tier 2

### Purpose

Define target customer, offer, pricing hypothesis, acquisition route, cost structure, validation test, and first revenue milestone.

### Trigger

Before a commercial project receives major expansion investment.

### Users

- Chief Executive Agent;
- Project Managers;
- Finance Agent.

### Output

Monetization Plan and validation tasks.

---

## SKL-DOC-001 — prepare-beginner-guide

### Type

Documentation Skill

### Status

Proposed

### Criticality

Tier 1

### Purpose

Create simple setup, operation, error, safety, recovery, and continuation instructions for a nontechnical owner.

### Trigger

Before project delivery, handoff, or major pause.

### Users

- Project Managers;
- Codex;
- documentation workflow.

### Output

`START_HERE_SIMPLE_GUIDE.md` or equivalent.

---

## SKL-DOC-002 — promote-chat-decisions-to-source-of-truth

### Type

Governance and Documentation Skill

### Status

Proposed

### Criticality

Tier 1

### Purpose

Extract approved decisions and requirements from conversation, resolve conflicts, and update the authoritative project or organizational files.

### Trigger

After a meaningful decision, requirement change, or completed document-building session.

### Users

- Change Management Agent;
- Project Managers;
- Chief Executive Agent;
- Amo.

### Output

Updated source-of-truth files and superseded-reference record.

---

# 51. Project-Specific Skill Candidates

These should be designed only after project definitions and repositories are audited.

## Atlas

Possible Skills:

- `calculate-two-way-arbitrage`;
- `calculate-three-way-arbitrage`;
- `calculate-bonus-rollover`;
- `check-minimum-return-threshold`;
- `allocate-capital-across-accounts`;
- `detect-missing-bet-leg`;
- `reconcile-identity-platform-ledger`;
- `prepare-atlas-cycle-report`.

## Alireza Universe

Possible Skills:

- `define-role-based-content-access`;
- `prepare-personal-page-configuration`;
- `validate-creator-monetization-flow`;
- `review-intelligent-profile-experience`.

## Morteza Carwash

Possible Skills:

- `prepare-customer-receipt`;
- `prepare-carwash-accounting-export`;
- `validate-carwash-role-workflow`;
- `reconcile-service-payment-records`.

## Tarane

Possible Skills:

- `conduct-tattoo-design-interview`;
- `assess-tattoo-photo-quality`;
- `prepare-tattoo-generation-brief`;
- `review-tattoo-aging-risk`;
- `prepare-body-placement-preview`;
- `classify-marketplace-design-rights`.

These candidates are not approved until scope and value are confirmed.

---

# 52. Initial Skill Priorities

Recommended build order:

## Phase 1 — Work Control

1. `prepare-session-start-brief`;
2. `manage-task-lifecycle`;
3. `run-daily-operating-cycle`;
4. `promote-chat-decisions-to-source-of-truth`;
5. `run-weekly-operating-review`.

## Phase 2 — Safety and Continuity

6. `verify-backup-package`;
7. `run-incident-response`;
8. `audit-financial-logic`;
9. `manage-controlled-change`;
10. `classify-and-route-notification`.

## Phase 3 — Repository and Delivery

11. `consolidate-project-requirements`;
12. `prepare-codex-task`;
13. `audit-repository-readiness`;
14. `verify-end-to-end-user-flow`;
15. `verify-definition-of-done`;
16. `prepare-project-handoff`;
17. `prepare-beginner-guide`.

## Phase 4 — Business and Quality

18. `create-accountant-ready-export`;
19. `create-monetization-plan`;
20. `review-mobile-and-desktop-ux`;
21. `review-video-creative-structure`;
22. `verify-image-aspect-ratio`.

## Phase 5 — Project-Specific Expansion

Create Atlas and other project-specific Skills after current repositories, data, and business rules are verified.

---

# 53. Skill Creation Priority Test

A Skill should receive high creation priority when it:

- prevents major risk;
- reduces repeated Owner explanation;
- supports several Agents;
- blocks project delivery;
- saves significant time;
- standardizes high-impact work;
- reduces repeated failure;
- improves recovery or continuity.

A Skill should receive lower priority when it:

- serves one rare low-risk task;
- duplicates ordinary tool behavior;
- has no confirmed user;
- depends on unavailable systems;
- creates more maintenance than value.

---

# 54. Skill Registry Views

The future registry should support:

## Owner View

Show:

- critical Skills;
- Skills requiring approval;
- unsafe or failed Skills;
- maintenance cost;
- upcoming major-version decisions.

## Agent View

Show:

- available Skills;
- versions;
- triggers;
- required inputs;
- permission limits.

## Project View

Show:

- shared Skills;
- project adapters;
- project-specific Skills;
- compatibility;
- missing Skills.

## Auditor View

Show:

- expired reviews;
- untested Skills;
- unsafe permissions;
- repeated failures;
- deprecated versions still in use;
- missing maintainers.

---

# 55. Skill Register Change Control

Material updates should be recorded when:

- status changes;
- version changes;
- trigger changes;
- tool access changes;
- data authority changes;
- output changes;
- maintainer changes;
- incident occurs;
- Skill is deprecated or retired.

High-impact changes should also enter `CHANGE_REGISTER.md`.

---

# 56. Skill Audit Checks

The Internal Auditor should verify whether:

- active Skills have complete definitions;
- current versions are clear;
- tests exist;
- maintainers are assigned;
- high-risk Skills define approval boundaries;
- deprecated Skills are not used improperly;
- failure behavior is visible;
- data access matches policy;
- Agents use approved versions;
- performance claims have evidence.

---

# 57. Skill Registry Metrics

Useful metrics include:

- Skills by status;
- Skills by type;
- active Skills by tier;
- usage count;
- success rate;
- review failure rate;
- Skills without maintainers;
- Skills without tests;
- deprecated Skills still used;
- duplicate Skills;
- manual work converted into Skills;
- time saved;
- incidents connected to Skills.

More Skills are not automatically better.

---

# 58. Pre-Mac Skill Work

Before purchasing the Mac, Amo OS can:

- complete this registry;
- design shared Skills;
- define inputs and outputs;
- create templates;
- create test cases;
- map Agent dependencies;
- prepare Codex and project workflows;
- identify project-specific candidates.

Skills requiring real repositories, databases, deployments, tools, or automation should remain Proposed or Designing until those environments are available.

---

# 59. Post-Mac Skill Activation

Recommended process:

1. recover authoritative repositories and data;
2. confirm tool access and permissions;
3. select the highest-priority Skill;
4. implement or configure it in a limited environment;
5. test with historical or low-risk data;
6. record evidence;
7. review failure behavior;
8. promote to Experimental;
9. review real usage;
10. promote to Active only after value is proven.

---

# 60. Skill Review Template

```text
SKILL REVIEW

Skill ID:
Skill:
Version:
Review period:
Status:
Users:
Usage count:
Trigger accuracy:
Success rate:
Validation pass rate:
Time saved:
Cost:
Failures:
Policy or permission issues:
Known limitations:
Dependent Agents:

Recommendation:
- Promote
- Keep
- Improve
- Restrict
- Merge
- Replace
- Deprecate
- Retire

Required action:
Maintainer:
Next review:
```

---

# 61. Registry Failure Conditions

This registry has failed when:

- active Skills are missing;
- Agents use unknown versions;
- repeated procedures remain inconsistent;
- Skills lack tests;
- failure is hidden;
- outdated Skills continue operating;
- no maintainer exists;
- tool and data access are unclear;
- duplicate Skills create conflicting outputs;
- high-risk Skills execute without approval boundaries;
- the Owner cannot understand what procedures the organization relies on.

---

# 62. Final Skill Registry Rule

Amo OS should not become a collection of large prompts copied across projects.

It should develop a controlled library of reliable procedures.

The final principle is:

> Turn repeated work into a Skill, give the Skill a clear trigger and proof of success, improve it through real evidence, and retire it when a better procedure takes its place.