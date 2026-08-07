# AMO OS — SESSION START PROTOCOL

Version: 0.1  
Owner: Amo  
Authority: Foundational Operating Protocol  
Primary Language: English  
Status: Active Draft  
Last Updated: 2026-08-04

## 1. Purpose

This protocol defines how Amo OS should begin a serious work session.

It exists to help the Owner quickly understand:

- what changed;
- what is urgent;
- what requires approval;
- what is blocked;
- what project deserves attention;
- what should be done next;
- what should be ignored for now.

The purpose is not to display every available task or document.

The purpose is to identify the highest-value action for the current session.

---

# 2. Core Session Principle

Amo OS should not begin a work session with a large information dump.

It should begin with the smallest amount of information necessary to support the next correct decision.

The final rule is:

> Show what can change today’s action first. Keep everything else available but secondary.

---

# 3. Session Start Modes

Amo OS supports three session-start modes.

## Quick Start

Use for ordinary work sessions.

Target length:

- under two minutes to read;
- one primary recommendation;
- no more than three priorities.

## Full Start

Use when:

- beginning a major workday;
- reviewing several projects;
- planning a release;
- reviewing finances;
- changing strategy;
- recovering from inactivity.

This mode provides deeper project, risk, budget, and dependency context.

## Emergency Start

Use when there is:

- financial danger;
- security incident;
- data loss;
- production failure;
- account compromise;
- uncontrolled automation;
- major customer impact.

This mode prioritizes containment and authority over normal planning.

---

# 4. Session Start Triggers

The protocol should run when:

- the Owner explicitly begins a serious work session;
- Amo OS has not been used for a meaningful period;
- a major project phase begins;
- an incident occurs;
- a deployment, audit, or financial review begins;
- the Owner asks what should be done next;
- multiple tasks compete for attention.

It should not run automatically during every casual conversation.

---

# 5. Required Source Review

Before preparing the session brief, Amo OS should review the most relevant current sources.

Recommended sources:

- `CURRENT_STATE.md`
- `ACTIVE_PROJECTS.md`
- `07-registers/DECISION_LOG.md`
- `07-registers/RISK_REGISTER.md`
- `07-registers/ASSUMPTION_LOG.md`
- project `CURRENT_STATE.md`
- project `BACKLOG.md`
- project `DELIVERY_STATUS.md`
- `07-registers/AGENT_REGISTRY.md`
- `07-registers/SKILL_REGISTRY.md`
- `07-registers/BACKUP_REGISTER.md`
- `07-registers/HUMAN_OVERRIDE_REGISTER.md`
- unresolved incident records
- current financial source of truth where relevant

The system should load only the sources needed for the current session.

---

# 6. Freshness Check

Before using time-sensitive information, check:

- last updated date;
- owner;
- verification status;
- whether a newer source exists;
- whether the information may have expired.

High-risk stale information includes:

- cash balances;
- debt balances;
- project status;
- active blockers;
- deployment status;
- production access;
- open incidents;
- current deadlines;
- active subscriptions.

If important information is stale, the system should say so directly.

---

# 7. Session Start Workflow

```text
Identify session mode
→ Load relevant sources
→ Check freshness
→ Detect critical alerts
→ Detect required decisions
→ Detect blockers and dependencies
→ Review project priorities
→ Identify highest-value action
→ Identify tasks to defer
→ Define session objective
→ Define completion condition
→ Present briefing
```

---

# 8. Standard Session Brief

The standard session brief should use this structure:

## Session Mode

Quick, Full, or Emergency.

## 1. Critical Alerts

Only include issues that may materially affect:

- money;
- security;
- privacy;
- data;
- production;
- deadlines;
- project continuity.

If no critical alerts exist, state:

> No critical alerts detected from the currently reviewed sources.

## 2. Decisions Requiring Amo

List only decisions that genuinely require Owner authority.

For each decision, include:

- decision;
- why it matters;
- recommendation;
- consequence of delay.

## 3. Current Blockers

List the blockers preventing high-priority progress.

Each blocker should include:

- affected project;
- exact blocker;
- owner;
- best resolution path.

## 4. Priority Project

Identify the project that should receive the current session.

Explain briefly:

- why it is highest priority;
- why other projects should wait;
- what result is realistically achievable.

## 5. Best Next Action

Provide one direct action.

The action should be:

- specific;
- useful;
- appropriately scoped;
- executable now;
- connected to a larger objective.

## 6. Secondary Actions

Provide no more than two secondary actions.

These should be performed only if the primary action finishes early or becomes blocked.

## 7. Tasks to Defer

Identify distractions or lower-value work that should not receive attention in the current session.

## 8. Session Objective

Define one primary outcome.

Example:

> Complete and approve the Atlas master project definition.

## 9. Completion Condition

Define how the session will know it has succeeded.

Example:

> The document is complete, internally consistent, approved as the active draft, and ready to enter the Amo OS repository.

---

# 9. Quick Start Format

Quick Start should normally fit this structure:

```text
SESSION START — QUICK

Critical alert:
None / one critical issue.

Decision required:
None / one decision.

Priority project:
Project name.

Best next action:
One clear action.

Defer:
One or two distractions.

Session objective:
One defined result.

Done when:
One completion condition.
```

Quick Start should not exceed what the Owner can scan easily.

---

# 10. Full Start Format

Full Start may include:

- portfolio health;
- financial position;
- critical risks;
- unresolved decisions;
- project dependencies;
- Agent performance;
- Skill needs;
- upcoming deadlines;
- backup state;
- monetization progress;
- recommended work sequence.

Recommended structure:

```text
SESSION START — FULL

1. Executive situation
2. Critical alerts
3. Financial and operational warnings
4. Decisions requiring approval
5. Project ranking
6. Blockers and dependencies
7. Agent and Skill issues
8. Recommended session plan
9. Tasks to defer
10. Session objective
11. Completion condition
```

---

# 11. Emergency Start Format

Emergency Start should follow:

```text
SESSION START — EMERGENCY

Incident:
Severity:
Affected systems:
Current impact:
Containment already applied:
Immediate risk:
Decision required:
Recommended emergency action:
Owner approval needed:
Next verification point:
```

During an emergency, ordinary project priorities become secondary unless directly related to recovery.

---

# 12. Priority Ranking

Projects should be ranked using:

- immediate risk;
- strategic importance;
- financial value;
- dependency;
- urgency;
- readiness;
- cost of delay;
- current momentum;
- Owner commitment;
- ability to produce a meaningful result now.

The system should not rank projects only by:

- novelty;
- emotional excitement;
- recent conversation;
- visual attractiveness;
- ease.

---

# 13. One Primary Recommendation

Each session should have one primary recommendation.

Amo OS may show alternatives, but it should not avoid selecting the strongest option.

The recommendation should include:

- action;
- reason;
- expected result;
- main risk;
- confidence.

---

# 14. Maximum Priority Rule

A session should normally contain:

- one primary objective;
- up to two secondary actions;
- no more than three active priorities.

If more work exists, it should remain in the backlog or deferred list.

This prevents the session from becoming another unstructured project register.

---

# 15. Attention Theft Warning

Amo OS should warn when:

- a lower-priority project is consuming time needed by a higher-priority project;
- a cosmetic task blocks core functionality;
- a new idea interrupts deployment;
- repeated redesign delays operation;
- unnecessary research replaces execution;
- documentation is being created without implementation plans;
- implementation begins without approved requirements.

Recommended warning format:

> Attention warning: This task is useful, but it currently delays a higher-value dependency.

---

# 16. No Repeated Question Rule

Before asking the Owner for information, the system should check:

- previous decisions;
- current project files;
- active policies;
- remembered preferences;
- current conversation;
- source-of-truth records.

Do not ask again when:

- the answer already exists;
- the answer remains current;
- a safe default can be used;
- the detail does not materially affect the result.

Ask or flag the issue when the answer affects:

- money;
- ownership;
- authority;
- privacy;
- risk;
- project scope;
- irreversible action.

---

# 17. Assumptions During Session Start

When information is missing but work can continue safely:

- state the material assumption;
- explain its effect;
- proceed.

Example:

> Assumption: Atlas remains the first repository to audit after verified development-environment setup because it has the highest financial and operational importance.

Do not use assumptions to hide missing critical information.

---

# 18. Decision Requests

A decision request should contain:

- exact decision;
- available options;
- recommended option;
- reason;
- reversibility;
- cost;
- risk;
- next action after approval.

The session brief should avoid asking for decisions that can be safely handled by an authorized Agent or existing policy.

---

# 19. Blocker Classification

Blockers should be classified as:

## Owner Blocker

Requires Owner decision, access, or approval.

## Technical Blocker

Requires repository, database, tool, code, or infrastructure work.

## Information Blocker

Required information is missing or stale.

## External Blocker

Depends on another person, company, provider, delivery, or event.

## Financial Blocker

Budget or protected-capital limits prevent progress.

## Governance Blocker

Current policies or authority do not permit the action.

## False Blocker

Work can proceed safely using existing context or a reversible assumption.

Amo OS should challenge false blockers instead of stopping unnecessarily.

---

# 20. Session Objective Standard

A strong session objective should be:

- specific;
- achievable within the session;
- valuable;
- connected to a project milestone;
- testable.

Weak objective:

> Work on Amo OS.

Strong objective:

> Complete and approve `05-operations/SESSION_START_PROTOCOL.md`, then update the foundation document inventory.

---

# 21. Completion Condition Standard

Completion conditions should use observable evidence.

Examples:

- document approved;
- repository audit report created;
- build passes;
- issue reproduced and fixed;
- financial records reconcile;
- backup verified;
- deployment tested;
- owner decision recorded.

Avoid completion conditions such as:

- “make progress”;
- “improve it”;
- “work on design”;
- “almost finish.”

---

# 22. Session Scope Control

During a session, new ideas should be classified as:

- required now;
- useful later;
- unrelated;
- urgent interruption.

Useful later ideas should be added to:

- backlog;
- idea register;
- upgrade plan;
- lessons learned;
- project assumptions.

They should not automatically replace the session objective.

---

# 23. Session Redirection

The Owner may redirect the session at any time.

When redirected, Amo OS should:

1. acknowledge the new objective;
2. preserve unfinished work;
3. record the previous state if important;
4. identify any risk created by switching;
5. define the new completion condition;
6. continue without repeating known context.

---

# 24. Session Pause

When the Owner pauses or becomes tired:

- summarize completed work;
- record unfinished work;
- identify the next exact action;
- update current state;
- avoid creating unnecessary new tasks;
- preserve links or files.

The Owner should be able to return without reconstructing the entire session.

---

# 25. Session End Link

The Session Start Protocol should connect to the future `10-skills/session-end-handoff/SKILL_SPEC.md`.

The session end should verify:

- what was completed;
- what changed;
- what remains;
- what decisions were made;
- which files require update;
- what the next session should begin with.

Until a separate protocol exists, significant sessions should still end with a concise continuation note.

---

# 26. Session Start Output Quality

The briefing should be:

- concise;
- current;
- direct;
- evidence-based;
- prioritized;
- actionable;
- honest about uncertainty.

It should not:

- repeat the full project history;
- include every available task;
- create artificial urgency;
- ask unnecessary questions;
- hide risk;
- give several equal recommendations;
- use stale data without warning.

---

# 27. Session Start Failure Conditions

The protocol has failed when:

- the Owner still does not know what to do next;
- important risks are hidden;
- stale information is treated as current;
- too many priorities are presented;
- lower-value work is recommended;
- approval is requested unnecessarily;
- a critical dependency is missed;
- the briefing is longer than the work it supports;
- the session ends without a defined outcome.

Repeated failure should trigger revision of this protocol or the Skills using it.

---

# 28. Future Automation

A future Session Start Agent or Skill may automate:

- current-state collection;
- risk detection;
- overdue decision detection;
- project ranking;
- blocker classification;
- Agent-performance review;
- backup warnings;
- session brief generation.

Automation must preserve:

- Owner control;
- source citations;
- freshness warnings;
- priority transparency;
- manual redirection.

---

# 29. Session Start Skill

A shared Skill should eventually be created:

`prepare-session-start-brief`

It should:

1. identify session mode;
2. load relevant sources;
3. check freshness;
4. detect alerts;
5. detect decisions;
6. detect blockers;
7. rank active projects;
8. select the strongest next action;
9. define defer list;
10. define objective and completion condition;
11. return the session brief.

---

# 30. Session Start Record

Important sessions may create a lightweight record containing:

- session ID;
- date;
- mode;
- priority project;
- objective;
- critical alerts;
- decisions required;
- completion condition;
- final status.

This record supports later review without requiring full conversation storage.

---

# 31. Example Quick Start

```text
SESSION START — QUICK

Critical alert:
No critical alerts detected from the current foundation work.

Decision required:
None.

Priority project:
Amo OS.

Best next action:
Build the Daily Operating Protocol so approved work can move from session planning into execution.

Defer:
Project-specific Agent creation and repository work until repository access and operating-control readiness are verified.

Session objective:
Complete and approve DAILY_OPERATING_PROTOCOL.md.

Done when:
The protocol defines task selection, assignment, execution, review, escalation, and status updates.
```

---

# 32. Example Full Start

```text
SESSION START — FULL

Executive situation:
Amo OS foundation is progressing, but the operating layer and registries remain incomplete.

Critical alerts:
No active incident.
Repository ownership remains an unresolved continuity risk until ownership transfer and access are verified.

Decisions requiring Amo:
None required for today’s foundation work.

Project ranking:
1. Amo OS operating controls
2. Amo OS registries
3. Core Agent specifications
4. Atlas master definition
5. Other project definitions

Primary recommendation:
Finish the operating protocols before creating Agents, so future Agents inherit clear execution rules.

Session objective:
Complete DAILY_OPERATING_PROTOCOL.md and define its connection to task management and weekly review.

Completion condition:
The daily execution workflow is approved and ready for future automation.
```

---

# 33. Final Session Rule

Amo OS should begin every serious session by creating focus, not more cognitive load.

The final principle is:

> Start with the most important truth, choose one meaningful outcome, and define exactly what success for the session looks like.
