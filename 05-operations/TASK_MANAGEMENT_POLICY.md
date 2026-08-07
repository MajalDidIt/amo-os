# AMO OS — TASK MANAGEMENT POLICY

Version: 0.1  
Owner: Amo  
Authority: Foundational Work Management Policy  
Primary Language: English  
Status: Active Draft  
Last Updated: 2026-08-04

## 1. Purpose

This policy defines how tasks are created, classified, prioritized, assigned, tracked, reviewed, completed, deferred, cancelled, and archived inside Amo OS.

It applies to:

- the Owner;
- Chief Executive Agent;
- Project Managers;
- specialist Agents;
- Skills;
- Codex;
- automations;
- team members;
- contractors;
- project backlogs;
- operational workflows;
- incident work;
- maintenance work.

The purpose is to ensure that work does not become:

- vague;
- duplicated;
- ownerless;
- permanently blocked;
- falsely completed;
- forgotten;
- disconnected from project value;
- hidden across chats and tools.

---

# 2. Core Task Principle

Every meaningful task must answer:

- What must be done?
- Why does it matter?
- Which project owns it?
- Who is responsible?
- What is required to begin?
- What output must exist?
- How will success be verified?
- What happens if it becomes blocked?
- Where will the result be recorded?

The final rule is:

> A task is not real operational work until it has a clear owner, status, next action, and completion condition.

---

# 3. Relationship to Other Policies

This policy operates under:

- `05-operations/SESSION_START_PROTOCOL.md`
- `05-operations/DAILY_OPERATING_PROTOCOL.md`
- `04-organization/PROJECT_LIFECYCLE.md`
- `04-organization/PROJECT_CLASSIFICATION.md`
- `05-operations/COMMUNICATION_POLICY.md`
- `02-governance/APPROVAL_MATRIX.md`
- `05-operations/DEFINITION_OF_DONE.md`
- `02-governance/SOURCE_OF_TRUTH_POLICY.md`
- `01-constitution/HUMAN_OVERRIDE_POLICY.md`

When task-management convenience conflicts with governance, security, financial, privacy, or ethical policy, the higher-level policy wins.

---

# 4. Definition of a Task

A task is a bounded unit of work that:

- belongs to a project or organizational responsibility;
- has one primary expected result;
- has an assigned owner or approved unassigned state;
- can move through defined statuses;
- can be reviewed;
- can be completed, cancelled, or superseded.

A task is not:

- a general ambition;
- an entire project;
- an undefined idea;
- a conversation topic;
- a permanent responsibility;
- a vague reminder.

Examples:

Weak:

> Improve Atlas.

Strong:

> Map all Atlas transaction relationships and produce a reconciliation model linking identities, accounts, deposits, withdrawals, events, and profit records.

---

# 5. Work Hierarchy

Amo OS should organize work using this hierarchy:

```text
Portfolio
→ Project
→ Objective
→ Milestone
→ Workstream
→ Task
→ Subtask or Checklist Item
```

## Objective

A meaningful project outcome.

Example:

> Deploy the first owner-controlled Atlas version.

## Milestone

A major measurable stage.

Example:

> Complete repository and database audit.

## Workstream

A connected area of work.

Example:

> Financial data model.

## Task

A bounded deliverable.

Example:

> Audit deposit and withdrawal relationships.

## Subtask

A smaller step supporting one task.

Example:

> List all tables containing transaction IDs.

---

# 6. Task IDs

Every significant tracked task should have a unique ID.

Recommended format:

```text
TSK-<PROJECT>-<NUMBER>
```

Examples:

```text
TSK-ATLAS-001
TSK-AMOOS-014
TSK-CARWASH-008
TSK-TARANE-021
TSK-UNIVERSE-012
```

For organizational tasks:

```text
TSK-ORG-001
```

For incidents:

```text
TSK-INC-2026-001
```

Task IDs should not be reused after cancellation or deletion.

---

# 7. Task Title Standard

Task titles should be:

- short;
- action-oriented;
- specific;
- searchable;
- understandable without opening the full task.

Preferred structure:

```text
Verb + object + outcome
```

Examples:

- Audit Atlas financial relationships;
- Verify mobile role dashboards;
- Create encrypted project backup;
- Repair Supabase permission policies;
- Prepare owner operations guide;
- Define Tarane launch scope.

Avoid titles such as:

- Fix stuff;
- Work on app;
- Important;
- Final changes;
- New version;
- Continue project.

---

# 8. Mandatory Task Fields

Every significant task should contain:

## Task ID

Unique identifier.

## Title

Clear action-oriented name.

## Project

Owning project or organizational system.

## Objective or Milestone

The larger result it supports.

## Purpose

Why the task matters.

## Owner

One directly responsible person, Agent, or role.

## Contributors

Optional supporting roles.

## Priority

P0–P5.

## Status

One approved task status.

## Inputs

Required information, files, tools, access, or decisions.

## Output

The artifact or operational result to be produced.

## Completion Condition

Observable evidence proving success.

## Reviewer

Who or what validates the result.

## Dependencies

Other tasks, decisions, people, or systems required.

## Risk

Important financial, security, privacy, scope, or continuity concerns.

## Next Action

The immediate executable step.

## Created Date

When the task entered the system.

## Updated Date

Most recent meaningful update.

## Review or Due Point

A real deadline or review trigger, when applicable.

---

# 9. Optional Task Fields

Tasks may also include:

- estimated effort;
- budget;
- actual cost;
- project phase;
- service level;
- source links;
- related decisions;
- related risks;
- related incident;
- Agent or Skill used;
- evidence links;
- blocked reason;
- carryover count;
- cancellation reason;
- lessons learned;
- automation eligibility.

Optional fields should be used only when they improve control.

---

# 10. Task Statuses

Every task must have one current status.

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

The task is paused for an expected external event, response, delivery, or dependency.

## Blocked

Work cannot continue because of a specific unresolved issue.

## Review Ready

Execution is finished and evidence is available.

## Changes Required

Review identified required corrections.

## Approved

The output passed review but has not yet completed all recording or handoff requirements.

## Completed

The output passed review and all required sources, evidence, and handoffs are updated.

## Deferred

The task remains valid but is intentionally postponed.

## Cancelled

The task is intentionally stopped and will not be completed.

## Superseded

Another task, decision, or requirement replaced it.

## Archived

The task is preserved for history but is no longer active.

---

# 11. Status Transition Rules

Recommended task flow:

```text
Proposed
→ Evaluating
→ Ready
→ Scheduled
→ In Progress
→ Review Ready
→ Approved
→ Completed
```

Possible alternate paths:

```text
In Progress → Blocked
In Progress → Waiting
Review Ready → Changes Required
Changes Required → In Progress
Ready → Deferred
Any active status → Cancelled
Any active status → Superseded
Completed → Archived
```

A task must not jump directly from Proposed to Completed without evidence and review.

---

# 12. Ready Gate

A task may enter `Ready` only when:

- its purpose is understood;
- owner is assigned;
- expected output is defined;
- completion condition exists;
- major dependencies are known;
- required authority exists;
- required inputs are available or safely obtainable;
- no duplicate task already owns the same result;
- task scope is small enough to manage.

Tasks that fail this gate remain Proposed, Evaluating, or Blocked.

---

# 13. In-Progress Gate

A task may enter `In Progress` only when:

- the owner has accepted responsibility;
- the immediate next action is known;
- tools and access are available;
- the task does not conflict with a higher-priority active task;
- work-in-progress limits allow it;
- required backups exist for high-risk actions.

A task should not be marked In Progress merely because someone intends to work on it later.

---

# 14. Review-Ready Gate

A task may enter `Review Ready` only when:

- required output exists;
- completion condition is believed to be satisfied;
- tests or checks were performed;
- evidence is attached;
- known limitations are stated;
- source files are saved;
- no critical failure is hidden;
- the reviewer has enough context.

---

# 15. Completed Gate

A task reaches `Completed` only when:

- review passes;
- required corrections are finished;
- evidence is preserved;
- authoritative sources are updated;
- affected tasks or roles are informed;
- decisions are recorded;
- important lessons are captured;
- temporary access or files are cleaned up when appropriate;
- no critical unresolved condition remains within task scope.

---

# 16. Priority Levels

## P0 — Emergency

Immediate response required.

Examples:

- active security incident;
- financial loss;
- production outage;
- data exposure;
- uncontrolled automation.

## P1 — Critical

Directly blocks a major milestone, deployment, financial control, or high-value project.

## P2 — Important

Meaningful work that should be completed soon.

## P3 — Normal

Useful work that can be scheduled around higher priorities.

## P4 — Backlog

Approved but not currently active.

## P5 — Incubated

Idea or possibility not yet ready for commitment.

---

# 17. Priority Assignment Criteria

Priority should consider:

- risk;
- strategic importance;
- financial impact;
- customer impact;
- dependency;
- urgency;
- cost of delay;
- readiness;
- reversibility;
- owner commitment.

Priority should not be based mainly on:

- task age;
- who speaks loudest;
- visual attractiveness;
- ease;
- recent discussion;
- Agent preference.

---

# 18. Priority Change

Priority may change when:

- risk changes;
- a dependency becomes available;
- project strategy changes;
- new evidence appears;
- cost of delay increases;
- another task becomes unnecessary;
- an incident occurs.

Material priority changes should record:

- previous priority;
- new priority;
- reason;
- authority;
- affected tasks.

---

# 19. One Owner Rule

Each task must have one directly responsible owner.

Other people or Agents may contribute, but only one owner is accountable for:

- status;
- next action;
- blocker reporting;
- output;
- evidence;
- handoff.

Shared ownership often creates hidden non-ownership.

---

# 20. Owner Assignment

A task owner may be:

- Amo;
- Chief Executive Agent;
- Project Manager;
- specialist Agent;
- Codex;
- a named team member;
- contractor;
- approved automation.

A Skill is normally not the owner.

A Skill performs a procedure under the responsibility of a human or Agent.

---

# 21. Reviewer Assignment

The reviewer should be independent enough to identify mistakes.

Possible reviewers:

- Project Manager;
- Internal Auditor;
- another Agent;
- Codex review process;
- human specialist;
- Owner;
- automated test suite.

High-risk work should not rely only on self-review.

---

# 22. Due Dates and Review Points

A due date should be used only when:

- a real deadline exists;
- another task depends on it;
- a customer commitment exists;
- delay creates cost or risk;
- a scheduled event requires it.

Do not invent artificial deadlines merely to make tasks appear controlled.

When no exact deadline exists, use:

- review date;
- dependency trigger;
- milestone;
- relative sequence.

Examples:

- after verified development-environment setup;
- before production migration;
- after repository recovery;
- before customer beta;
- at next weekly review.

---

# 23. Deadline Authority

Only authorized roles may create external commitments or major delivery dates.

Agents may recommend timelines but should not promise:

- customer delivery;
- public release;
- payment dates;
- contractual completion;
- partner commitments;

without authority.

---

# 24. Dependencies

Dependencies may include:

- another task;
- decision;
- access;
- file;
- repository;
- database;
- person;
- provider;
- budget;
- delivery;
- approval;
- event.

Each dependency should define:

- what is required;
- who owns it;
- current status;
- expected trigger;
- effect if delayed;
- available workaround.

---

# 25. Dependency Types

## Hard Dependency

The task cannot proceed safely without it.

## Soft Dependency

The task can proceed partially or with assumptions.

## External Dependency

Controlled by another person, company, provider, or event.

## Decision Dependency

Requires approval or strategic choice.

## Technical Dependency

Requires code, data, infrastructure, or access.

## Financial Dependency

Requires budget or available capital.

---

# 26. Blocked Tasks

A blocked task must include:

- exact blocker;
- blocker type;
- affected output;
- date blocked;
- attempted solutions;
- responsible resolver;
- escalation path;
- next review trigger;
- workaround if one exists.

A blocked task must not remain marked In Progress.

---

# 27. Waiting Versus Blocked

Use `Waiting` when:

- a known external event is expected;
- no active resolution is currently required;
- the task can resume automatically or at a clear trigger.

Use `Blocked` when:

- a problem needs active resolution;
- authority, access, information, or technical work is missing;
- progress cannot continue.

Example:

Waiting:

> Approved hardware delivery is pending.

Blocked:

> Repository recovery cannot begin because GitHub access credentials are unavailable.

---

# 28. False Blockers

Before marking a task Blocked, check:

- whether the answer already exists;
- whether a safe assumption is possible;
- whether scope can be reduced;
- whether another tool can continue;
- whether a reversible partial result can be produced;
- whether clarification is actually necessary.

False blockers should be challenged.

---

# 29. Subtasks and Checklists

Use subtasks when separate pieces require:

- ownership;
- status;
- review;
- dependency tracking.

Use checklist items when the steps:

- belong to one owner;
- do not need separate reporting;
- are part of one completion condition.

Avoid creating hundreds of tiny tasks that produce more management work than execution value.

---

# 30. Task Splitting

Split a task when:

- it has several unrelated outputs;
- several owners are required;
- different review types apply;
- one part can complete independently;
- scope exceeds one clear completion condition;
- it repeatedly carries over.

Example:

Instead of:

> Finish deployment and documentation.

Create:

- Configure production deployment;
- Verify production workflows;
- Create owner operations guide;
- Create recovery guide.

---

# 31. Task Merging

Merge tasks when:

- they produce the same outcome;
- they duplicate effort;
- one cannot be meaningfully completed without the other;
- tracking them separately creates noise.

The merged task should preserve:

- source tasks;
- useful context;
- decisions;
- evidence;
- owners;
- dependency history.

---

# 32. Duplicate Task Prevention

Before creating a task, check:

- active tasks;
- backlog;
- project files;
- previous completed tasks;
- Agent and Skill registries;
- current incidents.

When a duplicate is found:

- update the existing task;
- merge them;
- link related tasks;
- cancel or supersede the duplicate.

---

# 33. Task Scope Changes

When scope changes:

- identify added, removed, or modified requirements;
- explain reason;
- assess cost, risk, timeline, and dependencies;
- receive approval where required;
- update completion condition;
- update related project documents;
- preserve the prior scope history.

No one may silently reduce required scope to make a task appear complete.

---

# 34. Evidence Requirements

Evidence should match the task type.

## Code Tasks

- commit;
- changed files;
- test results;
- build results;
- screenshots or logs where useful.

## Design Tasks

- editable source;
- exports;
- responsive states;
- review notes;
- approval.

## Financial Tasks

- source records;
- calculations;
- reconciliation;
- reviewer confirmation.

## Research Tasks

- sources;
- findings;
- assumptions;
- confidence;
- recommendation.

## Backup Tasks

- archive;
- verification;
- checksum;
- restoration test;
- register entry.

## Communication Tasks

- approved message;
- recipient;
- send status;
- delivery or response evidence where relevant.

---

# 35. Task Comments and Updates

Task updates should contain new operational value.

Useful updates include:

- finding;
- completed step;
- blocker;
- decision;
- evidence;
- changed next action;
- risk.

Avoid updates such as:

- working on it;
- almost done;
- still checking;
- no update;

unless the context genuinely requires them.

---

# 36. Carryover

A task carries over when it remains active into another session or day.

Carryover should record:

- current status;
- completed portion;
- remaining work;
- blocker;
- next action;
- changed priority if any.

Repeated carryover is a warning.

---

# 37. Carryover Threshold

After repeated carryover, review whether the task should be:

- split;
- delegated;
- reduced;
- escalated;
- deferred;
- cancelled;
- re-prioritized.

Recommended default:

- after three meaningful carryovers, require review.

This is a default, not an automatic punishment.

---

# 38. Deferred Tasks

A deferred task must include:

- reason;
- future trigger;
- owner or unassigned status;
- priority;
- review point;
- preserved context.

Examples:

- begin after verified development-environment setup;
- review after first customer validation;
- resume when budget exceeds threshold;
- reconsider after Atlas deployment.

---

# 39. Cancellation

A task may be cancelled when:

- value disappears;
- assumptions prove false;
- another task replaces it;
- project direction changes;
- risk exceeds value;
- output already exists;
- project closes.

Cancellation should record:

- reason;
- authority;
- impact;
- preserved work;
- replacement task if any.

---

# 40. Superseded Tasks

Use `Superseded` when a newer task or requirement replaces the old one.

The task should link to:

- replacement task;
- replacement decision;
- effective date;
- relevant migration notes.

Superseded tasks remain preserved for history.

---

# 41. Recurring Tasks

Recurring tasks may be used for:

- backups;
- reviews;
- reporting;
- access checks;
- reconciliation;
- maintenance;
- monitoring.

Every recurring task should define:

- cadence;
- owner;
- trigger;
- output;
- failure alert;
- completion evidence;
- stop condition.

Recurring tasks should not continue indefinitely without periodic value review.

---

# 42. Automated Tasks

Automated tasks must define:

- trigger;
- system owner;
- action;
- data access;
- expected output;
- logging;
- failure behavior;
- retry rules;
- duplicate prevention;
- pause control;
- review cadence.

Automation status should not be assumed from configuration alone.

---

# 43. Task Budget

Where a task may spend money, record:

- approved maximum;
- funding source;
- expected cost;
- actual cost;
- approver;
- stop threshold.

A task may not exceed budget because it is nearly finished.

---

# 44. Task Risk

High-risk tasks should declare relevant risk categories:

- Financial;
- Security;
- Privacy;
- Legal;
- Production;
- Customer;
- Reputation;
- Data Integrity;
- Continuity;
- Scope.

High-risk tasks may require:

- independent review;
- backup;
- rollback plan;
- stronger approval;
- restricted access.

---

# 45. Task Escalation

Escalate when:

- task remains blocked beyond its threshold;
- cost exceeds approval;
- scope changes materially;
- risk increases;
- authority is insufficient;
- repeated review failure occurs;
- a dependency threatens a major milestone;
- the task affects money, security, privacy, or production unexpectedly.

Escalation should include:

- issue;
- evidence;
- impact;
- options;
- recommendation;
- decision required.

---

# 46. Task Handoff

A handoff should include:

- task ID;
- purpose;
- current status;
- completed work;
- remaining work;
- evidence;
- source files;
- blockers;
- risks;
- decisions;
- next action;
- new owner.

The receiving owner should not need to rediscover the task.

---

# 47. Personal Task Versus Organizational Task

## Personal Task

Directly owned by Amo and may involve:

- personal decisions;
- purchases;
- private communication;
- individual research.

## Organizational Task

Belongs to a project, Agent, team, or system.

Organizational tasks should normally have stronger documentation and source-of-truth requirements.

---

# 48. Owner Action Queue

Tasks requiring Amo should be separated into a clear queue.

Possible categories:

- Approval;
- Decision;
- Access;
- Financial action;
- Creative direction;
- External relationship;
- Final review.

The Owner Action Queue should avoid including work that another authorized component can perform.

---

# 49. Agent Task Queue

Each Agent should have:

- mission-aligned tasks;
- clear priorities;
- WIP limit;
- review requirements;
- cost visibility;
- blocked-task escalation.

Agents should not independently create large hidden backlogs.

---

# 50. Codex Task Requirements

Substantial Codex tasks should include:

- repository;
- branch or working state;
- project context;
- exact objective;
- affected area;
- constraints;
- files not to modify;
- required tests;
- evidence;
- Definition of Done;
- handoff expectations.

A reusable `08-templates/CODEX_TASK_TEMPLATE.md` should standardize this.

---

# 51. Task Dashboard

A central task dashboard should show:

- task ID;
- title;
- project;
- owner;
- priority;
- status;
- blocker;
- next action;
- review point;
- updated date.

Recommended views:

## Owner View

Only:

- decisions;
- approvals;
- critical blockers;
- high-priority progress;
- risks.

## Project Manager View

- all active project tasks;
- dependencies;
- workload;
- review queue;
- blocked tasks.

## Agent View

- assigned tasks;
- tools;
- deadlines or triggers;
- completion conditions.

## Auditor View

- stale tasks;
- unsupported completion;
- repeated carryover;
- missing evidence;
- high-risk tasks.

---

# 52. Stale Task Rules

A task may be stale when:

- no meaningful update exists;
- next action is unclear;
- owner is inactive;
- deadline passed;
- blocker is not reviewed;
- project status changed.

Stale-task thresholds should depend on priority.

Suggested defaults:

- P0: minutes or hours;
- P1: same day;
- P2: several days;
- P3: weekly review;
- P4–P5: periodic backlog review.

---

# 53. Stale Task Actions

When a task becomes stale:

1. verify status;
2. contact or inspect owner;
3. identify blocker;
4. update next action;
5. reassign if needed;
6. defer, cancel, or escalate;
7. correct dashboards.

Stale tasks should not remain active indefinitely.

---

# 54. Task Review Metrics

Useful metrics include:

- task cycle time;
- review failure rate;
- carryover count;
- blocked-task age;
- completion rate;
- rework rate;
- tasks per project;
- Owner decisions required;
- cost;
- automation rate;
- percentage with evidence;
- percentage aligned to active milestones.

More completed tasks do not necessarily mean more project value.

---

# 55. Task Quality Audit

The Internal Auditor may check whether:

- tasks have owners;
- priorities are justified;
- statuses are accurate;
- blockers are visible;
- completion has evidence;
- high-risk work was independently reviewed;
- outdated tasks remain active;
- duplicate tasks exist;
- lower-value work is consuming capacity.

---

# 56. Task Creation Authority

Tasks may be created by:

- Owner;
- Chief Executive Agent;
- Project Manager;
- authorized specialist Agent;
- team member within scope;
- approved automation.

Creating a task does not automatically approve:

- budget;
- access;
- priority;
- scope change;
- external commitment.

---

# 57. Task Deletion

Tasks should rarely be permanently deleted.

Prefer:

- Cancelled;
- Superseded;
- Archived.

Permanent deletion may be appropriate for:

- accidental duplicates;
- test records;
- sensitive information entered incorrectly.

Deletion should follow Data Authority and Source of Truth policies.

---

# 58. Task Records and Source of Truth

The authoritative task system should eventually be recorded in:

- a structured database;
- project-management system;
- or controlled repository files.

Chats may create or discuss tasks, but important tasks must be promoted to the official task system.

---

# 59. Minimum Task Template

```text
Task ID:
Title:
Project:
Objective or milestone:
Purpose:
Owner:
Contributors:
Priority:
Status:
Inputs:
Output:
Completion condition:
Reviewer:
Dependencies:
Risk:
Next action:
Created:
Updated:
Review or due point:
```

---

# 60. Compact Task Template

For low-risk work:

```text
Task:
Owner:
Priority:
Status:
Next action:
Done when:
```

Use the full template when complexity or risk justifies it.

---

# 61. Task Management Skill

A shared Skill should eventually be created:

`manage-task-lifecycle`

It should:

1. classify incoming work;
2. detect duplicates;
3. create a task ID;
4. assign mandatory fields;
5. evaluate readiness;
6. track status;
7. classify blockers;
8. route review;
9. validate completion evidence;
10. update sources of truth;
11. close, defer, cancel, or archive.

---

# 62. Task Manager Agent

A future Task Operations Agent may:

- maintain task records;
- detect stale work;
- identify duplicate tasks;
- enforce WIP limits;
- classify blockers;
- route reviews;
- prepare Owner Action Queue;
- generate daily and weekly task summaries.

It may not:

- change strategic priorities without authority;
- approve its own high-risk work;
- create artificial deadlines;
- hide cancelled or failed work;
- overload the Owner with low-value tasks.

---

# 63. Task Policy Failure Conditions

This policy has failed when:

- work exists without ownership;
- statuses are inaccurate;
- completed tasks lack evidence;
- blocked tasks remain hidden;
- tasks duplicate each other;
- the Owner becomes the default executor for routine work;
- low-priority tasks dominate capacity;
- carryover continues without review;
- important work remains only in chat;
- project milestones do not advance despite high task volume.

Repeated failure should trigger changes to:

- task design;
- Project Manager behavior;
- Agent responsibilities;
- dashboards;
- Skills;
- automation;
- work-in-progress limits.

---

# 64. Final Task Rule

Amo OS should use tasks to convert strategy into controlled execution—not to create administrative noise.

The final principle is:

> Every task must move a real objective forward, remain visible while active, prove its result, and disappear from active attention when its value ends.
