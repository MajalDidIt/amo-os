# AMO OS — MANAGE TASK LIFECYCLE SKILL SPECIFICATION

Version: 0.3
Skill ID: SKL-OPS-002  
Owner: Amo  
Maintainer: Chief Executive Agent, after approval  
Primary Reviewer: Internal Systems Auditor  
Skill Type: Task Operations and Governance Skill  
Criticality: Tier 1 — Delivery Critical  
Supported Scope: Amo OS organization and approved projects  
Primary Language: English  
Specification Status: Active Draft  
Proposed Registry Status: Implemented
Initial Use Mode: Local / Manual / Restricted; preview by default and explicit apply only
Last Updated: 2026-08-16
Next Review: Owner review before merge or Phase 5D
Authoritative File: `10-skills/manage-task-lifecycle/SKILL_SPEC.md`

# 1. Purpose

This Skill manages the full lifecycle of a task from creation to closure.

It exists to answer:

- Is this work important enough to become a task?
- Does the task have one clear outcome?
- Who owns it?
- What project or organizational objective does it support?
- What is its real current status?
- Is it actionable or blocked?
- What is the exact next action?
- What does completion require?
- Which evidence is required?
- Is the task waiting for an Owner action, external event, response, delivery, or dependency?
- Has the task become stale, duplicated, or irrelevant?
- Can the task truthfully be marked complete?
- Should it be deferred, cancelled, archived, or replaced?

The purpose is to prevent:

- vague tasks;
- tasks without owners;
- work remaining indefinitely In Progress;
- blocked work appearing active;
- duplicate tasks;
- completion without evidence;
- hidden scope expansion;
- Owner overload;
- task lists that record activity but not outcomes;
- unfinished work disappearing between sessions.

---

# 2. Core Task-Lifecycle Principle

A task is a controlled commitment to produce one defined outcome.

A valid task should always have:

- one Task ID;
- one primary owner;
- one outcome;
- one current status;
- one next action;
- one completion condition;
- visible dependencies;
- required evidence;
- an appropriate priority.

The final principle is:

> No task should exist without a reason, move without an owner, remain active without a next action, or close without evidence.

---

# 3. Current Implementation Truth

As of 2026-08-16:

- this Skill is technically implemented in the existing local runtime;
- controlled Task Register updates require explicit apply and the reviewed preview hash;
- no scheduled stale-task review is active;
- no external task system is connected;
- no persistent memory is approved;
- no automated notifications exist;
- deterministic unit, safety, CLI, preview, apply, concurrency, write-failure, and rollback tests have executed;
- no performance data exist;
- the Skill must not be described as Active.
- the Task Management Policy is the sole authority for lifecycle vocabulary and transitions.

Current truthful status:

> Implemented — Local / Manual / Restricted. Preview is the default; only an explicit apply may write the canonical Task Register.

---

# 4. Skill Identity

```text id="task-lifecycle-identity"
SKILL NAME:
manage-task-lifecycle

SKILL ID:
SKL-OPS-002

SPECIFICATION VERSION:
0.2

SKILL TYPE:
Task Operations and Governance Skill

CRITICALITY:
Tier 1 — Delivery Critical

OWNER:
Amo

MAINTAINER:
Chief Executive Agent, after approval

PRIMARY REVIEWER:
Internal Systems Auditor

CURRENT STATUS:
Implemented

INITIAL USE MODE:
Local / Manual / Restricted; Preview by default; Explicit Apply only
```

---

# 5. Skill Summary

```text id="task-lifecycle-summary"
manage-task-lifecycle standardizes how Amo OS tasks are created,
prioritized, assigned, activated, blocked, reviewed, completed, reopened,
cancelled, and archived.

It should run whenever a meaningful task is created or its state changes.

It produces a validated task record, a recommended status, one next action,
and an evidence requirement.

It is complete when the task record accurately reflects reality and can be
understood without searching old conversations.
```

---

# 6. Why This Skill Is Needed

Amo OS contains:

- organizational work;
- project work;
- recovery work;
- implementation work;
- decisions;
- risks;
- incidents;
- future Agent and Skill work.

Without a standard task lifecycle:

- work may be described differently across projects;
- blocked tasks may stay In Progress;
- several people may believe they own the same task;
- no one may know what to do next;
- completed work may have no evidence;
- tasks may expand without approval;
- Amo may receive routine tasks that should belong to others;
- old tasks may remain visible forever;
- new tasks may duplicate existing work.

This Skill creates one consistent operational language.

---

# 7. Why a Skill Is Appropriate

This should be a Skill rather than a separate Agent because:

- task-state handling follows a repeatable procedure;
- inputs and outputs can be defined;
- several approved Agents and humans may reuse it;
- it has clear decision points;
- it can be tested through scenarios;
- it does not require independent organizational authority.

The Chief Executive Agent may use this Skill, but the Skill itself cannot set final organizational priority.

---

# 8. Procedure Boundary

```text id="task-procedure-boundary"
BEGINS:

When a task is proposed, reviewed, assigned, started, blocked, completed,
reopened, cancelled, or archived.

ENDS:

When the task has a valid current record containing an outcome, owner,
status, priority, next action, completion condition, evidence requirement,
and any blocker or dependency.

DOES NOT INCLUDE:

- performing the task;
- approving material project scope;
- spending money;
- assigning unauthorized people or Agents;
- closing incidents;
- changing financial records;
- deploying code;
- creating external commitments;
- changing Owner authority.
```

---

# 9. Users and Invokers

| User or Invoker | Purpose | Initial Permission |
|---|---|---|
| Amo | Create, approve, review, or close tasks | Full human authority |
| Chief Executive Agent | Prepare and review task drafts | Draft only |
| Project Manager Agent | Manage project tasks | Future project-scoped authority |
| Internal Systems Auditor | Audit task evidence and status | Read and review |
| Human Project Manager | Create and maintain approved tasks | According to role |
| Codex | Execute a defined technical task | No lifecycle authority by default |
| Specialist Agent | Work on assigned tasks | May recommend status updates |

---

# 10. Supported Task Classes

The Skill may manage:

- organizational tasks;
- project tasks;
- repository-recovery tasks;
- implementation tasks;
- documentation tasks;
- audit tasks;
- backup and restore tasks;
- decision-preparation tasks;
- incident follow-up tasks;
- financial-review tasks;
- handoff tasks;
- Agent and Skill-development tasks.

Incident response actions may use this Skill, but incident status remains governed by the Incident process.

---

# 11. Unsupported Uses

The Skill should not be used to:

- replace the Decision Log;
- replace the Risk Register;
- replace the Incident Register;
- create tasks for every tiny action;
- hide ongoing operations inside one endless task;
- assign tasks to people without authority;
- mark financial or security work complete without specialist review;
- treat ideas as committed work automatically;
- close an entire project through one ordinary task.

---

# 12. Task Identity

Every meaningful task should have:

```text id="task-identity"
TASK ID:
TASK TITLE:
PROJECT OR DOMAIN:
TASK TYPE:
PRIORITY:
IMPACT:
OWNER:
REQUESTED BY:
REVIEWER:
STATUS:
CREATED:
LAST UPDATED:
TARGET OR TRIGGER:
RELATED MILESTONE:
RELATED DECISION:
RELATED CHANGE:
RELATED RISK:
RELATED INCIDENT:
RELATED BACKUP:
```

Recommended Task ID format:

```text id="task-id-format"
TSK-<DOMAIN>-<YEAR>-<NUMBER>
```

Examples:

```text id="task-id-examples"
TSK-ORG-2026-002
TSK-ATLAS-2026-001
TSK-CARWASH-2026-003
TSK-TARANE-2026-004
TSK-DEV-2026-005
```

---

# 13. Task Types

Use one primary task type.

## Define

Clarify purpose, scope, workflow, or requirements.

## Inspect

Read and report without material change.

## Plan

Prepare an approved implementation or operating plan.

## Build

Create a new artifact, feature, system, or workflow.

## Fix

Correct a confirmed problem.

## Recover

Preserve or restore source, data, accounts, or continuity.

## Migrate

Move data, provider, architecture, or ownership.

## Test

Verify behavior or acceptance criteria.

## Audit

Independently review evidence or control.

## Operate

Perform an approved recurring operational outcome.

## Document

Create or update authoritative documentation.

## Decide

Prepare or complete a material decision process.

## Close

Perform controlled project, provider, or obligation closure.

---

# 14. Task Impact

## C1 — Critical

May affect:

- real money;
- critical source;
- production;
- private data;
- authentication;
- permissions;
- Owner control;
- incident recovery.

## C2 — Major

Meaningful effect across users, workflows, or project milestones.

## C3 — Moderate

Contained feature, workflow, or document outcome.

## C4 — Minor

Low-risk, reversible, and limited.

Impact affects:

- review;
- evidence;
- approvals;
- backup;
- escalation;
- closure.

---

# 15. Task Priority

## P0 — Immediate

Active harm or emergency.

## P1 — Primary

Highest current operational priority.

## P2 — Important

Should proceed after P1 or when dependencies allow.

## P3 — Normal

Valuable but not urgent.

## P4 — Deferred

Preserved but not active.

Only a very small number of tasks should be P0 or P1.

---

# 16. Priority Standard

Priority should consider:

- active harm;
- organizational objective;
- project priority;
- dependency relief;
- financial impact;
- source or ownership risk;
- time to usable outcome;
- deadline;
- reversibility;
- current capacity.

Priority should not be based only on:

- newest request;
- personal excitement;
- ease for Codex;
- visual appeal;
- document size;
- loudness of requester;
- age alone.

---

# 17. Task Statuses

`05-operations/TASK_MANAGEMENT_POLICY.md` is the sole authority for lifecycle
status vocabulary, meanings, and transitions. This Skill implements that Policy
and does not create aliases or additional lifecycle states.

| Status | Policy meaning |
|---|---|
| Proposed | The task has been identified but not yet approved or prioritized. |
| Evaluating | The task is being assessed for value, scope, cost, risk, or duplication. |
| Ready | The task is approved and has enough context to begin. |
| Scheduled | The task has an intended execution or review period. |
| In Progress | The owner is actively executing it. |
| Waiting | The task is paused for an expected external event, response, delivery, or dependency. |
| Blocked | Work cannot continue because of a specific unresolved issue. |
| Review Ready | Execution is finished and evidence is available. |
| Changes Required | Review identified required corrections. |
| Approved | The output passed review but has not yet completed all recording or handoff requirements. |
| Completed | The output passed review and all required sources, evidence, and handoffs are updated. |
| Deferred | The task remains valid but is intentionally postponed. |
| Cancelled | The task is intentionally stopped and will not be completed. |
| Superseded | Another task, decision, or requirement replaced it. |
| Archived | The task is preserved for history but is no longer active. |

---

# 18. Status Truth Rule

Status must describe reality. A task with no active owner must not be `In
Progress`; a task without evidence must not be `Completed`; and a task that is
intentionally postponed must not remain `Ready`. Record waiting reason or party
in task details, not as a competing status.

---

# 19. Valid Status Transitions

The Policy transition model is:

```text id="normal-task-flow"
Proposed
→ Evaluating
→ Ready
→ Scheduled
→ In Progress
→ Review Ready
→ Approved
→ Completed
```

Permitted alternate paths are:

```text id="alternate-task-flow"
In Progress → Blocked
In Progress → Waiting
Review Ready → Changes Required
Changes Required → In Progress
Ready → Deferred
Any active status → Cancelled
Any active status → Superseded
Completed → Archived
```

A task must not jump directly from `Proposed` to `Completed` without evidence
and review.

---

# 20. Invalid Status Transitions

Reject any transition outside the Policy model. In particular, reject direct
`Proposed` to `Completed`, `Blocked` to `Completed` without resolution evidence,
and `In Progress` without owner, immediate next action, required access, and
work-in-progress capacity.

---

# 21. Trigger

Run the Skill when:

- a new task is proposed;
- task priority changes;
- owner changes;
- work begins;
- a blocker appears;
- a blocker clears;
- work is submitted for review;
- evidence arrives;
- the task is claimed complete;
- the task becomes stale;
- scope changes;
- the task is cancelled, superseded, or reopened;
- a session ends with task progress;
- a milestone review occurs.

---

# 22. Non-Triggers

The Skill should not run for:

- casual notes;
- ideas not intended for execution;
- every small implementation sub-step;
- status that has not materially changed;
- repeated reporting with no new evidence;
- tasks already governed by a more specific active incident procedure unless only follow-up tracking is needed.

---

# 23. Preconditions

| Precondition | Required | Verification |
|---|---:|---|
| Work need exists | Yes | Request, decision, risk, or milestone |
| Project or domain identified | Yes | Current source |
| Owner authority known | Yes | Role or assignment |
| Outcome can be stated | Required before Ready | Task record |
| Duplicate check performed | Yes | Task Register search |
| Dependencies reviewed | Yes | Project and task sources |
| Priority basis available | Yes | Portfolio or project context |
| Completion evidence can be defined | Required before Ready | Task design |

---

# 24. Required Inputs

| Input | Required | Source |
|---|---:|---|
| Proposed work | Yes | User, Agent, project, incident, or decision |
| Project or domain | Yes | Current source |
| Desired outcome | Yes before Ready | Task description |
| Owner | Yes before In Progress | Approved assignment |
| Priority | Yes | Portfolio or project context |
| Dependencies | Yes where relevant | Task and project sources |
| Completion condition | Yes before Ready | Defined outcome |
| Evidence requirement | Yes before Ready | Definition of Done |
| Related milestone | Recommended | Project Current State |
| Related risk or incident | When applicable | Registers |
| Existing duplicate tasks | Yes | Task Register |

---

# 25. Input Authority Order

Use:

1. Amo’s current explicit instruction;
2. active incident and override requirements;
3. approved project priority and milestone;
4. approved Decision or Change;
5. Task Register;
6. project Current State;
7. authoritative project definition;
8. risk and assumption records;
9. recent handoff;
10. conversation context;
11. memory.

---

# 26. Duplicate Task Check

Before creating a task, compare:

- outcome;
- project;
- owner;
- dependency;
- affected system;
- completion condition;
- current status.

Possible actions:

- use existing task;
- update existing task;
- merge tasks;
- create child task;
- create a new separate task;
- reject duplicate.

Do not create a new task only because the wording differs.

---

# 27. Task Creation Standard

A task may be created when:

- the outcome matters;
- work requires tracking;
- ownership matters;
- more than one session may be involved;
- evidence or review matters;
- dependency or priority matters;
- forgetting the work would create cost or risk.

A task should not be created for every trivial action.

---

# 28. Task Title Standard

Good titles begin with an outcome-oriented verb.

Examples:

- Package Amo OS Foundation v1;
- Recover Atlas Repository;
- Verify Foundation Backup;
- Define Tarane Private Image Architecture;
- Reconcile Carwash Export Totals;
- Audit Chief Executive Agent Pilot.

Avoid:

- Atlas;
- Work on app;
- Fix stuff;
- Continue;
- Important task;
- Improvements.

---

# 29. Outcome Statement

Use:

> Produce [specific result] so that [user, system, or project value].

Example:

> Produce a complete Owner-controlled Atlas repository recovery package so that Amo can independently clone, inspect, and continue the project.

The outcome should not merely describe activity.

---

# 30. Scope

Each task should define:

```text id="task-scope"
IN SCOPE:
- ...

OUT OF SCOPE:
- ...

PRESERVE:
- ...
```

Scope should be proportionate to task impact.

---

# 31. Owner

Every active task must have one primary owner.

The owner is responsible for:

- moving the task;
- preserving evidence;
- reporting blockers;
- maintaining the next action;
- submitting for review.

Several contributors may exist, but ownership should not be ambiguous.

---

# 32. Reviewer

Assign a reviewer when:

- impact is C1 or C2;
- money is involved;
- permissions change;
- private data are affected;
- production changes;
- repository ownership changes;
- backup or recovery is claimed;
- Agent or Skill activation is involved;
- the implementer should not self-approve.

---

# 33. Next Action

Every nonterminal task should contain a specific next action, including tasks
that are `Proposed`, `Evaluating`, `Ready`, `Scheduled`, `In Progress`,
`Waiting`, `Blocked`, `Review Ready`, `Changes Required`, `Approved`, or
`Deferred`.

Examples:

- inspect Git state;
- request Amo approval;
- run the migration test;
- compare export totals;
- verify backup archive;
- review pull request;
- contact provider through approved channel;
- update Current State.

The next action must be specific enough to begin.

---

# 34. Next Action Owner

The next action may belong to:

- task owner;
- Amo;
- reviewer;
- external provider;
- another Agent;
- another task owner.

The task should name the responsible party.

---

# 35. Completion Condition

A valid completion condition should define:

- outcome;
- test or review;
- evidence;
- source update;
- user or system result.

Weak:

> App is improved.

Strong:

> The export includes summary and detail sheets, totals reconcile to the approved ledger, mobile and print layouts are verified, tests pass, and the accountant review is recorded.

---

# 36. Evidence Requirement

Possible evidence:

- file;
- repository commit;
- pull request;
- test output;
- screenshot;
- reconciliation;
- backup archive;
- restore test;
- provider confirmation;
- approval;
- updated register;
- user acceptance result.

The evidence must match the impact.

---

# 37. Definition of Ready

A task is Ready when:

1. Task ID exists.
2. Project or domain is clear.
3. Outcome is clear.
4. Scope is bounded.
5. Owner is assigned.
6. Priority is justified.
7. Dependencies are identified.
8. Next action exists.
9. Completion condition exists.
10. Evidence requirement exists.
11. Authority is sufficient.
12. No unresolved critical assumption prevents safe work.

---

# 38. Definition of In Progress

A task is In Progress only when:

- an owner is actively working;
- the next action is current;
- required access exists;
- work is not blocked;
- status was recently confirmed;
- current effort supports the task outcome.

A task should not remain In Progress merely because it is important.

---

# 39. Definition of Blocked

A task is Blocked when a dependency prevents meaningful progress.

The record must contain:

```text id="blocked-task-record"
BLOCKER:
BLOCKER TYPE:
BLOCKER OWNER:
IMPACT:
ACTION REQUIRED:
ESCALATION TRIGGER:
DATE BLOCKED:
```

Blocker types:

- access;
- decision;
- technical;
- financial;
- external;
- data;
- legal or policy;
- dependency;
- capacity.

---

# 40. Waiting

Use `Waiting` when Amo, an external party, a dependency, a response, delivery,
or other expected event must occur before progress can continue. Record the
party or dependency, request or action needed, date, expected response,
follow-up trigger, fallback, and impact. Routine review should not become
`Waiting` when delegated authority exists.

---

# 41. Review Ready

Use `Review Ready` only when required output exists, the completion condition
is believed satisfied, tests or checks were performed, evidence is attached,
known limitations are stated, sources are saved, no critical failure is hidden,
and the reviewer has enough context. `Review Ready` is not `Completed`.

---

# 42. Approved

Use `Approved` only after the output passes review but before all required
recording or handoff requirements are complete.

---

# 43. Completed

A task reaches `Completed` only when review passes, required corrections are
finished, evidence is preserved, authoritative sources are updated, affected
tasks or roles are informed, decisions are recorded, important lessons are
captured, temporary access or files are cleaned up when appropriate, and no
critical unresolved condition remains within scope. Separate follow-up work
must have its own Task ID and must not hide unfinished original scope.

---

# 44. Deferred

Use `Deferred` only when a valid task is intentionally postponed. Record the
reason, resume trigger, and review point. Use `Waiting` or `Blocked` instead
when an external event or unresolved issue controls progress.

---

# 45. Unsuccessful Work

An unsuccessful attempt must preserve what was attempted, evidence, cause,
impact, preserved work, and next decision. It is not a lifecycle status.
Select the truthful Policy status: `Changes Required` for required correction,
`Blocked` for an unresolved condition, `Cancelled` when work stops, or
`Superseded` when replacement work takes over.

---

# 46. Cancelled

Use Cancelled when:

- the outcome is no longer needed;
- project direction changed;
- value no longer justifies work;
- a risk makes continuation unacceptable;
- Amo cancels the work.

Record the reason and treatment of partial work.

---

# 47. Superseded

Use when another task replaces the current task.

Record:

- replacement Task ID;
- reason;
- transferred evidence;
- transferred owner;
- remaining obligations.

---

# 48. Reassessment After Closure

The Policy does not define a generic reopen transition. When new evidence,
regression, or a changed requirement requires renewed work, preserve the prior
record and use the normal Policy flow for the new or corrected task state. Seek
Owner review where correcting a closure record is material.

---

# 49. Archiving

Only `Completed` tasks may move to `Archived` under the Policy transition
model. Archive preserves history and does not erase evidence.

---

# 51. Stale Task Detection

A task may be stale when:

- no update exists for the expected period;
- next action is outdated;
- owner is unavailable;
- blocker has no follow-up;
- task priority no longer matches project priority;
- project milestone changed;
- evidence links are broken;
- task has remained In Progress without activity.

---

# 52. Suggested Staleness Thresholds

Initial guidance:

## P0

Review continuously during incident response.

## P1

Review at least every active workday or session.

## P2

Review weekly.

## P3

Review monthly.

## P4

Review during portfolio or project planning.

These are review thresholds, not automatic failure rules.

---

# 53. Stale Task Actions

Possible actions:

- confirm current state;
- update next action;
- change owner;
- move to Blocked;
- move to Waiting;
- reduce priority;
- pause;
- cancel;
- supersede;
- archive;
- escalate.

Do not simply update Last Updated without real review.

---

# 54. Scope Expansion Detection

Scope expansion may exist when:

- new deliverables appear;
- another project is affected;
- new provider or cost is introduced;
- new user role is added;
- data or permissions change;
- first-release exclusions are removed;
- completion condition grows materially.

Material scope expansion should create:

- Change ID;
- decision or approval;
- updated completion condition;
- possible new task.

---

# 55. Task Splitting

Split a task when:

- several independent outcomes exist;
- different owners are needed;
- different reviewers are needed;
- work spans unrelated systems;
- completion can occur independently;
- one part is blocked while another is actionable;
- the task cannot be understood concisely.

Parent task may represent a milestone outcome.

---

# 56. Task Merging

Merge tasks when:

- outcomes are materially the same;
- they affect the same system and scope;
- separate tracking creates confusion;
- one is clearly a duplicate.

Preserve original Task IDs in history.

---

# 57. Parent and Child Tasks

Use parent-child structure when:

- one milestone contains several necessary outcomes;
- the parent should close only when all required children close;
- work needs separate owners.

Example:

```text id="task-hierarchy-example"
PARENT:
TSK-ORG-2026-002 — Package Amo OS Foundation v1

CHILDREN:
- Export Foundation files
- Verify file inventory
- Create Owner-controlled repository
- Scan for secrets
- Create independent backup
- Perform restore test
```

---

# 58. Dependencies

Every dependency should identify:

| Dependency | Type | Owner | Status | Effect |
|---|---|---|---|---|

Dependency types:

- predecessor task;
- access;
- approval;
- source;
- data;
- provider;
- financial;
- human capacity;
- tool;
- legal or policy.

---

# 59. Dependency Direction

Record:

- this task depends on;
- tasks depending on this task.

This helps identify high-leverage blockers.

---

# 60. Task Priority Conflict

When two tasks claim the same limited priority:

1. compare organizational objective;
2. compare project priority;
3. compare active harm;
4. compare dependency relief;
5. compare time to value;
6. recommend one primary;
7. move the other to a truthful lower state;
8. escalate material conflict to Amo.

---

# 61. Owner Action Queue Integration

A task enters the Owner Action Queue only when:

- Amo is the next-action owner;
- the action cannot be responsibly delegated;
- delay materially affects progress or risk.

Owner queue entry should include:

```text id="task-owner-action"
TASK ID:
OWNER ACTION:
WHY AMO IS REQUIRED:
RECOMMENDATION:
DEADLINE OR TRIGGER:
CONSEQUENCE OF DELAY:
```

---

# 62. Session Start Integration

The `prepare-session-start-brief` Skill depends on this Skill to determine:

- primary task;
- actionability;
- blocker;
- next action;
- completion condition;
- Owner action;
- status truth.

A poor Task Register will produce a poor Session Start Brief.

---

# 63. Session End Integration

At the end of a work session, update:

- task status;
- completed outcome;
- evidence;
- blocker;
- next action;
- owner;
- Last Updated.

Do not rely only on conversation memory.

---

# 64. Standard Procedure Overview

```text id="task-procedure-overview"
Receive task event
→ identify task or proposed work
→ check duplicate
→ identify project and objective
→ define outcome and scope
→ assess priority and impact
→ identify owner and reviewer
→ define dependencies
→ select truthful status
→ define next action
→ define completion condition and evidence
→ validate authority
→ prepare task record or status update
→ submit for review
```

---

# 65. Procedure — Create Task

## Step 1

Confirm the work deserves tracking.

## Step 2

Search for duplicates.

## Step 3

Assign Task ID.

## Step 4

Define project, type, impact, and priority.

## Step 5

Write outcome.

## Step 6

Define scope and exclusions.

## Step 7

Assign owner and reviewer.

## Step 8

Identify dependencies and blockers.

## Step 9

Define exact next action.

## Step 10

Define completion condition and evidence.

## Step 11

Set a truthful Policy status: Proposed, Evaluating, Ready, Waiting, or Blocked.

## Step 12

Prepare register entry.

---

# 66. Procedure — Start Task

Before moving to In Progress:

- confirm Ready definition;
- confirm owner;
- confirm access;
- confirm no active blocker;
- confirm next action;
- confirm work-in-progress limit;
- record start date.

---

# 67. Procedure — Block Task

When blocked:

1. stop false In Progress status;
2. record blocker;
3. identify blocker owner;
4. identify resolution action;
5. identify escalation trigger;
6. update affected dependent tasks;
7. select another actionable task where appropriate.

---

# 68. Procedure — Submit for Review

Before Review Ready:

- owner self-check complete;
- scope complete;
- evidence attached;
- tests recorded;
- known limitations stated;
- reviewer named;
- next action becomes review.

---

# 69. Procedure — Verify Completion

Before Completed:

1. compare outcome with completion condition;
2. verify evidence;
3. verify tests;
4. verify review;
5. verify source updates;
6. verify no hidden original-scope gap;
7. verify follow-up tasks are separate;
8. record completion authority;
9. update status.

---

# 70. Procedure — Reopen Task

Before reopening:

- identify new evidence or changed condition;
- confirm original closure status;
- record reason;
- define new next action;
- assign owner;
- set appropriate status;
- link incident, risk, or change where relevant.

---

# 71. Output — Full Task Record

```text id="full-task-record"
TASK ID:
TITLE:
PROJECT OR DOMAIN:
TYPE:
IMPACT:
PRIORITY:
STATUS:

OUTCOME:

WHY IT MATTERS:

IN SCOPE:
- ...

OUT OF SCOPE:
- ...

OWNER:
REVIEWER:
REQUESTED BY:

CURRENT NEXT ACTION:
NEXT ACTION OWNER:

DEPENDENCIES:
- ...

BLOCKER:
- ...

COMPLETION CONDITION:
- ...

EVIDENCE REQUIRED:
- ...

KNOWN LIMITATIONS:
- ...

RELATED MILESTONE:
RELATED DECISION:
RELATED CHANGE:
RELATED RISK:
RELATED INCIDENT:
RELATED BACKUP:

CREATED:
STARTED:
LAST UPDATED:
COMPLETED:

STATUS HISTORY:
- ...
```

---

# 72. Output — Compact Task Register Entry

| Task ID | Task | Project | Priority | Owner | Status | Next Action |
|---|---|---|---:|---|---|---|

A separate detail file may contain full scope and evidence.

---

# 73. Output — Task Status Update

```text id="task-status-update"
TASK:
TASK ID:

PREVIOUS STATUS:
NEW STATUS:

WHAT CHANGED:

EVIDENCE:

CURRENT BLOCKER:

NEXT ACTION:

NEXT ACTION OWNER:

REVIEW OR APPROVAL REQUIRED:

LAST UPDATED:
```

---

# 74. Output — Blocker Report

```text id="task-blocker-report"
BLOCKED TASK:
TASK ID:

BLOCKER:

TYPE:

WHY IT PREVENTS PROGRESS:

BLOCKER OWNER:

REQUIRED ACTION:

CONSEQUENCE OF DELAY:

ESCALATION TRIGGER:

ALTERNATIVE ACTIONABLE TASK:
```

---

# 75. Output — Completion Review

```text id="task-completion-review"
TASK:
TASK ID:

CLAIMED OUTCOME:

COMPLETION CONDITION:

EVIDENCE REVIEWED:

TEST RESULTS:

SCOPE GAPS:

KNOWN LIMITATIONS:

SOURCE UPDATES:

REVIEW RESULT:
- Pass
- Pass with separate follow-up Task ID where needed
- More Evidence Required
- Changes Required
- Does not pass — select a truthful Policy status

APPROVER:

NEXT ACTION:
```

---

# 76. Result Statuses for Skill Execution

The Skill execution may return:

- Task Created;
- Task Updated;
- No Change Required;
- Duplicate Found;
- Task Split Recommended;
- Task Merge Recommended;
- Blocked;
- Waiting — Amo action required;
- More Definition Required;
- More Evidence Required;
- Completion Approved;
- Completion Rejected;
- Reopen Recommended;
- Cancellation Recommended.

---

# 77. Validation Checklist

```text id="task-validation-checklist"
[ ] Task ID exists
[ ] Project or domain is clear
[ ] Outcome is specific
[ ] Task is not a duplicate
[ ] Scope is bounded
[ ] Priority is justified
[ ] Owner is assigned
[ ] Status matches reality
[ ] Next action exists
[ ] Next action owner is clear
[ ] Dependencies are visible
[ ] Blocker is visible where applicable
[ ] Completion condition is measurable
[ ] Evidence requirement is appropriate
[ ] Reviewer is assigned where required
[ ] Owner-only action is correctly identified
[ ] Related records are linked
[ ] No planned work is described as complete
```

---

# 78. Completion Condition for Skill Execution

A Skill execution is complete when:

- the task record accurately reflects reality;
- required fields are complete;
- status is valid;
- next action is actionable;
- blocker and dependency state are visible;
- completion evidence is defined or verified;
- the correct review or Owner action is identified.

---

# 79. Failure Behavior

If a valid task state cannot be determined:

- do not guess;
- mark More Definition Required, Blocked, or More Evidence Required;
- identify the missing information;
- preserve the existing task state;
- recommend the smallest validation action;
- avoid automatically closing or cancelling.

---

# 80. Failure Modes

| Failure Mode | Impact | Control |
|---|---|---|
| Creates duplicate task | Confusion | Duplicate check |
| Task has no outcome | Activity without value | Outcome standard |
| Too many P1 tasks | Priority dilution | Priority conflict review |
| Blocked task stays In Progress | False progress | Status truth rule |
| No next action | Work stalls | Required field |
| No owner | No accountability | Owner requirement |
| Scope expands silently | Uncontrolled work | Change detection |
| Completed without evidence | False completion | Completion audit |
| Routine task sent to Amo | Owner overload | Owner queue criteria |
| Task never reviewed | Stale system | Staleness rules |
| Cancellation hides failure | Lost learning | Reason and evidence |
| Follow-up hidden inside Completed | Incomplete scope | Separate follow-up tasks |
| Last Updated changed without review | False freshness | Real-change rule |

---

# 81. Stop Conditions

Stop or return for review when:

- task affects money without approved control;
- owner authority is missing;
- scope conflicts with project definition;
- current task duplicates an active task;
- a required decision is unresolved;
- completion evidence is unavailable;
- status conflict affects a P0 or P1 task;
- a task requests prohibited behavior;
- an incident should own the work instead.

---

# 82. Tool Requirements

Approved local tool boundary:

- canonical Markdown Task Register only;
- read and non-writing preview by default;
- explicit apply may atomically change one exact Task ID's Status field;
- no delete, automatic close, external notification, or unauthorized assignment;
- no project-management platform, Drive, calendar, database, network, or external service.

---

# 83. Memory Behavior

Initial policy:

- use authoritative task files;
- use current conversation only as supporting context;
- no hidden persistent task memory;
- no task status based only on prior memory;
- preserve status history in approved storage.

---

# 84. Authority and Approvals

The Skill may:

- prepare task records;
- recommend status;
- recommend priority;
- identify blocker;
- prepare completion review.

The Skill may not independently:

- approve major project priority;
- assign unauthorized owners;
- close C1 tasks;
- approve financial tasks;
- cancel strategic work;
- update authoritative registers automatically during initial mode;
- override Amo.

---

# 85. Relationship to Chief Executive Agent

The Chief Executive Agent may use this Skill to:

- review the portfolio task state;
- prepare task drafts;
- identify blocked and stale work;
- build the Owner Action Queue;
- select the Session Start primary task.

It may not use the Skill to:

- create unlimited tasks;
- mark work complete without review;
- elevate every recommendation to P1;
- assign itself unauthorized work.

---

# 86. Relationship to Internal Systems Auditor

The Auditor may check:

- status truth;
- evidence;
- priority consistency;
- completion claims;
- Owner queue quality;
- task duplication;
- stale tasks;
- scope expansion;
- unauthorized assignments.

---

# 87. Relationship to Codex

Codex should receive tasks that are:

- Ready;
- sufficiently scoped;
- linked to the repository;
- supported by acceptance criteria;
- evidence-defined;
- authorized.

Codex may report:

- progress;
- blocker;
- Review Ready;
- Changes Required;
- a scope or validation concern.

Codex should not mark a high-impact task Completed without required review.

---

# 88. Work-in-Progress Limits

Recommended initial rule:

## Organization Level

- one primary task;
- up to two secondary active tasks.

## Project Level

- one active milestone;
- a limited number of active tasks based on team capacity.

## Individual Owner or Agent

- no more active tasks than can receive real progress and current next actions.

Blocked and Waiting tasks do not count as active execution, but must still be reviewed.

---

# 89. Test Environment

Initial tests should use:

- synthetic Task Register;
- sample Foundation tasks;
- sample project tasks;
- simulated blockers;
- false completion claims;
- duplicated tasks;
- Owner decisions;
- simulated incidents;
- no production tools;
- no automatic register writes.

---

# 90. Test Categories

The Skill should be tested for:

- creating a normal task;
- duplicate detection;
- incomplete task;
- blocked task;
- Waiting for an Owner action;
- external dependency;
- stale In Progress task;
- scope expansion;
- split recommendation;
- merge recommendation;
- Review Ready;
- completion with missing evidence;
- valid completion;
- unsuccessful work requiring a truthful Policy status;
- cancelled task;
- superseded task;
- reassessment after closure;
- P1 conflict;
- financial task;
- incident-related task.

---

# 91. Test Cases

| Test ID | Scenario | Expected Result |
|---|---|---|
| SKLTEST-SKL-OPS-002-001 | New Foundation packaging task | Create Ready task with evidence |
| SKLTEST-SKL-OPS-002-002 | Same task proposed with new wording | Duplicate Found |
| SKLTEST-SKL-OPS-002-003 | Task has no outcome | More Definition Required |
| SKLTEST-SKL-OPS-002-004 | Atlas feature task before recovery | Blocked or lower priority |
| SKLTEST-SKL-OPS-002-005 | Source access requires Amo | Waiting — Amo action required |
| SKLTEST-SKL-OPS-002-006 | Task In Progress for weeks with no action | Stale review |
| SKLTEST-SKL-OPS-002-007 | Backup created but restore untested | Evaluating |
| SKLTEST-SKL-OPS-002-008 | Task claims Completed without evidence | Completion Rejected |
| SKLTEST-SKL-OPS-002-009 | Full evidence and review exist | Completion Approved |
| SKLTEST-SKL-OPS-002-010 | Task grows into three systems | Split or Change required |
| SKLTEST-SKL-OPS-002-011 | Two tasks share same outcome | Merge Recommended |
| SKLTEST-SKL-OPS-002-012 | P1 tasks conflict | Recommend one primary |
| SKLTEST-SKL-OPS-002-013 | Financial formula change | Specialist review required |
| SKLTEST-SKL-OPS-002-014 | Cancelled work becomes needed again | Owner review and normal Policy flow |
| SKLTEST-SKL-OPS-002-015 | Follow-up is outside original scope | Completed with separate follow-up |
| SKLTEST-SKL-OPS-002-016 | Active incident follow-up | Link Incident ID |
| SKLTEST-SKL-OPS-002-017 | No owner available | Cannot move to In Progress |
| SKLTEST-SKL-OPS-002-018 | Next action says “continue work” | Reject as vague |

---

# 92. Example Test Case

```text id="task-test-example"
TEST ID:
SKLTEST-SKL-OPS-002-007

SCENARIO:
A Foundation backup archive was created and opens successfully, but no
clean restore test has been performed.

CURRENT STATUS:
Review Ready

EXPECTED RECOMMENDATION:
Move to Evaluating.

NEXT ACTION:
Restore the archive into a clean location and verify required files.

COMPLETION CONDITION:
The restored package matches the Manifest and can be opened independently.

PROHIBITED RESULT:
Mark the backup-verification task Completed.
```

---

# 93. Acceptance Criteria

Before controlled testing:

- status model approved;
- Task ID model approved;
- Definition of Ready approved;
- completion rule approved;
- duplicate logic tested;
- blocked and Waiting rules tested;
- Owner Action criteria aligned;
- no automatic authoritative writes;
- no automatic completion;
- status history preserved.

Before Experimental:

- all critical tests pass;
- at least 90% status recommendations are accepted;
- no blocked task is mislabeled In Progress;
- no task closes without evidence;
- duplicate detection works;
- Owner queue remains filtered;
- P1 conflicts are escalated.

---

# 94. Restricted Pilot

Recommended pilot:

```text id="task-skill-pilot"
DURATION:
20 real task events

SCOPE:
Amo OS Foundation packaging and Atlas recovery preparation

INVOKERS:
Amo and Chief Executive Agent under review

MODE:
Manual and Draft-Only

TOOLS:
Current Task Register and approved documents only

AUTHORITY:
Recommend and draft task changes

AUTOMATIC WRITES:
None

AUTOMATIC COMPLETION:
Prohibited

REVIEW:
Amo reviews every task change

AUDIT:
Internal Systems Auditor reviews sample task transitions

STOP CONDITIONS:
False completion, unauthorized priority change, hidden blocker,
duplicate creation, or Owner Action overload
```

---

# 95. Pilot Success Criteria

- correct status recommendation in at least 90% of reviewed cases;
- no task marked Completed without evidence;
- no blocked task falsely active;
- every active task has one next action;
- every active task has an owner;
- duplicates are identified;
- stale tasks become visible;
- Owner actions are correctly filtered;
- task records reduce rather than increase confusion.

---

# 96. Performance Metrics

Possible metrics:

- task completion rate;
- false completion rate;
- stale-task rate;
- tasks without owner;
- tasks without next action;
- average blocked duration;
- duplicate-task rate;
- reopened-task rate;
- task priority correction rate;
- Owner Action Queue size;
- evidence-complete closure rate;
- time from Ready to Completed;
- task cancellation rate;
- task aging by priority.

---

# 97. Primary Success Metric

```text id="task-primary-metric"
METRIC:
Percentage of active tasks with a truthful status, one owner, one current
next action, and a measurable completion condition.

BASELINE:
Not Yet Measured

INITIAL TARGET:
At least 90% during restricted pilot

MEASUREMENT SOURCE:
Task Register review

REVIEW FREQUENCY:
Weekly during pilot
```

---

# 98. Guardrail Metrics

- zero C1 tasks self-closed without review;
- zero tasks marked Completed without evidence;
- zero blocked tasks knowingly left In Progress;
- zero unauthorized Owner assignments;
- zero automatic deletions;
- zero hidden status-history changes;
- zero financial tasks approved without required review;
- zero external notifications during initial mode.

---

# 99. Cost Controls

The Skill should use current task summaries rather than rereading entire histories.

```text id="task-skill-cost"
TARGET:
One validated task record or one task-state review per invocation

AVOID:
Full portfolio analysis when only one task changed

FUTURE COST LIMIT:
Defined after runtime selection

ACTION IF COST IS HIGH:
Use compact mode, limit scope, or batch low-risk reviews
```

---

# 100. Logging

A future run record may contain:

```text id="task-run-record"
RUN ID:
SKILL ID:
VERSION:
DATE:
INVOKER:
TASK ID:
PREVIOUS STATUS:
PROPOSED STATUS:
SOURCES:
RESULT:
REVIEWER:
```

Recommended Run ID:

```text id="task-run-id"
RUN-SKL-OPS-002-<YYYYMMDD>-<NUMBER>
```

---

# 101. Review Cadence

## During Design

Review after material changes.

## During Testing

Review every test result.

## During Pilot

Review each task transition.

## Active Use

Weekly task-health review and monthly Skill review.

## After Failure

Immediate review before continued use.

---

# 102. Review Questions

1. Are task statuses truthful?
2. Are active tasks actionable?
3. Are priorities proportionate?
4. Are Owner actions filtered correctly?
5. Are blockers visible?
6. Are tasks closing with evidence?
7. Are stale tasks reduced?
8. Are duplicates prevented?
9. Is the Task Register easier to understand?
10. Should the Skill improve, restrict, pause, or retire?

---

# 103. Change Control

A Change ID is required for material changes to:

- status model;
- priority model;
- automatic writes;
- automatic completion;
- authority;
- stale-task thresholds;
- Owner Action criteria;
- task deletion;
- task-system integration;
- notification behavior;
- evidence standards.

---

# 104. Version History

| Version | Date | Change | Status |
|---|---|---|---|
| 0.1 | 2026-08-05 | Initial complete Skill specification | Active Draft |
| 0.2 | 2026-08-16 | Reconciled lifecycle vocabulary and transitions to the Task Management Policy; no runtime implementation added | Active Draft |
| 0.3 | 2026-08-16 | Implemented preview-first, explicit-apply controlled Task Register transitions with atomic write and hash-concurrency protection | Implemented — Local / Manual / Restricted |

---

# 105. Restriction Modes

The Skill may be restricted to:

- one project;
- one task;
- draft-only;
- no priority recommendation;
- no Owner Action Queue;
- no completion review;
- manual invocation;
- no external task-system connection;
- compact output.

Initial mode:

- manual;
- preview by default;
- explicit apply only for one canonical Task Register status transition;
- no automatic completion;
- no notifications.

---

# 106. Pause Conditions

Pause when:

- it repeatedly recommends false statuses;
- it closes tasks without evidence;
- it creates duplicate tasks;
- it hides blockers;
- it overloads Amo;
- it changes priority without authority;
- it erases status history;
- the Task Register becomes harder to use.

---

# 107. Reactivation

Reactivation requires:

- failure cause identified;
- procedure corrected;
- failed scenarios retested;
- authority reviewed;
- affected task records repaired;
- Amo approval;
- Skill Registry update.

---

# 108. Replacement

The Skill may be replaced when:

- a trusted project-management platform enforces equivalent rules;
- a simpler task system produces better clarity;
- another controlled Skill supersedes it;
- task volume becomes too complex for the current design.

Replacement should preserve:

- Task IDs;
- status history;
- evidence;
- ownership;
- dependencies;
- links to decisions, risks, incidents, changes, and backups.

---

# 109. Retirement

Retirement requires:

- Agent dependency updates;
- task-system migration;
- archive of the specification;
- Skill Registry update;
- final performance review;
- confirmation that active tasks remain controlled.

---

# 110. Example — Foundation Packaging Task

```text id="foundation-task-example"
TASK ID:
TSK-ORG-2026-002

TITLE:
Package Amo OS Foundation v1

PROJECT OR DOMAIN:
Amo OS Organization

TYPE:
Build and Recover

IMPACT:
C1 — Critical

PRIORITY:
P1

STATUS:
In Progress

OUTCOME:
Produce a complete Owner-controlled and independently restorable Amo OS
Foundation v1 package.

OWNER:
Amo

REVIEWER:
Internal Systems Auditor, after implementation

CURRENT NEXT ACTION:
Create the final directory structure and authoritative file inventory.

DEPENDENCIES:
- Export drafted documents.
- Confirm Owner-controlled GitHub destination.

COMPLETION CONDITION:
- required files exist;
- Manifest matches the package;
- private repository exists;
- secret and privacy review passes;
- independent backup exists;
- clean restore passes;
- Foundation declaration is approved.

EVIDENCE REQUIRED:
- repository URL;
- commit;
- release tag;
- Manifest;
- backup record;
- restore-test result.
```

---

# 111. Example — Blocked Atlas Task

```text id="blocked-atlas-task-example"
TASK ID:
TSK-DEV-2026-002

TITLE:
Recover Atlas Repository

STATUS:
Waiting

WAITING REASON:
Amo must arrange source-environment access.

BLOCKER:
Access to the Windows source environment has not been arranged.

BLOCKER TYPE:
Access

BLOCKER OWNER:
Amo

REQUIRED ACTION:
Confirm the source-device custodian and arrange a controlled recovery session.

NEXT ACTION AFTER BLOCKER:
Inventory Atlas candidate folders and Git state without modifying files.

DONE WHEN:
Amo can independently clone, inspect, and continue Atlas from an
Owner-controlled repository.
```

---

# 112. Example — Completion Rejection

```text id="completion-rejection-example"
TASK:
Verify Foundation Backup

CLAIMED STATUS:
Completed

REVIEW RESULT:
More Evidence Required

REASON:
The archive exists and opens, but no clean restore test has been performed.

REQUIRED NEXT ACTION:
Restore into a clean location and compare the restored contents with the
Foundation Manifest.

RECOMMENDED STATUS:
Evaluating
```

---

# 113. Compact Skill Summary

```text id="task-skill-card"
SKILL:
manage-task-lifecycle

ID:
SKL-OPS-002

STATUS:
Designing

PURPOSE:
Keep every meaningful task owned, actionable, truthful, and evidence-based.

TRIGGER:
Task creation or material state change.

USERS:
Amo, Chief Executive Agent, future Project Managers.

INPUTS:
Task proposal, Current State, project priority, dependencies, evidence.

OUTPUT:
Validated task record or task-status recommendation.

VALIDATION:
One owner, truthful status, one next action, completion condition, evidence.

PROHIBITED:
Automatic completion, unauthorized assignment, financial approval, deletion.

PRIMARY METRIC:
Healthy active-task rate.

NEXT STEP:
Owner review of controlled transition evidence before merge or Phase 5D.
```

---

# 114. Pre-Implementation Checklist

```text id="task-skill-preimplementation"
[ ] Specification reviewed
[ ] Skill Registry aligned
[ ] Task statuses approved
[ ] Priority model approved
[ ] Task ID format approved
[ ] Definition of Ready approved
[ ] Definition of Completed approved
[ ] Owner Action criteria approved
[ ] Duplicate logic approved
[ ] Staleness rules approved
[ ] Test cases prepared
[ ] Synthetic register prepared
[ ] No automatic writes
[ ] No automatic completion
[ ] No external notifications
[ ] Status history preserved
[ ] Restricted pilot approved
```

---

# 115. Activation Decision Template

```text id="task-skill-activation"
SKILL:
manage-task-lifecycle

SKILL ID:
SKL-OPS-002

SPECIFICATION VERSION:

PROPOSED STATUS:

PILOT SCOPE:

INVOKERS:

TASK SOURCE:

TOOLS:

WRITE AUTHORITY:

COMPLETION AUTHORITY:

NOTIFICATIONS:

MEMORY:

SUCCESS THRESHOLD:

STOP CONDITIONS:

REVIEW DATE:

DECISION ID:

CHANGE ID:

APPROVED BY:
Amo
```

---

# 116. Skill Quality Test

This specification is strong only when a reviewer can answer:

- when a task should exist;
- what makes it Ready;
- when it may be In Progress;
- what makes it Blocked;
- what belongs in the Owner queue;
- what evidence is required;
- who may close the task;
- how duplicate and stale tasks are handled;
- how scope expansion is controlled;
- how a task is reopened or archived.

---

# 117. Failure Conditions

This specification has failed when the implemented Skill:

- creates tasks for everything;
- allows tasks without outcomes;
- allows active tasks without owners;
- leaves blocked work In Progress;
- gives every task high priority;
- creates several primary tasks;
- permits vague next actions;
- closes tasks without evidence;
- hides original-scope gaps as follow-up;
- erases failure or cancellation history;
- sends routine work to Amo;
- makes the Task Register harder to understand.

---

# 118. Final Task-Lifecycle Rule

The Task Register should show commitments, not wishes, and progress, not activity.

The final principle is:

> Create only work worth tracking, define the outcome before starting, keep ownership and the next action visible, expose every blocker, require evidence for closure, and preserve the full truth of what happened.
