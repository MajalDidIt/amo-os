# AMO OS — TASK REGISTER

Version: 0.2
Owner: Amo  
Authority: Central Organizational Task Record  
Primary Language: English  
Status: Active Draft  
Last Updated: 2026-08-16

## 1. Purpose

This register records every meaningful task across Amo OS and its projects.

It exists to answer:

- What work currently exists?
- Which tasks matter most?
- Who owns each task?
- What is the current status?
- What is blocked?
- What decision or approval is required?
- What evidence exists?
- What does completion mean?
- Which tasks are stale, duplicated, deferred, or no longer useful?
- What should happen next?

The purpose is to prevent:

- hidden work;
- forgotten commitments;
- duplicate tasks;
- unclear ownership;
- false completion;
- too many tasks active at once;
- blockers remaining invisible;
- work continuing without strategic value;
- important Owner decisions being mixed with ordinary execution.

---

# 2. Relationship to the Task Management Policy

`05-operations/TASK_MANAGEMENT_POLICY.md` defines:

- how tasks are created;
- how priority is assigned;
- how owners are selected;
- valid task statuses;
- blocker handling;
- work-in-progress limits;
- review;
- completion;
- cancellation;
- archiving.

`07-registers/TASK_REGISTER.md` records:

- each actual task;
- current priority;
- current owner;
- current state;
- dependencies;
- evidence;
- review status;
- completion outcome.

The final rule is:

> The policy defines how work should move. The register shows where every important piece of work actually stands.

---

# 3. Core Task Principle

A task should represent a meaningful unit of work with:

- one clear outcome;
- one owner;
- one current state;
- one priority;
- one completion condition;
- visible blockers;
- evidence when finished.

The final principle is:

> Every task must be clear enough to execute, small enough to control, and complete only when evidence proves the intended outcome.

---

# 4. Scope

This register applies to:

- organizational work;
- project work;
- technical implementation;
- repository recovery;
- design;
- research;
- documentation;
- finance;
- reconciliation;
- security;
- backups;
- Agent work;
- Skill work;
- incident response;
- change implementation;
- tool reviews;
- Owner decisions;
- project handoffs;
- deployment;
- testing;
- monetization validation.

Very small actions may remain checklist items inside a larger task.

---

# 5. Definition of a Task

A task is a controlled unit of work that:

- has a specific result;
- has an assigned owner;
- supports an objective, decision, milestone, change, risk, incident, or operating requirement;
- can be reviewed;
- can be completed, deferred, cancelled, or superseded.

A task is not:

- a vague idea;
- an entire project;
- a permanent role;
- a broad aspiration;
- an unbounded conversation;
- an unclear reminder.

Weak task:

> Work on Atlas.

Strong task:

> Inspect the Atlas repository and produce a verified repository-readiness audit covering branches, uncommitted changes, dependencies, secrets, tests, database references, and recovery gaps.

---

# 6. Task Statuses

The Task Management Policy is the sole authority for task lifecycle status
vocabulary, meanings, and transitions. This register stores task instances and
uses the Policy terms exactly.

## Proposed

The task has been identified but not yet approved or prioritized.

## Evaluating

The task is being assessed for value, scope, cost, risk, or duplication.

## Ready

The task is approved and has enough context to begin.

## Scheduled

The task has an intended execution or review period.

## In Progress

The owner is actively executing it.

## Waiting

The task is paused for an expected external event, response, delivery, or
dependency. Record the waiting reason, party, or dependency in the task
details; do not create a competing waiting status.

## Blocked

Work cannot continue because of a specific unresolved issue.

## Review Ready

Execution is finished and evidence is available.

## Changes Required

Review identified required corrections.

## Approved

The output passed review but has not yet completed all recording or handoff
requirements.

## Completed

The output passed review and all required sources, evidence, and handoffs are
updated.

## Deferred

The task remains valid but is intentionally postponed.

## Cancelled

The task is intentionally stopped and will not be completed.

## Superseded

Another task, decision, or requirement replaced it.

## Archived

The task is preserved for history but is no longer active.

---

# 7. Task Priorities

## P0 — Immediate

Active emergency, severe incident, or critical harm.

## P1 — Urgent

Must be handled before normal work continues.

## P2 — High

Strongly supports the current primary objective or milestone.

## P3 — Normal

Useful planned work.

## P4 — Low

Optional improvement, cleanup, or future consideration.

Priority should reflect current value and risk, not emotion or task age alone.

---

# 8. Task Types

## Owner Decision

Requires Amo’s judgment, approval, or personal action.

## Execution

Produces a concrete operational result.

## Review

Checks quality, compliance, safety, or completion.

## Research

Collects and evaluates evidence for a decision.

## Technical

Involves code, repositories, infrastructure, databases, deployment, or integrations.

## Design

Involves interface, creative direction, media, visual assets, or user experience.

## Financial

Involves ledgers, formulas, budgets, reconciliation, debt, costs, or profitability.

## Security

Involves permissions, credentials, access, vulnerabilities, or containment.

## Documentation

Creates or updates authoritative documents.

## Backup and Recovery

Creates, verifies, restores, or manages recovery assets.

## Agent

Creates, tests, reviews, restricts, improves, or retires an Agent.

## Skill

Creates, tests, versions, reviews, or retires a Skill.

## Change

Implements or reviews an approved change.

## Incident

Supports containment, investigation, recovery, or post-incident work.

## Validation

Tests an assumption, feature, workflow, business model, or project hypothesis.

---

# 9. Task IDs

Every meaningful task should receive a unique ID.

Recommended format:

```text id="xq2h7m"
TSK-<DOMAIN>-<YEAR>-<NUMBER>
```

Examples:

```text id="r8w4zv"
TSK-ORG-2026-001
TSK-ATLAS-2026-004
TSK-FIN-2026-003
TSK-SEC-2026-006
TSK-SKILL-2026-008
```

For incident tasks:

```text id="e1x5qp"
TSK-INC-2026-001
```

Task IDs must not be reused.

---

# 10. Task Title Standard

Task titles should begin with a clear action.

Strong examples:

- Package Amo OS Foundation v1;
- Audit Atlas repository readiness;
- Verify current debt and capital balances;
- Create Chief Executive Agent specification;
- Test restoration of Atlas database backup;
- Review Tarane image-access controls.

Weak examples:

- Amo OS;
- Atlas stuff;
- Money;
- Agent document;
- Backup issue.

---

# 11. Mandatory Task Fields

Every meaningful task should contain:

## Task ID

Unique identifier.

## Title

Clear action-oriented title.

## Task Type

Execution, review, research, and so on.

## Project or Domain

The organizational or project area.

## Priority

P0–P4.

## Status

Current lifecycle state.

## Task Owner

One person, Agent, or role responsible for progress.

## Requested By

Person, Agent, decision, change, incident, risk, or review that created the task.

## Objective

The outcome the task supports.

## Description

What must be done.

## Completion Condition

What proves the task is complete.

## Evidence Required

What must be attached, linked, or recorded.

## Dependencies

What must happen first.

## Blockers

What currently prevents progress.

## Review Requirement

Who must review and what review level applies.

## Next Action

The smallest meaningful next step.

## Created Date

When the task entered the register.

## Last Updated

When status or content was last reviewed.

## Related Records

Decisions, assumptions, risks, changes, incidents, backups, Agents, Skills, tools, or milestones.

---

# 12. Optional Task Fields

A task may also include:

- due date;
- target trigger;
- estimate;
- actual effort;
- cost;
- environment;
- repository;
- branch;
- pull request;
- file;
- meeting;
- communication channel;
- handoff owner;
- acceptance test;
- known limitations;
- recurrence;
- parent task;
- subtasks;
- source-of-truth destination;
- cancellation reason;
- closure notes.

---

# 13. Task Owner Rule

Every active task must have one primary owner.

The owner is responsible for:

- understanding the task;
- maintaining status;
- identifying blockers;
- preserving evidence;
- requesting review;
- recommending completion, deferment, or cancellation.

The owner may delegate subtasks but remains accountable for the outcome.

---

# 14. Requested By

The task source may be:

- Amo;
- Chief Executive Agent;
- Project Manager;
- Internal Auditor;
- Change Record;
- Incident Record;
- Risk Record;
- Assumption validation;
- Weekly Review;
- Customer feedback;
- repository audit;
- financial review.

The requestor does not automatically become the owner.

---

# 15. Objective Link

Every important task should support a larger objective.

Possible objective sources:

- current session objective;
- project milestone;
- active change;
- risk mitigation;
- incident response;
- Agent activation;
- Skill implementation;
- monetization test;
- backup requirement.

Tasks without a clear objective should be questioned.

---

# 16. Task Description Standard

The description should explain:

- scope;
- relevant source;
- major constraints;
- required actions;
- exclusions.

It should not repeat an entire project history.

Example:

> Export all approved Amo OS Foundation v1 documents from conversation, assign final filenames, create a manifest and README, place them in an owner-controlled repository, create a separate archive, and verify that both copies open successfully.

---

# 17. Completion Condition

A completion condition should be observable.

Weak:

> Atlas is better organized.

Strong:

> Every Atlas repository has been inventoried, Git status and branches recorded, uncommitted work preserved, secrets scanned, an owner-controlled remote created, an independent clone tested, and known recovery gaps documented.

A task cannot be completed based only on effort.

---

# 18. Evidence Requirements

Possible evidence includes:

- file link;
- commit hash;
- pull request;
- test result;
- screenshot;
- report;
- reconciliation;
- backup verification;
- deployment URL;
- approval record;
- review decision;
- exported artifact;
- source update.

Evidence requirements should match impact.

---

# 19. Task Readiness

A task is Ready when:

- outcome is clear;
- owner is assigned;
- necessary authority exists;
- key dependencies are available;
- completion condition is defined;
- required source can be located.

A task with missing material information should remain Proposed, Evaluating, or Blocked.

---

# 20. Task Breakdown

Break a task into subtasks when:

- several people or Agents are involved;
- separate evidence is needed;
- execution spans different systems;
- one part can complete independently;
- one part requires approval;
- failure in one part should not hide progress elsewhere.

Avoid excessive subdivision into meaningless microtasks.

---

# 21. Parent Tasks and Subtasks

A parent task should track the full outcome.

Subtasks should track distinct execution units.

Example:

```text id="y5f0mu"
Parent:
Package Amo OS Foundation v1

Subtasks:
1. Finalize document inventory
2. Export approved documents
3. Create README and manifest
4. Create repository
5. Create cloud archive
6. Verify independent restoration
```

The parent should not become Completed until required subtasks pass.

---

# 22. Dependencies

Dependencies may include:

- Owner approval;
- source access;
- verified destination environment;
- repository recovery;
- backup;
- current financial data;
- provider response;
- another task;
- Agent specification;
- Skill definition;
- legal review;
- customer feedback.

Dependencies should be linked where possible.

---

# 23. Blockers

A blocker is a condition currently preventing meaningful progress.

Types:

## Access Blocker

Missing account, repository, file, device, or permission.

## Decision Blocker

Authorized choice is required.

## Information Blocker

Material facts are missing.

## Technical Blocker

System or code failure prevents continuation.

## Financial Blocker

Budget or funding is unavailable.

## External Blocker

Provider, partner, customer, or third party is required.

## Priority Blocker

Higher-value work intentionally takes precedence.

## Safety Blocker

Work cannot proceed without unacceptable risk.

A task should not remain Blocked without a named next action.

---

# 24. Blocker Record

A blocker should include:

- blocker type;
- description;
- owner;
- action required;
- escalation trigger;
- review date;
- related task or decision.

Example:

```text id="w5aor9"
Blocker:
Source Windows device not currently accessible.

Owner:
Amo.

Action:
Arrange access and preserve the system before migration.

Escalate when:
The destination environment is verified but source access remains unavailable.
```

---

# 25. Waiting Status

Use `Waiting` when the task can continue after a specific input, approval,
external event, response, delivery, or dependency. The record should state
exactly what is missing and who or what is awaited.

Weak:

> Waiting for more information.

Strong:

> Waiting for a current protected liabilities summary, verified available capital, and minimum operating-capital requirement.

---

# 26. Approval Context for `Waiting`

Use `Waiting` when implementation is prepared, authority is known, and one
decision is needed. The task should state the decision required,
recommendation, deadline or trigger, and impact of delay.

---

# 27. In Progress Standard

A task should be In Progress only when active work is actually occurring.

Do not mark a task In Progress merely because it is important or assigned.

Too many In Progress tasks create false visibility.

---

# 28. Work-in-Progress Limits

Recommended starting limits:

## Owner

- one primary active task;
- up to two secondary active actions.

## Project Manager

- up to three major active tasks per project.

## Specialist Agent

- one or two high-impact active tasks at a time.

## Organization

Prioritize a limited set of current P1 and P2 tasks.

Limits may change with real operating evidence.

---

# 29. Review Ready

A task may move to Review Ready when:

- execution is complete;
- evidence is attached;
- known limitations are stated;
- completion condition is believed to be met;
- source updates are prepared.

The owner should not self-approve high-risk work unless explicitly authorized.

---

# 30. Review Outcomes

Possible review outcomes:

## Pass

Completion condition is met.

## Pass with Warnings

Task may complete, but limitations or follow-up remain.

## Changes Required

Specific corrections are needed.

## Failed

The result does not meet the intended outcome.

## Independent Review Required

Risk or uncertainty requires another reviewer.

## More Evidence Required

Work may be correct, but proof is insufficient.

---

# 31. Completed Status

A task may be Completed only when:

- completion condition is met;
- evidence exists;
- required review passes;
- related sources are updated;
- follow-up tasks are created where needed;
- known gaps are recorded.

“Done” should describe outcome, not activity.

---

# 32. Incomplete Scope With Delivered Work

Delivered work does not create a separate lifecycle status. Preserve what was
delivered, what is missing, and why in the task record, then select the
truthful Policy status: `In Progress`, `Waiting`, `Blocked`, `Changes
Required`, or `Deferred`. Create a separate follow-up task where the remaining
work is distinct.

---

# 33. Deferred Tasks

A deferred task should include a clear trigger.

Strong:

> Review after Atlas repository and database recovery.

Weak:

> Do later.

A task should be deferred when:

- timing is wrong;
- dependency is unavailable;
- priority is lower;
- budget is not justified;
- evidence is insufficient.

---

# 34. Deferred Tasks With a Resume Trigger

Use `Deferred` when work is intentionally postponed. The task should define
the postponement reason, current state, resume trigger, and review date. Use
`Waiting` or `Blocked` instead when an external event or unresolved issue
controls progress.

---

# 35. Cancelled Tasks

Cancel when:

- value no longer exists;
- scope changed;
- another task covers the outcome;
- project closed;
- risk became unacceptable;
- assumptions failed;
- cost exceeds benefit.

Cancellation should preserve the reason.

---

# 36. Superseded Tasks

Use Superseded when a newer task replaces the work.

The old task should link to:

- new Task ID;
- reason;
- transferred evidence;
- remaining scope.

Do not delete old task history.

---

# 37. Unsuccessful Attempts

An unsuccessful attempt should record the attempted approach, expected result,
actual result, evidence, impact, lesson, and retry or replacement decision.
Select the truthful Policy status: `Changes Required` when correction is
needed, `Blocked` when an unresolved condition prevents progress, `Cancelled`
when work stops, or `Superseded` when replacement work takes over. Do not hide
the history by changing the title or creating a new task without traceability.

---

# 38. Stale Tasks

A task may be stale when:

- status has not changed;
- no next action exists;
- owner no longer applies;
- dependency changed;
- priority is outdated;
- task is effectively abandoned.

Stale-task review should decide:

- restart;
- reassign;
- clarify;
- defer;
- cancel;
- supersede.

---

# 39. Duplicate Tasks

Possible duplicate indicators:

- same completion condition;
- same owner and source;
- same change or risk;
- same expected output;
- same blocked state.

Duplicates should be:

- merged;
- linked as subtasks;
- clarified;
- cancelled.

---

# 40. Task Priority Review

Priority should be reconsidered when:

- incident occurs;
- financial state changes;
- repository access becomes available;
- customer opportunity appears;
- blocker clears;
- risk increases;
- project milestone changes;
- Owner changes direction.

Task age alone should not automatically increase priority.

---

# 41. Owner Action Queue

Tasks requiring Amo should be separated from ordinary work.

Recommended Owner Action Queue fields:

| Task ID | Decision or Action | Why It Matters | Recommendation | Consequence of Delay | Required By |
|---|---|---|---|---|---|

The queue should contain only tasks that genuinely require Amo.

---

# 42. Session Task Selection

At the start of a serious work session, select:

- one primary task;
- up to two secondary actions;
- one completion condition.

The selected task should connect to the Session Start Brief.

---

# 43. Daily Task Review

Daily review should inspect:

- current P0 and P1 tasks;
- primary task;
- blockers;
- Owner decisions;
- Review Ready items;
- tasks completed today;
- carryover.

Do not perform a full portfolio review every day unless conditions justify it.

---

# 44. Weekly Task Review

Weekly review should identify:

- completed outcomes;
- tasks with no milestone value;
- stale tasks;
- blocked tasks;
- Owner bottlenecks;
- too many active tasks;
- missing review;
- recurring failures;
- next-week priorities.

Activity volume should not replace outcome evaluation.

---

# 45. Task Cost

Where material, record:

- money;
- Agent or API cost;
- subscription cost;
- human time;
- implementation effort;
- review effort;
- opportunity cost.

High-cost low-value tasks should be challenged.

---

# 46. Task Risk

A task may carry risks such as:

- financial error;
- data loss;
- privacy exposure;
- production instability;
- scope growth;
- provider dependence;
- legal or platform risk;
- irreversible change.

High-risk tasks should link to the Risk Register and relevant Change Record.

---

# 47. Task Authority

A task should state whether the owner may:

- analyze;
- draft;
- create;
- modify;
- deploy;
- send;
- delete;
- approve;
- close.

Assigning a task does not automatically grant authority.

---

# 48. Task Handoff

A handoff should include:

- current state;
- completed work;
- remaining work;
- evidence;
- blockers;
- assumptions;
- next action;
- source locations;
- authority limits.

The original owner remains responsible until the new owner accepts the handoff.

---

# 49. Recurring Tasks

Recurring tasks may include:

- weekly review;
- backup verification;
- subscription review;
- financial reconciliation;
- risk review;
- Agent review.

A recurring task should define:

- cadence;
- trigger;
- owner;
- completion condition;
- evidence;
- next occurrence.

Repeated work may later become a Skill or automation.

---

# 50. Task Source-of-Truth Updates

A task may require updates to:

- project definition;
- current state;
- Decision Log;
- Assumption Log;
- Risk Register;
- Change Register;
- Incident Register;
- Agent Registry;
- Skill Registry;
- Backup Register;
- Tool Register;
- code repository;
- database;
- design file.

A task is incomplete when its outcome conflicts with official records.

---

# 51. Task Register Summary Table

Recommended central table:

| Task ID | Task | Project | Type | Priority | Status | Owner | Blocker | Next Action | Review |
|---|---|---|---|---|---|---|---|---|---|

---

# 52. Full Task Record Template

```text id="fcw7nm"
Task ID:
Title:
Task type:
Project or domain:
Priority:
Status:

Requested by:
Task owner:
Reviewer:
Review level:

Objective:
Description:
In scope:
Out of scope:

Completion condition:
Evidence required:
Acceptance tests:
Known limitations:

Dependencies:
Blockers:
Blocker owner:
Escalation trigger:

Authority:
Tools:
Data access:
Environment:
Budget:
Estimated effort:

Created:
Scheduled:
Started:
Last updated:
Target date or trigger:
Completed:

Next action:
Handoff:
Source-of-truth updates:

Related project:
Related milestone:
Related decision:
Related assumption:
Related risk:
Related change:
Related incident:
Related override:
Related backup:
Related Agent:
Related Skill:
Related tool:

Review outcome:
Completion evidence:
Cancellation or deferment reason:
Superseded by:
Final notes:
```

---

# 53. Compact Task Record

For contained low-risk work:

```text id="5drqwu"
Task ID:
Task:
Owner:
Priority:
Status:
Done when:
Blocker:
Next action:
Review:
```

P0, P1, financial, security, production, and major change tasks should normally use the full record.

---

# 54. Initial Task Register

The following tasks emerge directly from the current Amo OS foundation.

They are planning records until actual execution begins.

---

## TSK-ORG-2026-001 — Finalize Foundation v1 Document Inventory

### Type

Documentation and Governance.

### Project

Amo OS.

### Priority

P1.

### Status

In Progress.

### Owner

Amo.

### Objective

Define exactly which documents belong to Amo OS Foundation v1 and stop uncontrolled expansion.

### Description

Create a complete inventory of:

- finished policy documents;
- protocols;
- central registers;
- required templates;
- Agent specifications;
- Skill definitions;
- deferred future documents.

### Completion Condition

A versioned inventory clearly identifies:

- included files;
- missing essential files;
- deferred files;
- packaging order;
- Foundation v1 completion boundary.

### Related Risk

`RSK-ORG-001`.

### Next Action

Review all completed documents and classify remaining work as Essential, Useful Later, or Deferred.

---

## TSK-ORG-2026-002 — Package Amo OS Foundation v1

### Type

Documentation, Technical, and Backup.

### Project

Amo OS.

### Priority

P1.

### Status

Waiting.

### Owner

Amo.

### Dependency

`TSK-ORG-2026-001`.

### Objective

Move Amo OS from conversation-based drafts into durable owner-controlled files.

### Description

Export approved documents, assign filenames, create directory structure, add README and manifest, place under version control, create independent archive, and verify restoration.

### Completion Condition

Foundation v1 can be opened and reconstructed without chat history.

### Evidence Required

- repository;
- file manifest;
- cloud archive;
- independent backup;
- restore-test record.

### Related Change

`CHG-ORG-2026-001`.

### Related Backup

`BKP-AMOOS-2026-001`.

### Related Incident

`INC-ORG-2026-001`.

---

## TSK-SEC-2026-001 — Select or Confirm Password Manager

### Type

Security and Tool.

### Project

Amo OS Organization.

### Priority

P1 before migration.

### Status

Ready.

### Owner

Amo.

### Objective

Create secure owner-controlled credential management before repository and provider migration.

### Completion Condition

A trusted password manager is selected or confirmed, Owner recovery works, MFA is active, and the system is ready for critical account inventory.

### Related Decision

`DEC-TOOLS-002`.

### Related Change

`CHG-SEC-2026-001`.

---

## TSK-SEC-2026-002 — Create Critical Account Inventory

### Type

Security, Ownership, and Documentation.

### Priority

P1 before migration.

### Status

Waiting.

### Owner

Amo.

### Dependency

`TSK-SEC-2026-001`.

### Objective

Record ownership and recovery state for Tier 0 accounts.

### Required Scope

- GitHub;
- email;
- databases;
- deployment;
- domains;
- cloud storage;
- billing;
- MFA;
- administrators;
- credential references.

### Completion Condition

Every Tier 0 provider has a verified Owner, recovery method, and access state.

### Related Backup

`BKP-ORG-2026-001`.

---

## TSK-DEV-2026-001 — Prepare Repository Recovery Checklist

### Type

Technical and Recovery.

### Priority

P1 before source-machine access.

### Status

Ready.

### Owner

Amo or future technical recovery lead.

### Objective

Prepare a safe, repeatable procedure for recovering every project from the source Windows system.

### Completion Condition

The checklist covers:

- project inventory;
- Git status;
- branches;
- tags;
- remotes;
- uncommitted work;
- secrets;
- databases;
- local assets;
- archives;
- remote transfer;
- clone verification;
- build verification.

### Related Risk

`RSK-DEV-001`.

### Related Change

`CHG-DEV-2026-001`.

---

## TSK-DEV-2026-002 — Recover Atlas Repository

### Type

Technical and Recovery.

### Project

Atlas.

### Priority

P1 after development-environment readiness.

### Status

Blocked.

### Owner

Amo and future Atlas recovery lead.

### Blocker

Required source environment and repository access remain Unverified.

### Completion Condition

The full Atlas repository is owner-controlled, backed up, independently cloned, inspected, and documented.

### Evidence Required

- GitHub repository;
- branch list;
- uncommitted-change record;
- secret scan;
- independent clone;
- build or known-failure report;
- Backup ID.

### Related Change

`CHG-DEV-2026-001`.

### Related Backup

`BKP-ATLAS-2026-001`.

---

## TSK-ATLAS-2026-001 — Audit Atlas Repository Readiness

### Type

Technical Review.

### Project

Atlas.

### Priority

P1 after recovery.

### Status

Waiting.

### Dependency

`TSK-DEV-2026-002`.

### Owner

Atlas Project Manager or technical Agent.

### Completion Condition

A repository audit identifies:

- stack;
- architecture;
- current features;
- broken areas;
- dependencies;
- tests;
- security issues;
- deployment state;
- database links;
- recovery gaps;
- recommended next milestone.

### Skill

`audit-repository-readiness`.

---

## TSK-ATLAS-2026-002 — Verify Atlas Current Financial Sources

### Type

Financial and Data.

### Project

Atlas.

### Priority

P1 after data access.

### Status

Blocked.

### Blocker

Current ledger, spreadsheets, database, and operational records are not yet available for direct inspection.

### Owner

Atlas Financial Reconciliation Agent or Finance Agent.

### Completion Condition

Authoritative financial sources, date ranges, identities, platforms, accounts, and known gaps are documented.

### Related Risks

- `RSK-ATLAS-001`;
- `RSK-FIN-003`.

---

## TSK-ATLAS-2026-003 — Design Connected Atlas Ledger

### Type

Financial, Data, and Product.

### Priority

P1 after source verification.

### Status

Waiting.

### Dependencies

- `TSK-ATLAS-2026-001`;
- `TSK-ATLAS-2026-002`.

### Owner

Atlas Project Manager and Finance Agent.

### Completion Condition

A reviewed data model connects identities, accounts, platforms, transactions, events, bonuses, rollover, outcomes, expenses, and profits.

### Related Change

`CHG-ATLAS-2026-001`.

---

## TSK-FIN-2026-001 — Refresh Current Financial State

### Type

Financial.

### Priority

P1 before any capital-allocation plan.

### Status

Waiting.

### Owner

Amo with Finance Agent support.

### Required Input

- current cash;
- current operational capital;
- protected current liabilities reference;
- recent payments;
- current expected income;
- minimum required operational capital.

### Completion Condition

A dated and reconciled financial snapshot separates protected, available, owed, restricted, and expected amounts.

### Related Assumptions

- `ASM-FIN-001`;
- `ASM-FIN-002`.

### Related Risks

- `RSK-FIN-001`;
- `RSK-FIN-003`.

---

## TSK-AGENT-2026-001 — Create Chief Executive Agent Specification

### Type

Agent Design.

### Priority

P2.

### Status

Ready.

### Owner

Amo.

### Objective

Convert the Chief Executive Agent registry entry into an implementable specification.

### Required Scope

- mission;
- inputs;
- outputs;
- tools;
- data;
- memory;
- authority;
- escalation;
- metrics;
- tests;
- shutdown conditions.

### Completion Condition

`09-agents/chief-executive-agent/AGENT_SPEC.md` is complete and ready for controlled testing.

---

## TSK-AGENT-2026-002 — Create Internal Systems Auditor Specification

### Type

Agent Design.

### Priority

P2.

### Status

Ready.

### Owner

Amo.

### Completion Condition

The Auditor specification defines independence, audit scope, evidence standards, severity, escalation, tools, tests, and limits.

---

## TSK-SKILL-2026-001 — Build prepare-session-start-brief Skill

### Type

Skill Implementation and Validation.

### Priority

P2.

### Status

Completed.

### Owner

Amo.

### Objective

Implement the first restricted local Amo OS Skill without activating an Agent, automation, external connection, database, or persistent memory.

### Completion Condition

The Skill has:

- trigger;
- non-trigger;
- input schema;
- procedure;
- output formats;
- evidence checks;
- escalation rules;
- test cases;
- version.

### Evidence

- branch: `feat/minimum-amo-runtime`;
- standard-library Python runtime and explicit implementation map;
- 22 deterministic unit and safety tests passed;
- real `python3 -m amo_os doctor` result: Pass;
- real manual Skill invocation result: Pass;
- generated run evidence under ignored `.amo-os/runs/`.

### Limitations

- manual invocation only;
- no Agent execution;
- no autonomous trigger, schedule, background work, network, database, or persistent memory;
- Owner review is required before Phase 5B.

### Next Action

Owner reviews Phase 5A evidence and decides whether to authorize Phase 5B.

### Related Registry Entry

`SKL-OPS-001`.

---

## TSK-SKILL-2026-002 — Build promote-chat-decisions-to-source-of-truth Skill

### Type

Skill Design.

### Priority

P1.

### Status

Ready.

### Owner

Amo.

### Objective

Reduce the risk that approved work remains only in conversation.

### Completion Condition

The Skill can identify approved decisions and documents, detect conflicts, update authoritative files, mark old sources superseded, and produce a promotion report.

### Related Risk

`RSK-ORG-002`.

### Related Registry Entry

`SKL-DOC-002`.

---

## TSK-SKILL-2026-003 — Build verify-backup-package Skill

### Type

Skill Design and Recovery.

### Priority

P1 before first critical backup.

### Status

Ready.

### Owner

Amo.

### Completion Condition

The Skill verifies existence, readability, contents, ownership, encryption, restoration, gaps, evidence, and register updates.

### Related Registry Entry

`SKL-RECOVERY-002`.

---

## TSK-TOOLS-2026-001 — Review Google Drive and Dropbox Roles

### Type

Tool Evaluation.

### Priority

P3.

### Status

Deferred.

### Owner

Amo or Tool and Cost Management Agent.

### Review Trigger

After actual storage volume, subscription status, collaboration needs, and backup architecture are known.

### Completion Condition

Each retained provider has one clear role, known cost, owner, permissions, and exit plan.

### Related Change

`CHG-TOOLS-2026-001`.

---

## TSK-CARWASH-2026-001 — Inspect Current Export Implementation

### Type

Technical, Financial, and Product Review.

### Project

Morteza Carwash.

### Priority

P2 after project recovery.

### Status

Blocked.

### Blocker

Repository and current export files are not yet available.

### Completion Condition

Current data fields, formulas, output structure, print needs, and accountant pain points are documented.

### Related Change

`CHG-CARWASH-2026-001`.

---

## TSK-TARANE-2026-001 — Define Private Image Storage Requirements

### Type

Privacy, Product, and Technical Design.

### Project

Tarane.

### Priority

P2 before customer-image implementation.

### Status

Ready.

### Owner

Tarane Project Manager and Security Agent.

### Completion Condition

The project defines:

- image classification;
- storage;
- user isolation;
- Agent access;
- sharing;
- retention;
- deletion;
- backup;
- consent;
- recovery.

### Related Change

`CHG-TARANE-2026-001`.

---

# 55. Current Recommended Owner Action Queue

The current Owner Action Queue should remain small.

## OA-1 — Define Foundation v1 Completion Boundary

Related Task:

`TSK-ORG-2026-001`.

Why it matters:

Without a fixed boundary, documentation may continue indefinitely.

Recommended action:

Classify all remaining documents as:

- Essential before packaging;
- Useful after packaging;
- Deferred.

## OA-2 — Select or Confirm Password Manager

Related Task:

`TSK-SEC-2026-001`.

Why it matters:

Critical account migration cannot be safely controlled without credential ownership and recovery.

## OA-3 — Preserve Device and Repository Recovery Sequence

Related Task:

`TSK-DEV-2026-001`.

Why it matters:

The source system must not be modified or cleaned before verified recovery copies exist.

---

# 56. Current Primary Task Recommendation

The current strongest primary task is:

`TSK-ORG-2026-001 — Finalize Foundation v1 Document Inventory`

Reason:

- the core policies and central registers are now largely defined;
- continued unrestricted document creation increases bureaucracy risk;
- packaging cannot begin until the boundary is clear;
- the task moves Amo OS from design toward implementation.

Completion condition:

> A final Foundation v1 inventory identifies exactly what must be completed before packaging and what must be deferred.

---

# 57. Task Register Review Workflow

```text id="ofor7h"
Collect new work
→ determine whether it deserves a task
→ define outcome and completion condition
→ assign owner and priority
→ identify dependencies and blockers
→ execute within work-in-progress limits
→ attach evidence
→ review
→ complete, defer, cancel, fail, or supersede
→ update related sources
```

---

# 58. Task Dashboard Views

## Owner View

Show:

- current primary task;
- P0 and P1 tasks;
- Owner Action Queue;
- decisions required;
- blockers requiring Amo;
- Review Ready items;
- recently completed outcomes.

## Executive View

Show:

- tasks by project;
- current milestones;
- overloaded owners;
- blocked tasks;
- stale tasks;
- work-in-progress;
- task-to-value relationship.

## Project Manager View

Show:

- project tasks;
- priorities;
- dependencies;
- reviews;
- milestone progress;
- project-specific risks.

## Auditor View

Show:

- completed tasks without evidence;
- stale In Progress tasks;
- missing owners;
- duplicated tasks;
- priority manipulation;
- tasks without objectives;
- unresolved Changes Required items;
- cancelled work without reason.

---

# 59. Task Notifications

Notifications should follow `05-operations/NOTIFICATION_POLICY.md`.

## N0

- P0 task cannot be contained;
- critical financial or security task failed;
- emergency response task is blocked.

## N1

- P1 Owner decision required;
- critical blocker;
- failed rollback task;
- serious review failure.

## N2

- P2 milestone task blocked;
- approval delay affects delivery;
- stale high-priority task;
- review requires Owner direction.

## N3

- task Review Ready;
- task Completed;
- ordinary blocker assigned;
- weekly task summary ready.

## N4

- low-priority status update requiring no action.

---

# 60. Task Metrics

Useful metrics include:

- tasks by status;
- tasks by priority;
- tasks by project;
- work-in-progress count;
- completion rate;
- review pass rate;
- rework rate;
- stale-task count;
- blocked-task age;
- Owner Action Queue size;
- tasks completed without evidence;
- cancelled-task rate;
- task-to-milestone contribution;
- recurring tasks converted into Skills.

Task volume is not a success metric by itself.

---

# 61. Task Audit Checks

The Internal Auditor should verify:

- every active task has one owner;
- priority is justified;
- In Progress reflects real work;
- completion conditions are observable;
- evidence exists;
- review requirements are followed;
- blocked tasks have next actions;
- stale tasks are resolved;
- cancelled tasks preserve reasons;
- related changes, incidents, and decisions are updated;
- task volume does not replace strategic progress.

---

# 62. Task Operations Agent

The future Task Operations Agent may:

- maintain this register;
- detect stale tasks;
- identify duplicates;
- enforce status rules;
- classify blockers;
- prepare Owner Action Queue;
- route Review Ready items;
- maintain work-in-progress limits;
- prepare daily and weekly task summaries.

It may not:

- invent strategic priorities;
- mark high-risk tasks complete without review;
- hide blocked work;
- delete history;
- assign Owner authority to another Agent.

---

# 63. Task Management Skill

The shared Skill:

`manage-task-lifecycle`

should:

1. determine whether a task is needed;
2. define outcome;
3. assign type, project, owner, and priority;
4. define completion and evidence;
5. identify dependencies and blockers;
6. maintain status;
7. route review;
8. close or reclassify correctly;
9. update related records;
10. preserve task history.

---

# 64. Pre-environment-verification Task Status

Before required project systems and access are verified:

- planning and document tasks may proceed;
- repository, database, deployment, and recovery tasks may remain Ready, Waiting, or Blocked;
- technical completion must not be claimed without evidence;
- current barriers should be recorded honestly;
- task priority should shift when system access becomes available.

---

# 65. Immediate Task Priorities

The recommended immediate order is:

1. finalize Foundation v1 inventory;
2. build any last essential missing register or template;
3. package Foundation v1;
4. select or confirm password manager;
5. prepare critical account inventory;
6. prepare repository recovery checklist;
7. execute repository recovery after development-environment readiness;
8. audit Atlas first;
9. activate selected Agents and Skills in restricted mode.

---

# 66. Task Register Failure Conditions

This register has failed when:

- important work remains hidden;
- tasks have no owner;
- too many tasks are In Progress;
- blocked tasks have no next action;
- priorities do not reflect value or risk;
- completion is based on effort rather than evidence;
- Owner decisions are mixed with ordinary work;
- stale tasks accumulate;
- cancelled tasks disappear without explanation;
- task activity increases while project milestones do not move;
- the Owner cannot quickly see what matters now.

---

# 67. Final Task Rule

Amo OS should turn intentions into controlled, visible outcomes.

The final principle is:

> Give every important task one outcome, one owner, one priority, one current state, one next action, and one proof that the work is truly complete.
