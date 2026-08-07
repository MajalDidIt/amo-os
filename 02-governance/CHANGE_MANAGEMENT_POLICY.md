# AMO OS — CHANGE MANAGEMENT POLICY

Version: 0.1  
Owner: Amo  
Authority: Foundational Change Governance Policy  
Primary Language: English  
Status: Active Draft  
Last Updated: 2026-08-04

## 1. Purpose

This policy defines how changes are proposed, analyzed, approved, implemented, tested, communicated, recorded, and reversed inside Amo OS.

It applies to changes involving:

- project requirements;
- business rules;
- user roles;
- permissions;
- scope;
- design;
- architecture;
- source code;
- databases;
- integrations;
- automations;
- Agents;
- Skills;
- budgets;
- pricing;
- deployment;
- security controls;
- documentation;
- policies;
- operating procedures.

The purpose is to prevent:

- silent scope drift;
- conflicting instructions;
- broken dependencies;
- undocumented architecture;
- accidental data loss;
- uncontrolled spending;
- endless redesign;
- old requirements remaining active;
- changes that appear small but create large operational effects.

---

# 2. Core Change Principle

Change is expected and often necessary.

However, no meaningful change should enter the organization without understanding:

- what is changing;
- why it is changing;
- who is affected;
- what it costs;
- what it may break;
- who must approve it;
- how success will be verified;
- how the previous state can be restored.

The final rule is:

> Change deliberately, preserve the truth, protect working systems, and never allow new instructions to silently erase approved decisions.

---

# 3. Definition of a Change

A change is any modification that affects an approved:

- requirement;
- workflow;
- output;
- responsibility;
- permission;
- data structure;
- technical behavior;
- cost;
- schedule;
- design;
- public commitment;
- operating rule;
- source of truth.

A change may be:

- requested;
- discovered;
- required;
- corrective;
- preventive;
- experimental;
- emergency;
- strategic.

Not every edit requires a formal change process.

The amount of control should match the impact and risk.

---

# 4. Change Categories

## Requirement Change

Modifies what the project or system must do.

Examples:

- adding a new user role;
- changing a customer workflow;
- introducing marketplace functionality;
- changing first-release scope.

## Business Rule Change

Modifies calculations, eligibility, pricing, rollover, profit sharing, account behavior, or operational logic.

## Design Change

Modifies:

- layout;
- branding;
- navigation;
- interaction;
- typography;
- animation;
- media;
- responsive behavior.

## Technical Change

Modifies:

- code;
- architecture;
- dependencies;
- infrastructure;
- APIs;
- integrations;
- database schema.

## Data Change

Modifies:

- data structures;
- records;
- retention;
- ownership;
- migration;
- access;
- reporting logic.

## Permission Change

Modifies who or what may read, create, edit, approve, export, communicate, or delete.

## Financial Change

Modifies:

- project budget;
- pricing;
- subscription;
- spending;
- revenue split;
- cost assumptions;
- financial formulas.

## Operational Change

Modifies:

- roles;
- task workflows;
- approval paths;
- Agents;
- Skills;
- notifications;
- reviews;
- automation.

## Governance Change

Modifies foundational policies, standards, authority, or organizational rules.

## Emergency Change

Temporary or urgent change required to contain serious harm.

---

# 5. Change Impact Levels

## C0 — Emergency

Required immediately to contain active serious harm.

Examples:

- disable compromised integration;
- revoke exposed credentials;
- stop destructive automation;
- isolate corrupted database.

## C1 — Critical

High-impact change affecting money, security, privacy, production, customer safety, or essential business rules.

## C2 — Major

Meaningful change affecting project scope, architecture, roles, budget, launch plan, or several connected components.

## C3 — Moderate

Contained change affecting one feature, workflow, design area, tool, or process.

## C4 — Minor

Low-risk correction with limited effect.

Examples:

- typo;
- nonfunctional wording clarification;
- small visual adjustment;
- documentation correction.

---

# 6. Standard Change Workflow

```text
Change proposed or discovered
→ Classify type and impact
→ Check current source of truth
→ Analyze value, cost, risk, and dependencies
→ Identify required approval
→ Approve, reject, defer, or request evidence
→ Create implementation task
→ Back up affected systems where required
→ Implement in controlled scope
→ Test and review
→ Update authoritative sources
→ Communicate affected changes
→ Monitor
→ Close or roll back
```

---

# 7. Change Request Requirement

C1–C3 changes should normally have a recorded change request.

A change request should include:

## Change ID

Unique identifier.

Recommended format:

```text
CHG-<PROJECT>-<NUMBER>
```

Examples:

```text
CHG-ATLAS-001
CHG-AMOOS-012
CHG-TARANE-007
```

## Title

Short description.

## Requested By

Person, Agent, role, customer, incident, or review.

## Change Type

Requirement, design, technical, financial, and so on.

## Current State

What is currently approved or operating?

## Proposed State

What should replace it?

## Reason

Why is the change needed?

## Expected Value

What benefit should result?

## Impact

What projects, roles, files, systems, users, costs, or deadlines may be affected?

## Risks

What could go wrong?

## Reversibility

Can it be rolled back?

## Approval

Who must decide?

## Validation

How will success be proven?

---

# 8. Change Sources

Changes may originate from:

- Owner request;
- customer feedback;
- user testing;
- Project Manager;
- Agent recommendation;
- Skill failure;
- Codex discovery;
- financial review;
- security finding;
- deployment failure;
- incident;
- provider update;
- legal or compliance requirement;
- market evidence;
- lessons learned.

The source of a change does not determine its approval automatically.

---

# 9. Existing Source Check

Before accepting a change, identify:

- current approved requirement;
- current business rule;
- current implementation;
- relevant decision;
- active project scope;
- affected source of truth;
- older conflicting prompts or documents.

A change must not be evaluated only against memory or the latest conversation.

---

# 10. Change Justification

A change should answer:

- What problem does it solve?
- Is the problem real?
- Is the change necessary now?
- Can a simpler option solve it?
- Does it support the current project milestone?
- Does it increase value more than complexity?
- What happens if it is not made?

Changes without a clear reason should normally be deferred.

---

# 11. Value Analysis

Evaluate possible value through:

- revenue;
- customer benefit;
- time saved;
- cost reduction;
- risk reduction;
- quality improvement;
- usability;
- security;
- strategic leverage;
- operational simplicity.

A visually exciting change is not automatically high value.

---

# 12. Cost Analysis

Change cost may include:

- development time;
- design time;
- testing;
- migration;
- tool costs;
- infrastructure;
- maintenance;
- support;
- documentation;
- training;
- opportunity cost;
- delay to higher priorities.

Small-looking changes may create large hidden costs.

---

# 13. Dependency Analysis

Before approval, identify affected:

- tasks;
- milestones;
- user roles;
- business rules;
- databases;
- APIs;
- reports;
- financial logic;
- Agents;
- Skills;
- documentation;
- backups;
- deployments;
- external providers.

Changes to shared components require broader review.

---

# 14. Risk Analysis

Relevant risk categories include:

- Financial;
- Security;
- Privacy;
- Legal;
- Customer;
- Production;
- Reputation;
- Data Integrity;
- Continuity;
- Scope;
- Performance;
- Accessibility;
- Provider Lock-In.

High-risk changes require stronger approval, evidence, and rollback.

---

# 15. Reversibility Classification

## Fully Reversible

Can return to the previous state with low cost and low risk.

## Partially Reversible

Can be rolled back, but some data, customer behavior, or cost may remain.

## Difficult to Reverse

Requires migration, customer communication, or major rework.

## Irreversible

Cannot practically restore the previous state.

Less reversible changes require stronger evidence and approval.

---

# 16. Change Approval Authority

Approval depends on impact.

## C4 — Minor

May be approved by the responsible Project Manager or authorized contributor.

## C3 — Moderate

Normally requires Project Manager approval and relevant review.

## C2 — Major

Normally requires Chief Executive Agent recommendation and Owner or delegated authority approval.

## C1 — Critical

Requires Owner approval and relevant specialist or independent review.

## C0 — Emergency

May use emergency authority for reversible containment, followed by immediate review and formal recording.

No Agent may approve its own permission increase, budget increase, or removal of oversight.

---

# 17. Owner Approval Required

Owner approval is normally required for changes involving:

- project mission;
- major scope;
- ownership;
- protected capital;
- material budget increase;
- pricing commitments;
- financial formulas with real-money impact;
- production-data deletion;
- public commitments;
- customer-data use;
- major permission expansion;
- permanent project closure;
- foundational governance;
- critical provider migration.

---

# 18. Change Outcomes

A proposed change may be:

- Approved;
- Approved with Conditions;
- Approved as Experiment;
- More Evidence Required;
- Deferred;
- Rejected;
- Superseded;
- Emergency Temporary Change.

The decision and reason should be recorded.

---

# 19. Experimental Changes

A change may be approved as an experiment when:

- uncertainty is meaningful;
- the test is cheap;
- scope is controlled;
- risk is limited;
- success metrics exist;
- duration is defined;
- rollback exists.

Experimental changes must not silently become permanent.

At the review point, choose:

- adopt;
- extend;
- modify;
- reject;
- roll back.

---

# 20. Change Freeze

A change freeze may be declared during:

- production release preparation;
- financial-period closure;
- database migration;
- security incident;
- backup or recovery operation;
- major customer launch.

During a freeze, only:

- critical fixes;
- approved release changes;
- emergency containment;

may proceed.

The freeze should define:

- scope;
- start;
- end;
- authority;
- exceptions.

---

# 21. Scope Change

A scope change modifies what the project promises to deliver.

Scope change analysis must identify:

- added requirements;
- removed requirements;
- changed completion criteria;
- budget effect;
- timeline effect;
- dependency effect;
- monetization effect;
- risk effect.

No one may silently remove approved requirements to improve completion status.

---

# 22. Scope Expansion Warning

A warning should appear when:

- launch features continue growing;
- future-phase ideas enter current development;
- design polish blocks core functionality;
- several new roles are introduced;
- marketplace, payments, AI, and automation are added together;
- a prototype becomes a flagship build without validation.

Recommended warning:

> Scope warning: This change may improve the full vision but delays the approved first operational release.

---

# 23. Scope Reduction

Scope may be reduced to:

- deploy sooner;
- lower risk;
- fit budget;
- validate demand;
- simplify maintenance;
- protect project survival.

Scope reduction must record:

- removed items;
- reason;
- expected effect;
- Owner or authorized approval;
- backlog or rejection status;
- updated completion criteria.

---

# 24. Requirement Versioning

Approved requirement sets should have versions.

Example:

```text
Atlas Requirements v1.0
Atlas Requirements v1.1
Atlas Requirements v2.0
```

Changes should identify:

- previous requirement;
- new requirement;
- reason;
- effective version;
- affected tasks;
- migration or implementation notes.

Old requirements should be marked Superseded rather than remaining silently active.

---

# 25. Business Rule Changes

Business rule changes require special care because they may affect:

- calculations;
- historical reports;
- transactions;
- user eligibility;
- pricing;
- profit;
- account behavior;
- automation;
- customer expectations.

Before implementation:

1. document the old rule;
2. document the new rule;
3. define effective date;
4. determine historical treatment;
5. test examples and edge cases;
6. update reports and documentation;
7. obtain independent review where money is affected.

---

# 26. Financial Formula Changes

Any change to a financial formula should include:

- visible old formula;
- visible new formula;
- sample calculations;
- edge cases;
- rounding behavior;
- historical impact;
- reconciliation plan;
- independent reviewer;
- rollback or correction method.

No production financial formula should change through an undocumented interface edit alone.

---

# 27. Design Changes

Design changes should identify:

- user problem;
- affected audience;
- screen or component;
- responsive impact;
- accessibility impact;
- performance impact;
- required assets;
- implementation cost.

Design changes should not be approved only because they appear more creative.

They should improve:

- clarity;
- emotion;
- brand;
- usability;
- conversion;
- trust;
- differentiation.

---

# 28. Creative Change Control

For video, images, and media, changes should preserve:

- source quality;
- proportions;
- face integrity where required;
- platform dimensions;
- concept;
- pacing;
- visual hierarchy;
- final export quality.

New effects should not be added without understanding their role in the creative result.

---

# 29. Architecture Changes

Architecture changes require documentation of:

- current architecture;
- proposed architecture;
- reason;
- affected systems;
- migration;
- compatibility;
- cost;
- performance;
- security;
- rollback;
- provider dependence.

A new technology should not be introduced merely because it is fashionable.

---

# 30. Dependency Changes

Adding, removing, or upgrading a dependency should evaluate:

- compatibility;
- security;
- license;
- maintenance;
- bundle size;
- performance;
- provider stability;
- migration cost;
- alternatives.

Critical dependency changes require testing and version control.

---

# 31. Database Changes

Database changes should include:

- migration file;
- backup;
- test execution;
- data-preservation plan;
- permission review;
- index and constraint review;
- rollback or recovery path;
- application compatibility;
- production validation.

Manual undocumented schema changes are prohibited.

---

# 32. Data Migration Changes

Data migration should define:

- source;
- destination;
- mapping;
- transformation;
- validation;
- rejected records;
- duplication prevention;
- privacy controls;
- rollback;
- reconciliation.

Migration is not complete until data integrity is verified.

---

# 33. Permission Changes

Permission changes should define:

- role;
- current authority;
- proposed authority;
- reason;
- data affected;
- actions allowed;
- duration;
- risk;
- revocation method.

Permission expansion requires stronger review than permission reduction.

Emergency restrictions may be applied under emergency authority.

---

# 34. Agent Changes

Changes to an Agent may affect:

- mission;
- tools;
- memory;
- scope;
- budget;
- permissions;
- supervisor;
- metrics;
- status.

Material Agent changes should update:

- `AGENT_SPEC.md`;
- Agent Registry;
- change log;
- test cases;
- review date.

An Agent may recommend but not approve its own authority expansion.

---

# 35. Skill Changes

Skill changes should update:

- version;
- trigger;
- procedure;
- tools;
- output;
- validation;
- examples;
- compatibility;
- change log.

Breaking changes require a major version update.

Affected Agents and projects should be notified.

---

# 36. Automation Changes

Automation changes must define:

- trigger;
- changed behavior;
- data affected;
- permissions;
- retries;
- cost;
- failure behavior;
- duplicate risk;
- pause control;
- test plan.

High-impact automation changes should first run in:

- simulation;
- dry-run;
- staging;
- limited scope.

---

# 37. Integration Changes

Integration changes should evaluate:

- authentication;
- permissions;
- data mapping;
- rate limits;
- provider changes;
- retries;
- cost;
- security;
- disconnect behavior;
- fallback.

Changes to external providers may affect functionality beyond the immediate integration.

---

# 38. Budget Changes

A budget change request should include:

- current approved budget;
- actual spending;
- remaining amount;
- requested increase or reduction;
- reason;
- expected value;
- alternatives;
- stop condition;
- funding source.

Budget changes must not be hidden inside technical or design requests.

---

# 39. Pricing Changes

Pricing changes should analyze:

- target customer;
- value;
- cost;
- margin;
- current commitments;
- customer communication;
- billing system;
- existing subscriptions;
- effective date;
- exceptions.

Pricing changes should not accidentally alter existing customer agreements.

---

# 40. Deployment Changes

Changes to production deployment should identify:

- version;
- affected services;
- expected behavior;
- test status;
- migration status;
- backup;
- rollback;
- monitoring;
- release communication.

Production promotion requires post-deployment verification.

---

# 41. Documentation Changes

Documentation must be updated when a change affects:

- user behavior;
- setup;
- architecture;
- business rules;
- roles;
- permissions;
- financial logic;
- deployment;
- recovery;
- Agent or Skill usage.

A change is incomplete when implementation and documentation conflict.

---

# 42. Change Tasks

Approved changes should create one or more tasks with:

- Change ID;
- implementation owner;
- affected project;
- completion condition;
- reviewer;
- evidence;
- rollback requirement;
- source updates.

The change request decides what should change.

The task system controls execution.

---

# 43. Implementation Preparation

Before implementing a C1–C3 change:

- confirm approval;
- confirm current version;
- create backup where required;
- identify affected files and data;
- define tests;
- define rollback;
- notify affected roles;
- avoid unrelated changes.

---

# 44. Change Isolation

Where practical, implement changes through:

- feature branch;
- feature flag;
- staging environment;
- limited user group;
- test database;
- project adapter;
- temporary Agent;
- controlled experiment.

Isolation reduces the blast radius of failure.

---

# 45. Change Testing

Testing should match impact.

## C4

Basic review or automated check.

## C3

Relevant functional and regression tests.

## C2

Broader integration, role, mobile, performance, and operational tests.

## C1

Independent review, security or financial validation, backup, rollback, and production monitoring.

## C0

Contain first, then test and review before returning to normal operation.

---

# 46. Regression Testing

A change should verify not only the new behavior but also important existing behavior.

Regression areas may include:

- authentication;
- permissions;
- financial totals;
- mobile layout;
- data storage;
- reports;
- integrations;
- notifications;
- deployment;
- backups.

---

# 47. Change Review

The reviewer should compare:

- approved request;
- implemented result;
- evidence;
- tests;
- known limitations;
- affected sources;
- rollback status;
- communication status.

Possible outcomes:

- Approved;
- Approved with Warnings;
- Changes Required;
- Failed;
- Rollback Recommended;
- Independent Review Required.

---

# 48. Change Completion

A change is complete only when:

- implementation passes review;
- affected sources of truth are updated;
- tasks are closed;
- documentation is updated;
- relevant roles are informed;
- monitoring is active where needed;
- known limitations are recorded;
- rollback materials are preserved;
- old instructions are superseded.

---

# 49. Change Communication

Affected participants should receive:

- what changed;
- why;
- effective date;
- affected workflows;
- required action;
- limitations;
- support or rollback process.

The Owner should receive an executive summary for major changes.

---

# 50. Change Monitoring

After a meaningful change, monitor:

- errors;
- performance;
- financial results;
- customer complaints;
- user behavior;
- permission failures;
- data inconsistency;
- automation retries;
- infrastructure cost.

Monitoring duration should match risk.

---

# 51. Change Rollback

Rollback should occur when:

- critical tests fail;
- financial logic is wrong;
- data integrity is threatened;
- permissions break;
- customer harm occurs;
- production becomes unstable;
- change value does not justify risk.

Rollback should preserve evidence and create an incident or lesson when meaningful.

---

# 52. Failed Change

A failed change should record:

- expected result;
- actual result;
- failure point;
- impact;
- containment;
- rollback;
- root cause;
- next recommendation;
- lesson.

Failure should not be hidden by immediately replacing the change without recording what happened.

---

# 53. Emergency Changes

Emergency changes may bypass parts of the normal sequence only to contain harm.

They must still include, as soon as practical:

- Change ID;
- incident link;
- authority;
- action;
- reason;
- affected systems;
- evidence;
- review;
- expiration;
- permanent fix or rollback.

Temporary emergency changes should not remain indefinitely.

---

# 54. Policy Changes

Changes to foundational governance require:

- explicit reason;
- conflict analysis;
- Owner approval;
- version update;
- change log;
- affected document review;
- Agent and Skill compatibility review.

A lower-level project requirement cannot silently override foundational governance.

---

# 55. Change Freeze Exceptions

During a freeze, exceptions should be limited to:

- emergency containment;
- critical defect correction;
- approved release blocker;
- legally required action.

Every exception should be recorded and reviewed.

---

# 56. No Verbal-Only Change Rule

Important changes should not exist only in:

- conversation;
- voice message;
- meeting memory;
- informal chat;
- isolated prompt.

After discussion, the approved change must be promoted into the correct source of truth.

---

# 57. Old Instruction Control

After a change:

- update official documents;
- mark old files Superseded;
- update prompts and templates;
- update Agent and Skill versions;
- remove outdated operational instructions;
- preserve history where useful.

Old instructions should not remain active because someone has an outdated copy.

---

# 58. Change Register

A central file named:

`07-registers/CHANGE_REGISTER.md`

should record meaningful changes.

Recommended fields:

| Change ID | Project | Type | Impact | Status | Requested By | Approved By | Effective Date | Rollback Available |
|---|---|---|---|---|---|---|---|---|

Possible statuses:

- Proposed;
- Evaluating;
- Approved;
- Experimental;
- Implementing;
- Review Ready;
- Completed;
- Rolled Back;
- Rejected;
- Deferred;
- Superseded.

---

# 59. Change Metrics

Useful metrics include:

- changes by project;
- approval time;
- implementation time;
- rollback rate;
- failed-change rate;
- scope-growth rate;
- emergency-change count;
- changes without documentation;
- changes creating incidents;
- rework;
- cost impact.

A high change count may indicate innovation—or unstable requirements.

Interpret metrics with context.

---

# 60. Change Audit

The Internal Auditor may review whether:

- changes were approved correctly;
- impact was analyzed;
- old instructions were superseded;
- financial and permission changes received proper review;
- emergency changes expired;
- tests passed;
- documentation was updated;
- scope drift occurred;
- rollback was available.

---

# 61. Change Management Skill

A shared Skill should eventually be created:

`manage-controlled-change`

It should:

1. identify proposed change;
2. classify type and impact;
3. locate current source of truth;
4. analyze value, cost, risk, and dependencies;
5. identify approval;
6. create change record;
7. create implementation tasks;
8. verify backup and rollback;
9. route review;
10. update sources and communicate completion.

---

# 62. Future Change Manager Agent

A future Change Manager Agent may:

- maintain change records;
- detect undocumented changes;
- compare requirements and implementation;
- identify affected systems;
- prepare impact analysis;
- route approvals;
- monitor change completion;
- detect expired temporary changes.

It may not:

- approve major changes independently;
- hide cost or scope impact;
- bypass Owner authority;
- remove rollback requirements;
- silently edit foundational governance.

---

# 63. Change Review Questions

Before approving a meaningful change, ask:

1. What exactly is changing?
2. Why now?
3. What problem does it solve?
4. Does it support the current milestone?
5. What will it cost?
6. What may it break?
7. Who is affected?
8. Is a simpler option available?
9. Can it be tested safely?
10. Can it be rolled back?
11. Who must approve it?
12. Which sources of truth must be updated?

---

# 64. Current Portfolio Change Defaults

Until repository recovery and technical implementation begin:

- document changes may continue as Active Drafts;
- major project direction changes should update `ACTIVE_PROJECTS.md`;
- no repository or production change should be claimed;
- work requiring unverified repository or provider access should remain deferred;
- new ideas should not displace the approved foundation sequence without clear value;
- the foundation should be packaged and reviewed before uncontrolled expansion.

---

# 65. Final Change Rule

Amo OS should remain adaptable without becoming unstable.

The final principle is:

> Change what improves the mission, understand the full impact, protect what already works, and make every approved change visible, testable, and reversible whenever possible.
