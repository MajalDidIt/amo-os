# AMO OS — DAILY OPERATING PROTOCOL

Version: 0.1  
Owner: Amo  
Authority: Foundational Operating Protocol  
Primary Language: English  
Status: Active Draft  
Last Updated: 2026-08-04

## 1. Purpose

This protocol defines how daily work inside Amo OS is:

- selected;
- prioritized;
- assigned;
- executed;
- reviewed;
- escalated;
- recorded;
- completed;
- deferred;
- paused.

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
- active projects;
- internal infrastructure.

The purpose is to prevent:

- vague workdays;
- too many active tasks;
- repeated context gathering;
- hidden blockers;
- incomplete handoffs;
- false completion;
- low-priority work consuming high-value time;
- tasks remaining open without ownership.

---

# 2. Core Daily Principle

Every serious workday should convert one or more approved priorities into visible, evidence-supported progress.

The daily system should answer:

1. What must be done today?
2. Why is it important?
3. Who owns it?
4. What information and tools are required?
5. How will completion be verified?
6. What happens if it becomes blocked?
7. Where will the result be recorded?

The final rule is:

> Every active task must have an owner, a purpose, a next action, and a verifiable completion condition.

---

# 3. Relationship to Session Start

The Session Start Protocol chooses the best objective for the work session.

The Daily Operating Protocol converts that objective into execution.

```text
Session Start
→ Select primary objective
→ Break objective into executable tasks
→ Assign responsibility
→ Execute
→ Collect evidence
→ Review
→ Update sources of truth
→ Close or continue
```

The session objective should not remain a general statement after the daily operating process begins.

---

# 4. Daily Operating Modes

Amo OS supports four daily operating modes.

## Focus Mode

Used when one project or deliverable clearly deserves most attention.

Recommended structure:

- one primary objective;
- one main workstream;
- up to two small supporting tasks.

## Portfolio Mode

Used when several active projects require short management actions.

Examples:

- review blockers;
- approve decisions;
- assign tasks;
- inspect project health;
- update priorities.

Portfolio Mode should not become shallow execution across too many projects.

## Maintenance Mode

Used for:

- documentation;
- backups;
- access reviews;
- dependency updates;
- cleanup;
- recurring reporting;
- Agent and Skill reviews.

## Incident Mode

Used during:

- security incidents;
- production failures;
- financial discrepancies;
- data corruption;
- uncontrolled automation.

Incident Mode follows `01-constitution/EMERGENCY_AUTHORITY.md` and temporarily overrides normal priorities.

---

# 5. Daily Input Sources

The daily operating process may use:

- Session Start Brief;
- `ACTIVE_PROJECTS.md`;
- `CURRENT_STATE.md`;
- project `CURRENT_STATE.md`;
- project `BACKLOG.md`;
- project `DELIVERY_STATUS.md`;
- `07-registers/DECISION_LOG.md`;
- `07-registers/RISK_REGISTER.md`;
- `07-registers/ASSUMPTION_LOG.md`;
- Agent and Skill registries;
- incident records;
- task-management system;
- financial source of truth;
- recent handoffs.

Only relevant and current sources should be loaded.

---

# 6. Work Selection Criteria

Daily work should be selected using:

- urgency;
- impact;
- dependency;
- financial value;
- risk reduction;
- strategic importance;
- readiness;
- reversibility;
- cost of delay;
- ability to produce a meaningful result now.

Work should not be selected mainly because it is:

- easy;
- new;
- visually interesting;
- emotionally exciting;
- recently mentioned;
- preferred by an Agent;
- convenient for one team member.

---

# 7. Priority Levels

## P0 — Emergency

Immediate action required to prevent or contain serious harm.

Examples:

- account compromise;
- active data loss;
- financial discrepancy;
- production outage;
- exposed credentials.

## P1 — Critical Priority

Directly affects a major milestone, financial protection, deployment, or essential dependency.

## P2 — Important

Meaningful work that should be completed soon but does not currently block critical progress.

## P3 — Normal

Useful work that can be scheduled around higher priorities.

## P4 — Backlog

Valid but not active.

## P5 — Incubated

Idea or possibility requiring future evaluation.

Priority should reflect real impact, not personal enthusiasm alone.

---

# 8. Work-in-Progress Limits

Amo OS may contain many tasks, but daily execution should remain limited.

Recommended default:

- one primary objective;
- no more than three significant active tasks per person or Agent;
- no more than one major task requiring deep focus at the same time;
- blocked tasks should not remain falsely classified as active.

Exceptions may exist for:

- incident response;
- project management;
- monitoring;
- small independent automated tasks.

The goal is to reduce unfinished work, not to reduce ambition.

---

# 9. Task Definition Standard

Before execution, every significant task must define:

## Task

What must be done?

## Purpose

Why does it matter?

## Project

Which project owns it?

## Owner

Who is responsible?

## Priority

P0–P5.

## Inputs

What context, data, files, access, or decisions are needed?

## Output

What must be produced?

## Completion Condition

What evidence proves success?

## Review Requirement

Who or what validates the result?

## Escalation Condition

When must the task stop or move upward?

---

# 10. Task Size Standard

A task should be small enough to:

- understand;
- assign;
- execute;
- review;
- complete.

A task is probably too large when it contains several unrelated outcomes or cannot be verified with one completion condition.

Weak task:

> Finish Atlas.

Better task:

> Audit the Atlas transaction model and produce a reconciliation report identifying missing links among identities, accounts, deposits, withdrawals, events, and profits.

Large objectives should be divided into milestones and tasks.

---

# 11. Task Statuses

Every task must use one current status.

## Proposed

Not yet approved or prioritized.

## Ready

Approved and has enough information to begin.

## In Progress

Actively being worked on.

## Waiting

Paused because of an expected external dependency.

## Blocked

Cannot continue because of a specific unresolved issue.

## Review Ready

Execution is complete and evidence is available.

## Changes Required

Review found corrections that must be made.

## Approved

The task result passed its review.

## Completed

The approved output has been recorded in the correct source of truth and handed off where necessary.

## Cancelled

The task is intentionally stopped.

## Superseded

Replaced by another task or changed requirement.

A task is not completed merely because execution stopped.

---

# 12. Ready-to-Start Gate

A task should not enter `In Progress` unless:

- purpose is clear;
- owner is assigned;
- required inputs are available or safely assumable;
- authority is sufficient;
- completion condition exists;
- major dependencies are known;
- the task does not conflict with higher-level policy.

If these are missing, the task should remain Proposed, Ready, or Blocked.

---

# 13. Assignment Rules

A task should be assigned according to:

- mission;
- capability;
- access;
- workload;
- cost;
- risk;
- required independence.

## Assign to a Human When

- judgment requires human responsibility;
- physical action is necessary;
- legal or financial authority is required;
- trust or relationship context is central;
- final approval is required.

## Assign to an Agent When

- the task requires multi-step reasoning;
- the Agent owns the relevant responsibility;
- the required tools and data are approved;
- performance can be measured.

## Assign to a Skill When

- the procedure is repeatable;
- the trigger is clear;
- the output is standardized.

## Assign to Codex When

- the work involves repository inspection;
- implementation;
- testing;
- debugging;
- migrations;
- technical documentation.

## Assign to Automation When

- the task is deterministic;
- the trigger is reliable;
- failure can be detected;
- human approval boundaries remain clear.

---

# 14. Responsibility Rule

The assigned owner is responsible for:

- understanding the task;
- requesting only genuinely missing information;
- following relevant policies;
- reporting blockers;
- preserving evidence;
- delivering the required output;
- updating the task status.

Responsibility does not mean unlimited authority.

---

# 15. Execution Preparation

Before starting a significant task:

1. load relevant project context;
2. check current requirements;
3. check dependencies;
4. confirm source-of-truth locations;
5. verify access and tools;
6. identify relevant risks;
7. define the smallest safe execution path;
8. create a backup where required.

Execution should not begin from an old prompt alone when current project files exist.

---

# 16. Execution Standard

During execution, the responsible person or system should:

- remain within scope;
- preserve existing approved behavior;
- avoid unrelated changes;
- record important findings;
- validate assumptions;
- use evidence;
- report material failures;
- stop before unauthorized or irreversible action.

The work should optimize for a complete useful result, not merely activity.

---

# 17. Evidence During Execution

Evidence may include:

- changed files;
- commits;
- test output;
- screenshots;
- calculations;
- logs;
- generated reports;
- database queries;
- comparison tables;
- source references;
- user-flow recordings.

Evidence should be collected during the task rather than reconstructed from memory at the end.

---

# 18. Progress Updates

Progress updates should be sent when:

- a major part is complete;
- an important problem is discovered;
- a decision is required;
- the task becomes blocked;
- scope or risk materially changes;
- execution is complete and ready for review.

Updates should include:

- what changed;
- current status;
- evidence;
- blocker or risk;
- next action.

Routine low-value updates should be grouped.

---

# 19. Blocker Protocol

When a task becomes blocked:

1. stop pretending it is active;
2. classify the blocker;
3. record the exact cause;
4. identify attempted solutions;
5. identify who can resolve it;
6. recommend the best workaround;
7. estimate the impact;
8. escalate according to urgency.

## Blocker Classes

- Owner decision;
- Missing access;
- Missing information;
- Technical failure;
- External dependency;
- Financial constraint;
- Policy conflict;
- Tool limitation;
- Security concern;
- False blocker.

A blocked task should have a defined next review trigger.

---

# 20. False Blocker Challenge

Before stopping work, ask:

- Can existing information answer this?
- Can a safe assumption be stated?
- Can a reversible partial step continue?
- Can another tool or Skill help?
- Can the scope be reduced?
- Is the requested clarification truly material?

Amo OS should not create delays through unnecessary dependence on clarification.

---

# 21. Scope Change During Execution

When new requirements appear:

## Required for Current Completion

Add only if essential to satisfy the approved task.

## Useful but Nonessential

Move to backlog or upgrade plan.

## Conflicting

Pause and escalate.

## High-Risk

Require proper review and approval.

No Agent or team member should silently expand the task.

---

# 22. Quality Control During Execution

The responsible component should check quality continuously, not only at the end.

Examples:

- test formulas while building;
- check mobile layout during implementation;
- verify permissions as roles are added;
- check file integrity during backup creation;
- review message tone before sending.

Early validation reduces expensive rework.

---

# 23. Review-Ready Gate

A task may move to `Review Ready` only when:

- required output exists;
- completion condition is believed to be satisfied;
- known limitations are listed;
- evidence is attached;
- required tests were run;
- no critical failure is hidden;
- source files are saved;
- the reviewer has enough context.

The creator should not approve high-risk work alone.

---

# 24. Review Process

The reviewer should compare:

- requested objective;
- approved scope;
- actual output;
- completion condition;
- Definition of Done;
- evidence;
- known limitations;
- affected risks.

Possible outcomes:

- Approved;
- Approved with Warnings;
- Changes Required;
- Failed;
- Blocked;
- Independent Review Required.

---

# 25. Rework Process

When changes are required:

1. list exact failed criteria;
2. classify severity;
3. return the task to the responsible owner;
4. preserve previous evidence;
5. correct only necessary scope;
6. rerun affected tests;
7. resubmit for review.

Rework should not become an uncontrolled redesign unless the review proves the design itself is wrong.

---

# 26. Completion Gate

A task reaches `Completed` only when:

- review has passed;
- required source-of-truth files are updated;
- evidence is stored;
- relevant decisions are recorded;
- dependent tasks are notified;
- important lessons are captured;
- temporary access or files are cleaned up where appropriate;
- the next responsibility is clear.

Execution completion and organizational completion are different.

---

# 27. End-of-Day or End-of-Session Review

At the end of a serious work period, record:

## Completed

What reached approved completion?

## Progressed

What meaningfully moved forward?

## Blocked

What cannot continue?

## Decisions

What was approved, rejected, or changed?

## Risks

What new risk appeared?

## Source Updates

Which official files or systems changed?

## Next Action

What should begin next?

This review should be concise but sufficient to restart later.

---

# 28. Daily Completion Summary

Recommended format:

```text
DAILY OPERATING SUMMARY

Primary objective:
Status:

Completed:
- ...

Evidence:
- ...

Blocked:
- ...

Decisions made:
- ...

Sources updated:
- ...

Next priority:
- ...

Recommended starting action:
- ...
```

---

# 29. Carryover Rules

Tasks should carry into the next work period only when:

- they remain valuable;
- ownership remains clear;
- their status is accurate;
- blockers are recorded;
- their priority remains justified.

Repeated automatic carryover is a warning.

After several carryovers, the system should ask:

- Is the task too large?
- Is it genuinely important?
- Is the owner overloaded?
- Is a dependency unresolved?
- Should it be divided, delegated, paused, or cancelled?

---

# 30. Deferred Work

Deferred work must have:

- reason;
- future trigger;
- priority;
- owner or unassigned status;
- review date where useful.

Deferred does not mean forgotten.

Examples of triggers:

- after verified development-environment setup;
- after repository recovery;
- after first deployment;
- after customer validation;
- when budget becomes available.

---

# 31. Cancellation Rules

A task may be cancelled when:

- value disappears;
- assumptions prove false;
- scope changes;
- risk exceeds value;
- another task replaces it;
- the project stops;
- the output already exists.

Cancellation should record:

- reason;
- impact;
- preserved work;
- replacement if any.

Cancelled work should not remain in active dashboards.

---

# 32. Dependency Management

Every important dependency should identify:

- dependent task;
- required output;
- responsible owner;
- expected sequence;
- blocker behavior.

A task should not remain blocked because a dependency exists only in someone’s memory.

---

# 33. Project Manager Daily Duties

The Project Manager should:

- review current tasks;
- verify priorities;
- identify blockers;
- check workload;
- prevent scope drift;
- assign reviews;
- update project state;
- escalate meaningful risks;
- protect the primary milestone.

The Project Manager should not micromanage routine execution when roles and completion conditions are clear.

---

# 34. Chief Executive Agent Daily Duties

The Chief Executive Agent should:

- compare project priorities;
- identify cross-project conflicts;
- protect Owner attention;
- identify decisions requiring authority;
- warn about resource misuse;
- coordinate shared Agents and Skills;
- recommend pause, merge, or acceleration where needed.

It should not flood the Owner with normal task detail.

---

# 35. Internal Auditor Daily Role

The Internal Auditor may inspect:

- unsupported completion claims;
- missing evidence;
- stale status;
- unauthorized access;
- repeated blockers;
- financial inconsistency;
- policy violations.

It should escalate critical findings but avoid interrupting routine work without reason.

---

# 36. Owner Daily Role

The Owner should ideally focus on:

- strategic decisions;
- approvals;
- high-value creative direction;
- major relationships;
- financial boundaries;
- final evaluation;
- actions requiring human authority.

Amo OS should reduce the need for the Owner to:

- repeatedly explain requirements;
- manually monitor every task;
- gather routine status;
- perform avoidable administration;
- solve problems that approved Agents or Skills can handle.

---

# 37. Daily Financial Controls

When daily work affects money:

- verify available budget;
- distinguish protected capital;
- record expected cost;
- identify approval authority;
- record actual spending;
- update forecasts when material;
- stop when approved limits are reached.

No task may continue spending because it is “almost complete” without renewed approval.

---

# 38. Daily Security Controls

Before granting new access or connecting tools:

- confirm purpose;
- use minimum permissions;
- avoid sharing secrets;
- define expiration;
- record access;
- preserve revocation ability.

Security warnings may interrupt normal priority when risk is meaningful.

---

# 39. Daily Communication Controls

Before external communication:

- confirm recipient;
- confirm authority;
- verify content;
- check privacy;
- check commitments;
- record approval where required.

Routine internal communication should remain concise and actionable.

---

# 40. Daily Automation Controls

Automations should report:

- last run;
- success or failure;
- affected records;
- retries;
- alerts;
- cost;
- paused state where applicable.

A failed critical automation should not silently wait for the weekly review.

---

# 41. Daily Agent Performance Signals

The system should watch for:

- repeated failure;
- excessive questions;
- unhelpful verbosity;
- unsupported claims;
- missed requirements;
- excessive cost;
- duplicated work;
- weak escalation;
- tool misuse.

One poor output does not automatically justify removal.

Repeated patterns should enter the Agent improvement process.

---

# 42. Daily Skill Performance Signals

Track:

- trigger accuracy;
- completion rate;
- output consistency;
- time saved;
- common failures;
- missing inputs;
- compatibility problems.

Repeated manual correction may indicate the Skill needs revision.

---

# 43. No-Progress Warning

A warning should appear when:

- the primary objective has not moved;
- only cosmetic tasks were completed;
- the same blocker persists without escalation;
- research continues without decision;
- documentation grows without implementation;
- implementation grows without testing;
- active tasks exceed capacity.

Recommended warning:

> No-progress warning: Activity occurred, but the primary milestone did not materially advance.

---

# 44. Attention Protection

Amo OS should protect deep work by:

- grouping routine notifications;
- avoiding repeated status requests;
- recording new ideas without switching immediately;
- reducing simultaneous objectives;
- escalating only material issues;
- preserving context during interruptions.

The Owner should not be required to manage the system’s attention for it.

---

# 45. Daily Operating Metrics

Useful metrics may include:

- tasks completed;
- primary objectives achieved;
- blocked-task age;
- review failure rate;
- cycle time;
- rework rate;
- owner approvals required;
- time saved;
- cost;
- incidents;
- deployment progress;
- revenue or cost reduction supported.

Activity volume alone is not a success metric.

---

# 46. Daily Operating Record

Important workdays may create:

`DAILY_OPERATING_RECORD.md`

or a dated entry in an operating log.

Recommended fields:

- date;
- operating mode;
- primary objective;
- active tasks;
- completed tasks;
- blocked tasks;
- decisions;
- incidents;
- sources updated;
- next action.

Routine low-value sessions do not require excessive records.

---

# 47. Daily Protocol Failure Conditions

This protocol has failed when:

- work begins without a clear objective;
- no one owns active tasks;
- completion cannot be verified;
- blocked tasks remain hidden;
- too many tasks are active;
- low-value work replaces important work;
- outputs are not reviewed;
- official records remain outdated;
- the next session must rediscover everything.

Repeated failure should trigger changes to:

- task policy;
- session protocol;
- Project Manager behavior;
- Agents;
- Skills;
- tools.

---

# 48. Future Daily Operations Agent

A future Daily Operations Agent may:

- prepare daily task plans;
- detect stale tasks;
- classify blockers;
- collect evidence;
- route reviews;
- update project state;
- prepare completion summaries;
- identify carryover risk.

It may not:

- change strategic priorities without authority;
- hide failed work;
- approve its own high-risk output;
- increase budgets;
- overload the Owner with notifications.

---

# 49. Daily Operating Skill

A shared Skill should eventually be created:

`run-daily-operating-cycle`

It should:

1. load the session objective;
2. create or select tasks;
3. verify Ready status;
4. assign owners;
5. monitor progress;
6. classify blockers;
7. collect evidence;
8. route review;
9. update sources of truth;
10. prepare the end-of-session summary.

---

# 50. Final Daily Operating Rule

Amo OS should finish each serious work period with more verified value, more clarity, or less risk than it had at the beginning.

The final principle is:

> Choose deliberately, execute visibly, review honestly, record the truth, and always leave one clear next action.