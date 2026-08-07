# AMO OS — DECISION LOG

Version: 0.1  
Owner: Amo  
Authority: Central Organizational Decision Register  
Primary Language: English  
Status: Active Draft  
Last Updated: 2026-08-04

## 1. Purpose

This log records important organizational and project decisions made within Amo OS.

It exists to answer:

- What was decided?
- Why was it decided?
- Who had authority?
- What evidence supported it?
- What assumptions were used?
- Which alternatives were rejected?
- What projects, tasks, Agents, Skills, or systems were affected?
- When should the decision be reviewed?
- Is the decision still active?
- What replaced it if it changed?

The purpose is to prevent:

- decisions being lost inside conversations;
- repeated reopening of settled questions;
- conflicting instructions;
- unclear authority;
- old decisions remaining active after conditions change;
- project teams implementing different interpretations;
- outcomes being judged without remembering the original reasoning.

---

# 2. Core Decision Principle

A decision is not fully operational merely because someone said “yes,” selected an option, or approved a prompt.

A meaningful decision must be:

- clearly stated;
- connected to authority;
- supported by evidence or explicit assumptions;
- recorded in the correct source of truth;
- communicated to affected roles;
- reviewed when its conditions change.

The final rule is:

> Record the choice, preserve the reasoning, state the assumptions, and make it clear when the decision no longer applies.

---

# 3. Relationship to Other Documents

This log operates with:

- `02-governance/APPROVAL_MATRIX.md`;
- `02-governance/DECISION_POLICY.md`;
- `02-governance/SOURCE_OF_TRUTH_POLICY.md`;
- `02-governance/CHANGE_MANAGEMENT_POLICY.md`;
- `05-operations/TASK_MANAGEMENT_POLICY.md`;
- `07-registers/ASSUMPTION_LOG.md`;
- `07-registers/RISK_REGISTER.md`;
- `ACTIVE_PROJECTS.md`;
- project definitions;
- Agent and Skill registries.

A decision may create:

- tasks;
- changes;
- risks;
- assumptions;
- budget actions;
- Agent or Skill updates;
- project status updates.

---

# 4. Definition of a Decision

A decision is an authorized choice among alternatives that affects:

- project direction;
- resources;
- budget;
- ownership;
- scope;
- architecture;
- business rules;
- permissions;
- deployment;
- Agent or Skill design;
- public commitments;
- operating policy;
- risk acceptance;
- prioritization.

Not every preference or conversation statement requires a formal decision record.

Formal recording is appropriate when the choice:

- materially changes work;
- affects several people or systems;
- creates cost or risk;
- may later be questioned;
- replaces an earlier instruction;
- requires implementation or enforcement.

---

# 5. Decision Types

## Strategic Decision

Affects long-term direction, portfolio priorities, ownership, or organizational design.

Examples:

- making Atlas the first major project to recover;
- choosing Amo OS as shared infrastructure;
- pausing a commercial project.

## Project Decision

Affects one project’s scope, milestone, launch, roles, or delivery.

## Technical Decision

Affects architecture, framework, database, deployment provider, integration, or major implementation method.

## Financial Decision

Affects capital allocation, debt repayment, budget, spending, pricing, revenue share, or financial controls.

## Product Decision

Affects features, target users, workflows, launch scope, or product positioning.

## Design Decision

Affects branding, visual direction, interaction, layouts, motion, or creative style.

## Governance Decision

Affects policies, authority, data access, oversight, or organizational controls.

## Agent Decision

Affects Agent creation, scope, authority, tools, supervision, restriction, or retirement.

## Skill Decision

Affects Skill creation, version, usage, replacement, restriction, or retirement.

## Operational Decision

Affects workflows, task priorities, schedules, tools, notifications, or reviews.

## Incident Decision

Made during containment, recovery, communication, or closure.

---

# 6. Decision Impact Levels

## D0 — Emergency

Must be made immediately to prevent serious harm.

Examples:

- pause a compromised system;
- revoke access;
- stop an automation;
- freeze affected financial operations.

## D1 — Critical

Affects money, security, privacy, ownership, production, or major project survival.

## D2 — Major

Affects project scope, architecture, budget, launch, or several connected components.

## D3 — Moderate

Affects a contained feature, workflow, tool, or operating process.

## D4 — Minor

Low-risk choice with limited organizational effect.

The impact level determines:

- required authority;
- evidence depth;
- review;
- communication;
- whether a formal record is mandatory.

---

# 7. Decision Statuses

Every recorded decision should use one current status.

## Proposed

A choice has been identified but not decided.

## Evaluating

Options and evidence are being reviewed.

## Pending Approval

A recommendation exists and awaits authorized approval.

## Approved

The decision has been authorized but may not yet be implemented.

## Active

The decision is currently governing work.

## Active with Conditions

The decision applies only while stated conditions remain true.

## Experimental

The decision is being tested for a defined period or scope.

## Under Review

New evidence or changed conditions require reevaluation.

## Suspended

Temporarily not applied.

## Reversed

The decision was intentionally undone.

## Superseded

A newer decision replaced it.

## Rejected

The proposed option was not approved.

## Expired

The decision’s time or condition ended.

## Completed

The decision was implemented and no longer requires ongoing governance.

---

# 8. Decision IDs

Every meaningful decision should receive a unique ID.

Recommended format:

```text
DEC-<DOMAIN>-<NUMBER>
```

Examples:

```text
DEC-ORG-001
DEC-ATLAS-004
DEC-FIN-003
DEC-AGENT-007
DEC-SEC-002
```

For incident decisions:

```text
DEC-INC-2026-001
```

Decision IDs must not be reused.

---

# 9. Decision Title Standard

Decision titles should state the actual choice.

Strong examples:

- Use GitHub as the authoritative code source;
- Recover Atlas before other project repositories;
- Keep protected operational capital separate from available cash;
- Delay paid project-management software until workflows are tested;
- Begin Agents in recommendation-only mode.

Weak examples:

- GitHub;
- Atlas discussion;
- Money issue;
- Agent plan;
- Final choice.

---

# 10. Mandatory Decision Fields

Every material decision should contain:

## Decision ID

Unique identifier.

## Title

Clear statement of the choice.

## Decision Type

Strategic, financial, technical, and so on.

## Impact Level

D0–D4.

## Status

Current lifecycle state.

## Decision Statement

Exactly what was approved, rejected, suspended, or selected.

## Context

The situation requiring a choice.

## Reason

Why the selected option was preferred.

## Decision Authority

Who was authorized to decide.

## Decision Owner

Who is responsible for ensuring implementation and review.

## Date Decided

When the decision became approved.

## Effective Date

When it begins governing work.

## Options Considered

Realistic alternatives.

## Evidence

Sources, calculations, tests, reports, or observations supporting the choice.

## Assumptions

Important unverified conditions used.

## Risks

Important risks created or accepted.

## Affected Areas

Projects, tasks, Agents, Skills, tools, data, budgets, or people affected.

## Required Actions

What must happen because of the decision.

## Review Trigger

What condition or date requires review.

## Related Records

Tasks, changes, assumptions, risks, incidents, or project files.

---

# 11. Optional Decision Fields

A decision may also include:

- expected value;
- expected cost;
- reversibility;
- confidence level;
- dissenting view;
- implementation status;
- communication requirements;
- rollback plan;
- expiry date;
- customer impact;
- legal or privacy impact;
- comparison score;
- outcome after implementation;
- lessons learned.

---

# 12. Decision Statement Standard

The decision statement should be direct.

Weak:

> GitHub seems like a good option.

Strong:

> GitHub will become the authoritative source for all Amo OS software repositories. Every recovered repository must be transferred to an owner-controlled organization or account before production work continues.

The statement should avoid ambiguity about what is active.

---

# 13. Context Standard

Context should explain:

- what problem existed;
- why a decision was required;
- what was at stake;
- what constraint applied.

It should not repeat the entire project history.

Example:

> Several project repositories currently exist on another person’s device or account, creating continuity and ownership risk.

---

# 14. Reasoning Standard

Decision reasoning should identify the strongest factors.

Possible factors:

- safety;
- financial value;
- simplicity;
- speed;
- owner control;
- reversibility;
- customer value;
- compatibility;
- strategic importance;
- cost of delay;
- evidence quality.

Reasoning should distinguish fact from assumption.

---

# 15. Options Considered

Important decisions should record at least the realistic alternatives.

For each option, note where useful:

- advantage;
- disadvantage;
- cost;
- risk;
- reversibility.

Do not add meaningless alternatives only to make the analysis appear complete.

---

# 16. Recommended Option

When an Agent or adviser prepares a decision, it should identify:

- recommended option;
- why it is strongest;
- confidence;
- main risk;
- what evidence could change the recommendation.

The recommendation is not the final decision unless the Agent has the correct authority.

---

# 17. Decision Authority

Authority should be determined through:

- `02-governance/APPROVAL_MATRIX.md`;
- financial limits;
- project ownership;
- data authority;
- Agent authority;
- emergency authority.

Creating analysis does not create decision authority.

An Agent may recommend a decision while the Owner remains the final authority.

---

# 18. One Decision Owner Rule

Every active decision should have one Decision Owner.

The Decision Owner is responsible for:

- implementation tracking;
- updating affected sources;
- communicating the decision;
- monitoring review triggers;
- reopening the decision when assumptions fail.

The Decision Owner is not necessarily the person who approved it.

---

# 19. Evidence Standard

Evidence may include:

- financial calculations;
- repository audit;
- customer feedback;
- user testing;
- operational metrics;
- project status;
- market research;
- security findings;
- expert review;
- incident evidence;
- tool comparison.

Evidence should record:

- source;
- date;
- reliability;
- limitations.

---

# 20. Assumptions

Every material unverified belief affecting the decision should be listed.

Examples:

- a project remains strategically important;
- the destination environment will satisfy verified development requirements;
- a provider will support required APIs;
- a customer segment will pay for the service;
- current cash figures remain accurate.

Important assumptions should also enter `07-registers/ASSUMPTION_LOG.md`.

---

# 21. Confidence Level

Recommended confidence levels:

## High

Strong, current evidence with limited uncertainty.

## Medium

Reasonable evidence, but important uncertainty remains.

## Low

Decision is necessary, but evidence is weak or conditions are changing.

## Experimental

The purpose is to gather evidence rather than make a permanent commitment.

Low confidence does not always mean the decision should be delayed.

It may mean:

- reduce scope;
- make it reversible;
- limit budget;
- set an early review.

---

# 22. Reversibility

Decisions should classify reversibility as:

- Easy to Reverse;
- Moderately Reversible;
- Difficult to Reverse;
- Irreversible.

Low-confidence, difficult-to-reverse decisions require stronger evidence and approval.

---

# 23. Expected Value

Where useful, record the expected value through:

- revenue;
- time saved;
- cost avoided;
- risk reduction;
- user benefit;
- deployment speed;
- strategic leverage;
- owner workload reduction.

The decision should later be reviewed against actual outcome where practical.

---

# 24. Cost and Resource Effect

Record potential effect on:

- budget;
- protected capital;
- subscriptions;
- development time;
- team capacity;
- Agent usage;
- infrastructure;
- opportunity cost.

Cost should not be hidden inside technical or design language.

---

# 25. Risk Acceptance

When a decision accepts a known risk, record:

- risk;
- reason for acceptance;
- limits;
- owner;
- mitigation;
- review trigger.

Critical risk acceptance normally requires Owner authority.

Accepted risk should also remain visible in `07-registers/RISK_REGISTER.md`.

---

# 26. Decision Conditions

Conditional decisions should state:

- condition;
- duration;
- threshold;
- automatic expiry;
- required review.

Example:

> Use Dropbox as a secondary archive only if it provides a clearly separate backup role from Google Drive. Review after the first full backup test.

---

# 27. Experimental Decisions

Experimental decisions should include:

- test scope;
- duration;
- budget;
- success metrics;
- failure metrics;
- rollback;
- review date.

At the review point, choose:

- adopt;
- modify;
- extend;
- reject;
- reverse.

Experimental decisions must not silently become permanent.

---

# 28. Emergency Decisions

Emergency decisions may be made rapidly under `01-constitution/EMERGENCY_AUTHORITY.md`.

They should be recorded as soon as practical with:

- incident ID;
- authority;
- reason;
- action;
- impact;
- expiry;
- follow-up review.

Temporary emergency decisions should not remain active indefinitely.

---

# 29. Decision Implementation

After approval, create or update:

- implementation tasks;
- change requests;
- project definitions;
- policies;
- budgets;
- Agent or Skill records;
- communications;
- monitoring.

A decision is not implemented merely because it is recorded.

---

# 30. Implementation Status

Possible implementation statuses:

- Not Started;
- In Progress;
- Partially Implemented;
- Implemented;
- Verified;
- Failed;
- Rolled Back;
- No Implementation Required.

The Decision Log may link to task records instead of duplicating detailed execution.

---

# 31. Source-of-Truth Update

After a decision, identify which official records must change.

Examples:

- project definition;
- current state;
- business rules;
- active projects;
- Agent Registry;
- Skill Registry;
- Tool Register;
- Approval Matrix;
- budget;
- task backlog.

A decision that conflicts with unchanged official documents creates operational ambiguity.

---

# 32. Decision Communication

Affected people and systems should receive:

- what was decided;
- why;
- effective date;
- action required;
- what changed;
- where the official source exists.

Communication detail should match the audience.

The Owner should not receive unnecessary implementation noise after making the decision.

---

# 33. Decision Review Triggers

A decision should be reviewed when:

- a key assumption is disproven;
- cost exceeds expectations;
- risk increases;
- a project milestone changes;
- new evidence appears;
- the provider or tool changes;
- customer response differs from expectations;
- a deadline or condition expires;
- an incident occurs;
- a better alternative becomes available;
- the Owner requests review.

---

# 34. Review Dates

Use a specific review date when:

- the decision is experimental;
- costs recur;
- evidence is incomplete;
- the environment changes quickly;
- the decision depends on a temporary condition.

Use a condition trigger when calendar timing is not meaningful.

Example:

> Review after the first month of active Agent usage.

---

# 35. Decision Review Outcomes

A reviewed decision may be:

- Confirmed;
- Modified;
- Expanded;
- Restricted;
- Suspended;
- Reversed;
- Superseded;
- Expired;
- More Evidence Required.

The review result should preserve the previous history.

---

# 36. Decision Reversal

When reversing a decision, record:

- original decision;
- reason;
- new evidence;
- impact;
- rollback or transition;
- affected tasks and sources;
- replacement decision if one exists.

Reversal is not automatically a failure.

It may represent correct adaptation to new evidence.

---

# 37. Superseded Decisions

Use `Superseded` when a newer decision replaces the old one.

The old record should link to:

- new Decision ID;
- effective date;
- migration or transition notes.

Do not delete old decisions simply because they changed.

---

# 38. Conflicting Decisions

When two active decisions conflict:

1. identify both records;
2. compare authority and effective date;
3. inspect scope;
4. suspend unsafe execution;
5. escalate to the correct authority;
6. issue a clarifying or superseding decision;
7. update affected sources.

Agents must not choose silently between conflicting decisions.

---

# 39. Decision Hierarchy

When decisions conflict, consider:

1. foundational governance;
2. Owner decision;
3. approved project definition;
4. delegated executive decision;
5. Project Manager decision;
6. specialist recommendation;
7. task-level choice.

A lower-level decision cannot override higher authority outside its delegated scope.

---

# 40. No Chat-Only Decision Rule

Important decisions must not remain only in:

- chat history;
- voice messages;
- temporary prompts;
- personal memory;
- untracked meetings.

After approval, use:

`promote-chat-decisions-to-source-of-truth`

to update the Decision Log and affected files.

---

# 41. No Repeated Decision Rule

Before asking the Owner to decide, check:

- Decision Log;
- project definition;
- current state;
- change register;
- previous approvals;
- relevant assumptions.

Do not reopen a settled decision unless:

- conditions changed;
- evidence changed;
- review is due;
- implementation exposed a problem.

---

# 42. Decision Brief Template

Before a major decision, use:

```text
DECISION BRIEF

Decision required:
Context:
Why now:

Options:
1. ...
2. ...
3. ...

Recommendation:
Reason:
Expected value:
Cost:
Main risk:
Reversibility:
Confidence:

Owner authority required:
Action after approval:
Review trigger:
```

---

# 43. Full Decision Record Template

```text
Decision ID:
Title:
Decision type:
Impact level:
Status:

Decision statement:
Context:
Reason:
Decision authority:
Decision owner:

Date decided:
Effective date:
Expiry or review date:

Options considered:
Recommended option:
Evidence:
Assumptions:
Confidence:
Expected value:
Cost:
Risks accepted:
Reversibility:

Affected projects:
Affected tasks:
Affected Agents:
Affected Skills:
Affected tools:
Affected data or permissions:
Affected source-of-truth files:

Required actions:
Implementation status:
Communication:
Review trigger:

Related decisions:
Related assumptions:
Related risks:
Related changes:
Related incidents:

Review outcome:
Superseded by:
Final notes:
```

---

# 44. Compact Decision Record

For moderate, reversible decisions:

```text
Decision ID:
Decision:
Reason:
Authority:
Status:
Affected area:
Required action:
Review when:
```

D1 and D2 decisions should normally use the full record.

---

# 45. Decision Summary Table

Recommended central table:

| Decision ID | Decision | Type | Impact | Status | Authority | Effective Date | Owner | Review Trigger |
|---|---|---|---|---|---|---|---|---|

The detailed records may appear below the table or in separate files.

---

# 46. Initial Decision Records

The following decisions have already emerged from the Amo OS foundation work.

They should be treated as Active Draft decisions until final packaging and approval.

---

## DEC-ORG-001 — Build Amo OS Before Broad Agent Activation

### Type

Strategic and Governance Decision

### Impact

D2 — Major

### Status

Active with Conditions

### Decision Statement

Complete the core Amo OS governance, operating protocols, registries, templates, Agent specifications, and Skills before granting broad authority to operational Agents.

### Reason

Agents without clear governance would create duplicated work, unclear permissions, excessive questions, hidden risk, and inconsistent outputs.

### Authority

Amo.

### Assumptions

- upfront governance will reduce later rework;
- the foundation remains practical and does not become unlimited documentation.

### Review Trigger

Review after Foundation v1 is packaged or if documentation begins delaying more valuable implementation.

---

## DEC-ORG-002 — Amo Retains Final Human Authority

### Type

Governance Decision

### Impact

D1 — Critical

### Status

Active

### Decision Statement

Amo retains final authority to inspect, pause, restrict, correct, replace, or retire any Agent, Skill, automation, project, or connected system.

### Reason

This preserves human control, accountability, safety, and ownership.

### Authority

Amo.

### Review Trigger

Foundational constitutional change only.

---

## DEC-ORG-003 — Agents Begin with Limited Authority

### Type

Agent and Governance Decision

### Impact

D1 — Critical

### Status

Active

### Decision Statement

New Agents must begin in read-only, recommendation, preparation, or restricted experimental modes before receiving reversible execution authority.

### Reason

Real performance must be proven before expanding access or autonomy.

### Review Trigger

After the Agent passes testing and an early real-usage review.

---

## DEC-ORG-004 — Use Skills for Repeated Procedures

### Type

Operational Decision

### Impact

D2 — Major

### Status

Active

### Decision Statement

Repeated procedures should be standardized as reusable Skills rather than copied prompts or separate Agents unless multi-step ownership and ongoing judgment justify an Agent.

### Reason

This reduces duplication, cost, inconsistency, and maintenance complexity.

### Review Trigger

When a procedure proves too variable or strategic for a Skill alone.

---

## DEC-ORG-005 — Important Work Must Leave Chat

### Type

Governance and Continuity Decision

### Impact

D1 — Critical

### Status

Active

### Decision Statement

Approved project requirements, policies, decisions, Agent definitions, Skills, code, and critical records must be promoted into owner-controlled files or systems.

### Reason

Conversation history is not a sufficient source of truth, backup, or handoff method.

### Required Actions

- package Amo OS Foundation v1;
- create owner-controlled storage;
- version important files;
- update registries.

### Review Trigger

After repository and storage setup.

---

## DEC-DEV-001 — GitHub Will Be the Authoritative Code Source

### Type

Technical and Ownership Decision

### Impact

D1 — Critical

### Status

Approved, Not Yet Implemented

### Decision Statement

All software repositories should be recovered and maintained in an Amo-controlled GitHub account or organization.

### Reason

This provides ownership, version history, collaboration, recovery, and independence from another person’s device.

### Required Actions

- recover repositories;
- inspect history;
- push all valid branches;
- configure access;
- create backups;
- document setup.

### Review Trigger

After verified development-environment setup and repository recovery.

---

## DEC-DEV-002 — Inspect Repositories Before Major Changes

### Type

Technical Decision

### Impact

D2 — Major

### Status

Active

### Decision Statement

Codex and technical Agents must inspect the current repository, stack, existing functionality, risks, and project instructions before making substantial changes.

### Reason

This reduces duplicate components, architectural conflict, broken existing behavior, and unnecessary rewriting.

### Review Trigger

After technical workflows are tested.

---

## DEC-PROJ-001 — Separate Vision from First Release

### Type

Project and Product Decision

### Impact

D2 — Major

### Status

Active

### Decision Statement

Every active project must distinguish full vision, first operational release, future phases, launch exclusions, and stop conditions.

### Reason

Large combined visions were creating uncontrolled scope, repeated redesign, and delayed deployment.

### Review Trigger

At every major scope or launch review.

---

## DEC-PROJ-002 — Functional Completion Comes Before Cosmetic Expansion

### Type

Project and Product Decision

### Impact

D2 — Major

### Status

Active

### Decision Statement

Authentication, permissions, data flow, business logic, core workflows, testing, and recovery take priority over advanced visual polish when core functionality is incomplete.

### Reason

A strong landing page or attractive interface does not equal a working product.

### Review Trigger

When core workflows reach verified completion.

---

## DEC-PORT-001 — Atlas Is the First Major Project to Recover

### Type

Strategic Portfolio Decision

### Impact

D2 — Major

### Status

Active with Conditions

### Decision Statement

After Foundation controls and repository and data access are ready, Atlas should be the first major repository and operational system audited and recovered.

### Reason

Atlas has the highest direct financial and operational importance and contains complex accounting, identity, account, and money-flow requirements.

### Assumptions

- Atlas remains active and strategically important;
- repository and data access can be recovered;
- legal, platform, and ethical restrictions are respected.

### Review Trigger

At development-environment readiness or if financial/project circumstances materially change.

---

## DEC-PORT-002 — Current Deployment Sequence

### Type

Strategic Portfolio Decision

### Impact

D2 — Major

### Status

Active Draft

### Decision Statement

Current recommended project sequence:

1. Atlas;
2. Alireza Universe;
3. Morteza Carwash;
4. Tarane;
5. Amo OS as shared infrastructure across all stages.

Amo OS foundation work occurs before the project deployment sequence because it enables controlled execution.

### Review Trigger

Weekly portfolio review or major external opportunity.

---

## DEC-FIN-001 — Protected Capital Must Remain Separate

### Type

Financial Decision

### Impact

D1 — Critical

### Status

Active

### Decision Statement

Protected operational capital must be separated from available cash, pending funds, restricted funds, expected income, and debt obligations in all financial views and decisions.

### Reason

Combining these categories creates overspending risk and inaccurate financial decisions.

### Review Trigger

Any material change in financial position or financial-system implementation.

---

## DEC-FIN-002 — Real-Money Formulas Require Independent Review

### Type

Financial and Governance Decision

### Impact

D1 — Critical

### Status

Active

### Decision Statement

Any formula affecting real money must include visible logic, examples, edge cases, reconciliation, and independent review before production use.

### Reason

Small calculation errors may create direct financial harm.

### Review Trigger

Every material formula change.

---

## DEC-TOOLS-001 — Delay Unnecessary Tool Purchases

### Type

Financial and Operational Decision

### Impact

D3 — Moderate

### Status

Active with Conditions

### Decision Statement

Do not purchase project-management, monitoring, analytics, additional AI, advanced automation, or duplicate cloud tools before real repository and deployment needs are verified.

### Reason

Existing tools may already cover the need, and buying early creates waste and lock-in.

### Review Trigger

After environment verification, repository recovery, and workflow testing.

---

## DEC-TOOLS-002 — Select or Confirm a Password Manager Before Migration

### Type

Security and Tool Decision

### Impact

D1 — Critical

### Status

Approved, Pending Implementation

### Decision Statement

A trusted, owner-controlled password manager must be selected or confirmed before major account, repository, database, and deployment migration.

### Reason

Critical account ownership and recovery require secure centralized credential control.

### Review Trigger

Before post-environment-verification migration begins.

---

## DEC-DATA-001 — AI Memory Is Not the Source of Truth

### Type

Data and Governance Decision

### Impact

D1 — Critical

### Status

Active

### Decision Statement

Agent or assistant memory may support continuity, but current authoritative files, databases, registers, and approved records override memory.

### Reason

Memory may be incomplete, stale, or incorrectly generalized.

### Review Trigger

Foundational governance review only.

---

## DEC-DATA-002 — Maintain Project Data Separation

### Type

Data and Privacy Decision

### Impact

D1 — Critical

### Status

Active

### Decision Statement

Project-specific data, customer information, financial records, private images, and operational memory must not be transferred across projects without explicit authorization and genuine need.

### Reason

This protects privacy, confidentiality, and project integrity.

### Review Trigger

Any cross-project integration proposal.

---

## DEC-OPS-001 — One Primary Objective Per Serious Session

### Type

Operational Decision

### Impact

D3 — Moderate

### Status

Active

### Decision Statement

A serious work session should normally have one primary objective, up to two secondary actions, and one observable completion condition.

### Reason

This reduces attention fragmentation and increases meaningful completion.

### Review Trigger

After several weeks of real operating use.

---

## DEC-OPS-002 — Weekly Reviews Measure Progress, Not Activity

### Type

Operational Decision

### Impact

D3 — Moderate

### Status

Active

### Decision Statement

Weekly reviews should evaluate milestone movement, value, risk, financial health, delivery, and blocked work rather than task or message volume alone.

### Reason

High activity may hide lack of real progress.

### Review Trigger

After weekly review automation is implemented.

---

# 47. Decision Register Review

The Decision Log should be reviewed:

- during weekly review;
- before major implementation;
- before reopening settled questions;
- after a major incident;
- after assumption failure;
- during project handoff;
- before changing foundational policy.

Review should identify:

- stale decisions;
- expired conditions;
- missing implementation;
- conflicting decisions;
- review triggers reached;
- decisions requiring outcome analysis.

---

# 48. Decision Outcome Review

For major decisions, compare:

- expected value;
- actual value;
- expected cost;
- actual cost;
- expected risk;
- actual risk;
- implementation quality;
- continued relevance.

Possible lessons:

- reasoning was correct;
- evidence was weak;
- assumptions failed;
- implementation failed;
- decision remained good but conditions changed.

Do not confuse a poor implementation with a poor decision automatically.

---

# 49. Decision Metrics

Useful metrics include:

- decisions by type;
- pending approvals;
- active decisions without implementation;
- decisions reopened;
- decisions superseded;
- review triggers overdue;
- low-confidence decisions;
- experimental decisions without review;
- repeated Owner decisions;
- decisions producing incidents;
- decisions producing measurable value.

The goal is not to maximize the number of decisions recorded.

The goal is to preserve important organizational reasoning.

---

# 50. Future Decision Management Agent

A future Decision Management capability may:

- maintain this log;
- detect unrecorded decisions;
- identify conflicts;
- monitor review triggers;
- connect decisions to tasks, risks, assumptions, and changes;
- prepare decision briefs;
- identify repeated questions already decided.

It may not:

- make decisions outside delegated authority;
- alter Owner decisions;
- hide alternatives;
- present assumptions as verified facts;
- close major decisions without review.

This capability may initially belong to the Chief Executive Agent or Change Management Agent rather than requiring a separate Agent.

---

# 51. Decision Management Skill

A shared Skill should eventually be created:

`record-and-review-decision`

It should:

1. identify whether formal recording is required;
2. classify decision type and impact;
3. identify authority;
4. state the decision clearly;
5. record context, evidence, options, assumptions, and risks;
6. create implementation actions;
7. update affected sources;
8. set review trigger;
9. detect conflicts;
10. record review outcome or supersession.

---

# 52. Pre-environment-verification Decision Work

Before verified development-environment setup, Amo OS can:

- record foundational decisions;
- identify decisions pending real account or repository evidence;
- link decisions to future implementation;
- prepare Decision Brief templates;
- consolidate conflicting project choices;
- mark old prompts as superseded.

Decisions requiring repository, billing, database, or deployment verification should remain conditional where evidence is incomplete.

---

# 53. Decision Log Failure Conditions

This log has failed when:

- important choices remain only in chat;
- the Owner is repeatedly asked the same question;
- conflicting decisions remain active;
- authority is unclear;
- assumptions are hidden;
- decisions lack implementation;
- review triggers pass silently;
- old choices remain active after circumstances change;
- people cannot explain why a major direction was selected;
- a new prompt silently replaces approved requirements.

---

# 54. Final Decision Rule

Amo OS should make decisions easier to execute, review, and improve—not harder through unnecessary paperwork.

The final principle is:

> Decide clearly, record why, name the authority, act on the result, and reopen the choice only when evidence or conditions genuinely change.
