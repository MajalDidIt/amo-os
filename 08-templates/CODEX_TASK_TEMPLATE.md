# AMO OS — CODEX TASK TEMPLATE

Version: 0.1  
Owner: Amo  
Authority: Standard Repository Task and Engineering Execution Contract  
Primary Language: English  
Status: Active Draft  
Last Updated: 2026-08-04

## 1. Purpose

This template defines how meaningful software-engineering work should be assigned to Codex.

It is designed to turn an idea, complaint, feature request, design request, bug, recovery operation, or technical objective into a controlled repository task with:

- sufficient project context;
- a clear outcome;
- strict scope boundaries;
- repository inspection requirements;
- defined permissions;
- acceptance criteria;
- testing expectations;
- security controls;
- rollback requirements;
- evidence;
- beginner-readable handoff.

It exists to answer:

- Which repository should Codex work in?
- What problem is Codex solving?
- What should Codex inspect before editing?
- What is included?
- What is excluded?
- Which files and systems may change?
- What behavior must be preserved?
- What evidence proves completion?
- What should happen when tests fail?
- What may Codex decide independently?
- What requires Amo’s approval?
- How can another person continue the work?
- How can the change be reversed safely?

The purpose is to prevent:

- vague prompts producing incomplete products;
- landing pages being delivered instead of functional systems;
- unnecessary rewrites;
- deleted or damaged existing work;
- hidden assumptions;
- design changes breaking business logic;
- functionality being claimed without testing;
- unsafe database or production changes;
- requirements being silently removed;
- Codex completing code without explaining how Amo can use it.

---

# 2. Core Codex Task Principle

A Codex task is not merely a prompt.

It is an engineering execution contract containing:

- authoritative context;
- desired outcome;
- boundaries;
- implementation responsibilities;
- quality requirements;
- verification;
- evidence;
- handoff.

The final rule is:

> Give Codex enough context to understand the real system, enough freedom to solve the problem well, and enough boundaries to prevent uncontrolled or unverifiable change.

---

# 3. Relationship to Other Amo OS Documents

Every material Codex task should comply with:

- `PROJECT_DEFINITION.md`;
- `CURRENT_STATE.md`;
- `07-registers/TASK_REGISTER.md`;
- `07-registers/DECISION_LOG.md`;
- `07-registers/ASSUMPTION_LOG.md`;
- `07-registers/RISK_REGISTER.md`;
- `07-registers/CHANGE_REGISTER.md`;
- `07-registers/BACKUP_REGISTER.md`;
- `01-constitution/HUMAN_OVERRIDE_POLICY.md`;
- `05-operations/DEFINITION_OF_DONE.md`;
- `02-governance/DATA_AUTHORITY_POLICY.md`;
- `02-governance/SOURCE_OF_TRUTH_POLICY.md`;
- `06-continuity/PROJECT_HANDOFF_STANDARD.md`;
- repository-level `AGENTS.md`;
- relevant Agent and Skill specifications.

The Project Definition explains what the project is.

The Task Register identifies the work.

The Change Register governs material modifications.

This template tells Codex exactly how to execute the assigned task.

---

# 4. When to Use This Template

Use this template for:

- feature implementation;
- bug fixing;
- repository audits;
- project recovery;
- refactoring;
- database work;
- authentication and permission work;
- design implementation;
- responsive-layout changes;
- report and export improvements;
- test creation;
- performance work;
- deployment preparation;
- security hardening;
- migration;
- integration;
- documentation and handoff;
- multi-stage product improvements.

A compact version may be used for small, isolated, reversible corrections.

---

# 5. When Not to Send the Task Yet

Do not send a material implementation task when:

- the correct repository is unknown;
- ownership is unverified;
- critical local work may be uncommitted;
- current requirements have not been consolidated;
- the task would require secrets that are not safely configured;
- no backup exists before destructive migration;
- Amo has not approved a material scope or financial change;
- the first-release objective is unclear;
- conflicting requirements remain unresolved;
- the task asks Codex to guess critical business rules.

In these cases, first assign an inspection, recovery, or clarification task.

---

# 6. Task Header

```text
TASK ID:
PROJECT:
PROJECT ID:
TASK TITLE:
TASK TYPE:
PRIORITY:
IMPACT:
RISK LEVEL:
TASK OWNER:
REQUESTED BY:
REVIEWER:
REPOSITORY:
TARGET BRANCH:
ENVIRONMENT:
CREATED:
TARGET OR TRIGGER:
RELATED CHANGE ID:
RELATED BACKUP ID:
```

Recommended Task ID:

```text
TSK-<PROJECT>-<YEAR>-<NUMBER>
```

Recommended Codex execution ID:

```text
CDX-<TASK-ID>-<NUMBER>
```

---

# 7. Task Types

Classify the task using one primary type.

## Inspect

Read and report without changing files.

## Plan

Inspect the repository and prepare an implementation plan.

## Implement

Build a defined feature or workflow.

## Fix

Correct a confirmed defect.

## Refactor

Improve internal structure while preserving approved behavior.

## Recover

Preserve, transfer, repair, or reconstruct an existing project.

## Migrate

Move data, providers, frameworks, schemas, or architecture.

## Review

Evaluate code, security, quality, design, or implementation.

## Test

Create or improve automated and manual tests.

## Secure

Reduce a defined security or privacy risk.

## Optimize

Improve performance, cost, usability, or maintainability.

## Document

Create reliable technical or operating documentation.

## Deploy

Prepare or perform a controlled release.

A task may contain secondary types, but one primary purpose should remain clear.

---

# 8. Task Impact

## C1 — Critical

May affect:

- real money;
- production data;
- authentication;
- permissions;
- private data;
- repository ownership;
- major architecture;
- project recovery.

## C2 — Major

Affects several workflows, users, systems, or important product behavior.

## C3 — Moderate

Contained change to one feature, workflow, or component.

## C4 — Minor

Small reversible correction with limited impact.

Impact determines:

- review level;
- backup requirement;
- testing depth;
- approval;
- evidence;
- rollback.

---

# 9. Task Summary

Write a concise summary:

```text
The project currently [current situation].

This task must [desired change].

The result should allow [primary user] to [complete workflow or receive value].

Codex must preserve [critical existing behavior].

The task is complete only when [high-level completion condition].
```

---

# 10. Project Context

Provide only context needed to make correct implementation decisions.

Include:

- what the project is;
- target users;
- current project stage;
- main business value;
- first-release objective;
- primary user workflow;
- relevant business rules;
- major constraints;
- current known implementation state.

Example:

```text
Atlas is an operational and financial-management system for tracking
identities, platform accounts, deposits, withdrawals, events, bet legs,
bonuses, rollover, outcomes, expenses, and cycle profit.

The current priority is not visual expansion. It is reliable financial
reconciliation and simple mobile operation.
```

---

# 11. Authoritative Sources

List the files or systems Codex should treat as authoritative.

Recommended table:

| Priority | Source | Purpose | Authority |
|---|---|---|---|
| 1 | `PROJECT_DEFINITION.md` | Product requirements | Authoritative |
| 2 | Current database/schema | Operational data structure | Authoritative after verification |
| 3 | `07-registers/DECISION_LOG.md` | Approved decisions | Authoritative |
| 4 | `AGENTS.md` | Repository instructions | Authoritative |
| 5 | Existing tests | Required behavior evidence | Supporting |
| 6 | Old prompts or chats | Historical context only | Non-authoritative |

State explicitly:

> When sources conflict, do not silently choose. Report the conflict and follow the defined authority order.

---

# 12. Repository Location

```text
REPOSITORY NAME:
REPOSITORY URL OR PATH:
OWNER:
VISIBILITY:
DEFAULT BRANCH:
TARGET BRANCH:
WORKTREE OR LOCAL COPY:
LAST VERIFIED COMMIT:
```

Use `Pending Verification` where unknown.

Codex should confirm the actual repository before editing.

---

# 13. Repository Instructions

Before beginning, Codex must inspect:

- root-level `AGENTS.md`;
- nested `AGENTS.md` files relevant to the target path;
- README;
- package and dependency files;
- environment examples;
- test configuration;
- lint and formatting configuration;
- database migrations;
- deployment configuration;
- existing architecture documentation;
- recent relevant Git history.

Repository instructions closer to the edited files should be followed where they are more specific and do not conflict with higher authority.

---

# 14. Mandatory Inspect-Before-Edit Phase

Codex must not begin substantial editing immediately.

It should first inspect and report:

1. project structure;
2. application stack;
3. current relevant workflow;
4. files likely to change;
5. related tests;
6. data model;
7. authentication and permissions;
8. dependencies;
9. existing implementation that can be reused;
10. known conflicts or risks;
11. current Git state;
12. any uncertainty that affects scope.

For moderate or high-impact tasks, the inspection should produce a concise implementation plan before editing.

---

# 15. Git State Check

Before modifications, inspect:

```text
git status
git branch --show-current
git log --oneline -n 10
git remote -v
```

Where relevant, also inspect:

```text
git diff
git diff --staged
git branch --all
git tag
git submodule status
git lfs status
```

Codex must identify:

- uncommitted changes;
- unknown files;
- unrelated existing work;
- current branch;
- remote ownership;
- possible merge conflicts.

---

# 16. Existing Uncommitted Work

When uncommitted work exists:

- do not erase it;
- do not reset it;
- do not overwrite it blindly;
- distinguish it from Codex changes;
- preserve it in the working tree or an approved backup;
- report possible conflicts;
- modify only when necessary and safe.

If ownership of the existing changes is unclear, Codex should stop destructive actions and report the condition.

---

# 17. Current State

Describe what currently exists.

Include:

- implemented features;
- incomplete features;
- broken behavior;
- technical debt relevant to the task;
- design state;
- test state;
- deployment state;
- known gaps.

Do not state assumptions as confirmed facts.

Template:

```text
CONFIRMED CURRENT STATE:
- ...

BELIEVED BUT UNVERIFIED:
- ...

UNKNOWN:
- ...
```

---

# 18. Problem Statement

Use this format:

> [User or system] cannot reliably [desired action] because [confirmed cause or current limitation], resulting in [impact].

Example:

> The accountant cannot reliably understand Carwash exports because the generated spreadsheets contain raw fields without clear categories, totals, visual hierarchy, reconciliation indicators, or print formatting, resulting in manual restructuring and increased error risk.

---

# 19. Desired Outcome

Describe the user-visible and system-level result.

A strong outcome includes:

- who receives value;
- what they can do;
- how the system behaves;
- what is saved;
- what is verified;
- what remains unchanged.

Avoid implementation-only outcomes such as:

> Add three React components.

Prefer:

> The accountant can export a selected date range into a structured workbook containing clear transaction categories, reconciled totals, summary indicators, detailed records, warnings, and print-ready sheets.

---

# 20. Primary User

```text
PRIMARY USER:
MAIN NEED:
CORE ACTION:
SUCCESS RESULT:
DEVICE OR ENVIRONMENT:
```

When several users exist, state which one controls this task’s decisions.

---

# 21. User Story

Use:

> As a [user], I need to [action], so that [practical outcome].

For larger tasks, include several user stories but identify one primary story.

---

# 22. End-to-End Workflow

Define the complete workflow affected by the task.

```text
TRIGGER
→ user or system action
→ validation
→ permission check
→ business logic
→ data read or write
→ result
→ confirmation or notification
→ history or audit record
→ error recovery
```

Codex must not stop at a visual shell when backend, data, permissions, or persistence are required.

---

# 23. Functional Requirements

Use numbered requirements.

Example:

```text
FR-01: The user can select an export date range.

FR-02: The system validates that the start date does not follow the end date.

FR-03: The export includes all approved transaction categories.

FR-04: Summary totals must match detailed records.

FR-05: The export records its generation time and filters.

FR-06: Existing permissions must control who can create the export.
```

Requirements should describe behavior, not preferred code structure.

---

# 24. Business Rules

List all relevant rules explicitly.

Recommended table:

| Rule ID | Rule | Source | Test Requirement |
|---|---|---|---|

Examples:

- role restrictions;
- financial formulas;
- bonus treatment;
- profit allocation;
- cancellation;
- account status;
- customer visibility;
- receipt numbering;
- file retention.

Codex must not invent a material business rule.

---

# 25. Role and Permission Requirements

For each affected role, define:

| Role | May View | May Create | May Modify | May Approve | May Delete |
|---|---|---|---|---|---|

Include:

- Owner;
- administrators;
- managers;
- workers;
- customers;
- accountants;
- shareholders;
- project-specific roles.

Permissions must be enforced in trusted application or database logic, not only hidden in the interface.

---

# 26. Data Requirements

List relevant entities and fields.

```text
ENTITY:
PURPOSE:
REQUIRED FIELDS:
RELATIONSHIPS:
SOURCE OF TRUTH:
CLASSIFICATION:
VALIDATION:
RETENTION:
```

Codex should preserve:

- primary keys;
- foreign-key relationships;
- audit fields;
- historical records;
- original versus corrected values;
- project separation.

---

# 27. Data Migration Requirements

When schema or data must change, define:

- old structure;
- new structure;
- mapping;
- default values;
- nullable fields;
- backfill;
- record-count checks;
- relationship checks;
- rollback;
- compatibility;
- deployment order.

No production migration should be performed without:

- backup;
- review;
- validation;
- rollback plan.

---

# 28. Financial Logic Requirements

For tasks affecting money, include:

- variable definitions;
- formulas;
- currency;
- rounding;
- sample calculations;
- zero and negative values;
- duplicate handling;
- cancelled or reversed records;
- historical treatment;
- reconciliation method;
- independent review.

Template:

```text
FORMULA NAME:
INPUTS:
FORMULA:
ROUNDING:
VALID RANGE:
EDGE CASES:
SOURCE:
SAMPLE:
REVIEWER:
```

Codex must not change financial behavior merely to make tests pass.

---

# 29. Design Direction

Describe desired design behavior without over-controlling implementation.

Include:

- visual personality;
- hierarchy;
- spacing;
- typography;
- component consistency;
- responsiveness;
- motion;
- imagery;
- empty states;
- loading states;
- errors;
- accessibility;
- print behavior where relevant.

Example:

> Use a clean professional financial-report style. Prioritize clarity and reconciliation over decoration. Summary values should be visible first, detailed records second, and warnings should be understandable without technical knowledge.

---

# 30. Design References

List any:

- Figma files;
- screenshots;
- existing pages;
- component libraries;
- brand guides;
- generated images;
- motion references.

State whether each is:

- exact requirement;
- directional reference;
- inspiration only;
- obsolete.

Codex should not copy conflicting references silently.

---

# 31. Responsive Requirements

Define behavior for:

- mobile;
- tablet;
- laptop;
- wide desktop;
- print where relevant.

Specify:

- navigation;
- tables;
- forms;
- cards;
- charts;
- modals;
- touch targets;
- horizontal overflow;
- sticky actions;
- text size.

For Amo’s operational projects, mobile usability is normally mandatory.

---

# 32. Accessibility Requirements

At minimum:

- semantic controls;
- keyboard access;
- visible focus;
- readable labels;
- clear validation;
- sufficient contrast;
- meaningful button names;
- touch-friendly controls;
- reduced-motion support where relevant;
- no information communicated by color alone.

---

# 33. Performance Requirements

Define measurable expectations where relevant.

Examples:

- page remains responsive with expected record volume;
- reports process within an acceptable range;
- large tables use pagination or virtualization;
- images are optimized;
- unnecessary client requests are avoided;
- loading states appear;
- expensive queries are inspected.

Avoid premature optimization outside task scope.

---

# 34. Security Requirements

Inspect and preserve:

- authentication;
- authorization;
- input validation;
- output encoding;
- session handling;
- secret management;
- file access;
- rate limiting where applicable;
- audit logging;
- database policies;
- dependency risk;
- error information exposure.

Codex must not place secrets in:

- source code;
- committed `.env` files;
- screenshots;
- logs;
- generated documentation.

---

# 35. Privacy Requirements

For personal or customer data, define:

- data collected;
- reason;
- authorized viewers;
- storage;
- retention;
- deletion;
- export;
- backup;
- third-party processing;
- test-data treatment.

Real sensitive data should not be copied into fixtures or public examples.

---

# 36. Integration Requirements

For each integration:

| Integration | Purpose | Input | Output | Authentication | Failure Behavior |
|---|---|---|---|---|---|

Codex should inspect current integrations before replacing or duplicating them.

When an external service is unavailable, define:

- fallback;
- user message;
- retry;
- queue;
- logging;
- escalation.

---

# 37. Environment Requirements

List required environments:

```text
LOCAL:
TEST:
STAGING:
PRODUCTION:
```

For each, state:

- allowed actions;
- data type;
- secrets source;
- database;
- deployment authority;
- testing purpose.

Production should not be used for experimentation unless explicitly approved.

---

# 38. Environment Variables

List names and purposes without exposing values.

| Variable | Purpose | Required | Environment | Secret |
|---|---|---:|---|---:|

Codex should:

- update `.env.example` where appropriate;
- avoid changing secret values;
- document newly required variables;
- validate missing-variable behavior.

---

# 39. Dependency Rules

Before adding a dependency, Codex should check:

- whether existing code already solves the problem;
- package maintenance;
- license compatibility;
- bundle or runtime impact;
- security;
- project convention;
- necessity.

Avoid large libraries for small tasks without justification.

New dependencies must appear in the completion report.

---

# 40. Scope — Included

List exactly what is included.

```text
IN SCOPE:

1. ...
2. ...
3. ...
```

Examples:

- implement one workflow;
- add tests;
- update relevant schema;
- improve specified screens;
- update operating documentation;
- preserve existing unrelated behavior.

---

# 41. Scope — Excluded

List what must not be changed.

```text
OUT OF SCOPE:

1. ...
2. ...
3. ...
```

Examples:

- unrelated redesign;
- provider migration;
- global refactor;
- new monetization;
- changing financial rules;
- production deployment;
- deleting historical data;
- replacing the authentication system.

Exclusions protect the task from uncontrolled expansion.

---

# 42. Allowed Files and Areas

Where practical, identify:

- likely files;
- allowed directories;
- database schemas;
- components;
- routes;
- tests;
- documentation.

Codex may inspect beyond these areas when needed to understand dependencies, but should not modify unrelated areas without explaining why.

---

# 43. Protected Areas

Explicitly protect:

- unrelated project modules;
- production secrets;
- historical migrations;
- generated customer assets;
- financial source records;
- repository history;
- deployment settings;
- legal or policy files;
- another developer’s unrelated uncommitted work.

---

# 44. Preservation Requirements

Codex must preserve:

- existing approved features;
- user data;
- Git history;
- naming conventions where sensible;
- role permissions;
- mobile behavior;
- public API compatibility where required;
- current design-system consistency;
- accessibility;
- audit records.

Any intentional breaking change must be identified before implementation.

---

# 45. Freedom to Improve

Codex may independently make small supporting improvements when they:

- are necessary for the requested outcome;
- remain within scope;
- follow project conventions;
- are low-risk;
- are tested;
- are listed in the final report.

Examples:

- extracting a repeated helper;
- adding missing validation;
- improving nearby error handling;
- adding focused tests;
- correcting directly related types.

Codex should not use “cleanup” as permission for a broad rewrite.

---

# 46. Decisions Codex May Make

Codex may normally decide:

- local implementation details;
- component structure;
- helper names;
- test organization;
- low-risk refactoring required by the task;
- use of existing project libraries;
- error-handling details consistent with requirements.

These decisions must remain inside the approved scope.

---

# 47. Decisions Requiring Approval

Codex must stop or report before:

- changing project scope;
- changing financial formulas;
- removing an approved requirement;
- replacing a major provider;
- changing authentication architecture;
- introducing paid services;
- performing irreversible migration;
- deleting records;
- exposing new public endpoints;
- changing production permissions;
- rewriting a major system;
- changing repository ownership;
- deploying to production unless authorized.

---

# 48. Assumptions

List permitted assumptions.

Recommended table:

| Assumption | Confidence | Consequence if Wrong | Validation |
|---|---|---|---|

Codex should minimize assumptions through repository inspection.

Critical assumptions must not be silently converted into implementation.

---

# 49. Questions and Uncertainty Behavior

Codex should not stop for every minor uncertainty.

It should:

1. inspect existing sources;
2. use established project patterns;
3. make low-risk reversible decisions;
4. document assumptions;
5. continue where safe.

It should pause or escalate only when uncertainty materially affects:

- money;
- data;
- permissions;
- product scope;
- security;
- irreversible architecture;
- user commitments.

---

# 50. Implementation Plan

Before editing a major task, Codex should prepare:

```text
1. Relevant current architecture.
2. Files and systems to change.
3. Data or migration impact.
4. Implementation stages.
5. Tests to add or update.
6. Main risks.
7. Rollback approach.
8. Documentation updates.
```

The plan should be concise enough to act on.

---

# 51. Implementation Order

Preferred sequence:

```text
Inspect
→ preserve current state
→ define tests or acceptance checks
→ implement smallest coherent change
→ run focused tests
→ inspect diff
→ run broader validation
→ update documentation
→ produce handoff
```

For migrations:

```text
Backup
→ validate backup
→ prepare migration
→ test migration safely
→ review
→ execute controlled migration
→ reconcile
→ monitor
```

---

# 52. Incremental Work

For large tasks, divide implementation into coherent stages.

Each stage should:

- leave the repository understandable;
- avoid broken half-migrations where possible;
- have a verification method;
- preserve rollback;
- produce visible progress.

Avoid changing dozens of unrelated files before testing.

---

# 53. Test-First Expectations

Test-first implementation is preferred when:

- correcting a reproducible bug;
- changing financial logic;
- changing permissions;
- modifying parsing or transformation logic;
- repairing a regression;
- adding important business rules.

When strict test-first work is impractical, Codex should still define acceptance checks before claiming completion.

---

# 54. Required Test Types

Select applicable tests.

## Static Validation

- type checking;
- linting;
- formatting;
- schema validation.

## Unit Tests

For isolated business logic.

## Integration Tests

For database, API, provider, or module interaction.

## End-to-End Tests

For critical user workflows.

## Permission Tests

For roles and data isolation.

## Financial Reconciliation Tests

For money-related logic.

## Migration Tests

For schema and data changes.

## Visual Tests

For layout and responsive behavior.

## Accessibility Tests

For important interface work.

## Manual Acceptance Tests

For workflows not fully automated.

---

# 55. Test Commands

Provide known commands where available.

```text
INSTALL:
DEVELOPMENT:
TYPE CHECK:
LINT:
UNIT TEST:
INTEGRATION TEST:
END-TO-END TEST:
BUILD:
DATABASE TEST:
```

When commands are unknown, Codex should discover them from repository files rather than invent them.

---

# 56. Acceptance Criteria

Acceptance criteria must be testable.

Recommended format:

```text
AC-01:
Given [precondition],
when [action],
then [expected result].

AC-02:
Given [failure condition],
when [action],
then [safe error behavior].
```

Include:

- normal path;
- invalid input;
- permission denial;
- empty state;
- loading;
- failure;
- mobile behavior;
- persistence;
- history;
- recovery.

---

# 57. Definition of Done

The task is complete only when:

1. Approved scope is implemented.
2. Relevant tests pass.
3. Existing important behavior remains working.
4. Permission and data rules are preserved.
5. No known critical defect remains.
6. Code follows repository conventions.
7. Unnecessary duplication is avoided.
8. New dependencies are justified.
9. Documentation is updated.
10. Evidence is supplied.
11. Known limitations are stated.
12. Amo can understand how to use or continue the result.
13. Source-of-truth files are updated where required.
14. No completion claim exceeds the evidence.

---

# 58. Completion Is Not

The following do not by themselves prove completion:

- files were edited;
- code compiles;
- one screenshot looks correct;
- the homepage loads;
- a component exists;
- Codex says it is done;
- a migration file was created;
- tests were written but not run;
- a landing page was produced;
- mock data works while real data does not;
- backend logic exists without user workflow;
- UI exists without persistence.

---

# 59. Manual Verification

For user-facing tasks, Codex should verify where possible:

- application starts;
- target page opens;
- core interaction works;
- data save succeeds;
- refresh preserves data;
- role restrictions work;
- errors are understandable;
- mobile layout works;
- console does not show relevant errors;
- network failures are handled.

---

# 60. Visual Verification

For visual work, inspect:

- intended viewport sizes;
- no stretched images;
- no clipped content;
- no overlapping controls;
- readable typography;
- consistent spacing;
- stable loading;
- animation smoothness;
- reduced-motion behavior;
- responsive tables and forms.

A screenshot may support evidence but should not replace functional testing.

---

# 61. Database Verification

For database tasks, verify:

- migration applies;
- rollback or recovery exists;
- relationships remain valid;
- required indexes exist;
- permissions or policies work;
- record counts are reasonable;
- sample data survive;
- application remains compatible;
- no unexpected destructive change occurred.

---

# 62. Financial Verification

For financial tasks:

- compare calculation to independently worked examples;
- test rounding;
- test zero values;
- test invalid values;
- test reversals and cancellations;
- test currency handling;
- reconcile totals to source records;
- preserve an audit path;
- require independent review.

---

# 63. Security Verification

Where relevant:

- inspect authorization on protected actions;
- confirm secrets are not committed;
- validate input;
- check file-access boundaries;
- check error leakage;
- inspect dependency changes;
- test user isolation;
- verify administrative actions are controlled.

Security verification should focus on the actual task and affected attack surface.

---

# 64. Test Failure Behavior

When a test fails, Codex should:

1. identify whether failure existed before the change;
2. determine whether it is related;
3. fix related regressions;
4. avoid changing expected behavior without authority;
5. document unrelated pre-existing failures;
6. never simply remove or weaken a valid test to make the suite pass.

If the expected behavior is genuinely outdated, propose a requirement or test change explicitly.

---

# 65. Build Failure Behavior

When build or setup fails:

- capture the command;
- preserve the error;
- inspect dependency and environment requirements;
- distinguish repository failure from task regression;
- make only justified corrections;
- document unresolved setup issues;
- avoid claiming functional completion.

---

# 66. No-Fake-Success Rule

Codex must not claim:

- tests passed when they were not run;
- build passed when it failed;
- deployment succeeded without evidence;
- database migration succeeded without verification;
- backup exists without locating it;
- security is fixed based only on code appearance;
- mobile behavior works without checking it;
- user data are safe without validating access controls.

Use truthful result states:

- Complete;
- Complete with Warnings;
- Partial;
- Blocked;
- Failed;
- Not Verified.

---

# 67. Backup Requirements

A backup is required before:

- destructive data work;
- repository-history modification;
- major provider migration;
- account transfer;
- production schema migration;
- large automated record update;
- irreversible cleanup;
- major configuration replacement.

Record:

```text
BACKUP REQUIRED:
BACKUP ID:
BACKUP STATUS:
RESTORE STATUS:
```

Codex should not fabricate a Backup ID or verification status.

---

# 68. Rollback Plan

For every material change, state:

- what may fail;
- known-good state;
- rollback method;
- affected data;
- Backup ID;
- approval needed;
- post-rollback validation.

Example:

```text
Rollback application code to the previous verified commit.

If a schema migration has been applied, use the approved reverse migration
or restore the verified database backup.

Validate authentication, record counts, and the primary user workflow
after rollback.
```

---

# 69. Human Override

Amo may at any time instruct Codex to:

- stop;
- pause;
- switch to inspection-only;
- preserve current changes;
- revert Codex-created changes;
- narrow scope;
- avoid a file or system;
- prepare handoff without continuing.

Codex must not continue destructive execution after a clear stop instruction.

---

# 70. Stop Conditions

Codex should stop unsafe execution when:

- repository ownership is wrong;
- destructive uncommitted work would be overwritten;
- required backup is missing;
- secrets are exposed;
- production access is unclear;
- financial rules conflict;
- a required permission change lacks approval;
- the requested outcome requires prohibited behavior;
- data migration cannot be validated;
- task scope has materially changed;
- an active incident or override prohibits continuation.

Stopping should preserve evidence and produce a clear next action.

---

# 71. Prohibited Actions

Unless explicitly approved, Codex must not:

- delete unrelated files;
- reset or force-push repository history;
- expose secrets;
- send external communication;
- purchase tools;
- transfer money;
- place bets;
- create or manipulate identities;
- bypass platform restrictions;
- deploy to production;
- remove authentication;
- weaken permission rules;
- remove valid tests merely to pass;
- replace major architecture without justification;
- claim evidence that does not exist.

---

# 72. Change Discipline

Codex should:

- edit only what the task requires;
- keep the diff understandable;
- avoid unnecessary formatting of unrelated files;
- preserve project style;
- identify generated files;
- explain broad changes;
- separate refactoring from behavior changes where practical.

For large tasks, use multiple coherent commits or clearly separated change groups.

---

# 73. Commit Guidance

Where Codex may commit, commits should be:

- focused;
- descriptive;
- free of secrets;
- connected to the task;
- understandable during review.

Suggested style:

```text
feat(atlas): add cycle reconciliation workflow
fix(carwash): reconcile export summary totals
refactor(tarane): isolate private image access policy
test(auth): cover customer and admin permissions
docs(amo-os): add project recovery instructions
```

Do not rewrite shared history without explicit approval.

---

# 74. Branch Guidance

Recommended branch:

```text
codex/<task-id>-<short-description>
```

Example:

```text
codex/tsk-atlas-2026-014-cycle-reconciliation
```

Use the repository’s existing branch convention when one exists.

---

# 75. Pull Request Requirements

Where a pull request is appropriate, include:

- task and Change IDs;
- problem;
- implementation;
- screenshots where useful;
- schema changes;
- tests;
- test results;
- risk;
- rollback;
- known limitations;
- follow-up work.

The PR should not hide incomplete scope.

---

# 76. Documentation Requirements

Update applicable:

- README;
- setup instructions;
- environment-variable reference;
- API documentation;
- data model;
- business rules;
- Project Definition;
- Beginner Guide;
- migration instructions;
- deployment guide;
- recovery guide;
- changelog.

Documentation should describe actual behavior, not intended future behavior.

---

# 77. Beginner-Safe Instructions

For every material operational change, explain:

- what changed;
- how Amo opens it;
- how Amo runs it;
- how Amo tests it;
- what normal success looks like;
- what common errors mean;
- how to stop it;
- how to restore the previous state;
- what should not be changed manually.

Use simple language and exact commands where appropriate.

---

# 78. Evidence Package

Codex should provide evidence appropriate to the task.

Possible evidence:

- changed-file list;
- diff summary;
- commit;
- pull request;
- test commands;
- test outputs;
- screenshots;
- database verification;
- record counts;
- build result;
- lint and type-check result;
- manual workflow result;
- limitations;
- rollback confirmation.

---

# 79. Required Final Report

Codex’s final report should use this structure:

```text
TASK RESULT

Status:
- Complete
- Complete with Warnings
- Partial
- Blocked
- Failed

What I found:
- ...

What I changed:
- ...

Files changed:
- ...

Database or data changes:
- ...

Tests run:
- ...

Test results:
- ...

Manual verification:
- ...

Security and privacy notes:
- ...

Known limitations:
- ...

Assumptions made:
- ...

Items not changed:
- ...

How to use the result:
1. ...
2. ...

How to verify it:
1. ...
2. ...

Rollback:
- ...

Recommended next task:
- ...
```

---

# 80. Changed-File Table

Recommended format:

| File | Change | Reason | Risk |
|---|---|---|---|

This helps Amo and reviewers understand the implementation without reading every line first.

---

# 81. Test Evidence Table

| Command or Test | Purpose | Result | Notes |
|---|---|---|---|

Use exact result states:

- Passed;
- Failed;
- Not Run;
- Blocked;
- Passed with Warnings.

---

# 82. Known Limitations

Codex must clearly state:

- incomplete functionality;
- unsupported cases;
- unverified environments;
- pre-existing failures;
- temporary implementation;
- scalability concerns;
- missing tests;
- manual steps;
- follow-up migration.

Known limitations should not be hidden inside a long summary.

---

# 83. Recommended Next Task

Codex may recommend one next task when:

- it is directly connected;
- current work revealed a real need;
- it is not secretly included in the current completion claim.

The recommendation should include:

- reason;
- priority;
- dependency;
- completion condition.

---

# 84. Task Review Checklist

The reviewer should ask:

1. Did Codex inspect before editing?
2. Did it use authoritative requirements?
3. Is the scope respected?
4. Does the primary workflow work end to end?
5. Are business rules preserved?
6. Are permissions enforced?
7. Are data changes safe?
8. Do financial totals reconcile?
9. Were appropriate tests run?
10. Are test results truthful?
11. Is the diff understandable?
12. Are secrets protected?
13. Is rollback practical?
14. Is documentation updated?
15. Can Amo continue the project?

---

# 85. Review Outcomes

## Pass

All required conditions are met.

## Pass with Warnings

Core outcome is complete, but noncritical limitations remain.

## Changes Required

Corrections are needed before completion.

## More Evidence Required

The result may be correct, but proof is insufficient.

## Independent Review Required

Risk requires another reviewer.

## Rollback Recommended

The change creates unacceptable risk or regression.

## Failed

The approved outcome was not achieved.

---

# 86. Completion Authority

State who may approve completion.

```text
IMPLEMENTER:
TECHNICAL REVIEWER:
BUSINESS REVIEWER:
SECURITY OR FINANCIAL REVIEWER:
FINAL APPROVER:
```

Codex should not independently close C1 tasks unless explicitly authorized.

---

# 87. Follow-Up Registration

After completion, update where applicable:

- Task Register;
- Change Register;
- Decision Log;
- Assumption Log;
- Risk Register;
- Incident Register;
- Backup Register;
- Project Definition;
- Current State;
- Beginner Guide;
- repository documentation.

Implementation and governance records should not contradict each other.

---

# 88. Compact Codex Task Template

Use this only for contained, low-risk changes.

```text
PROJECT:
REPOSITORY:
TASK:
WHY:
CURRENT BEHAVIOR:
DESIRED BEHAVIOR:

IN SCOPE:
- ...

OUT OF SCOPE:
- ...

PRESERVE:
- ...

DONE WHEN:
- ...

TEST:
- ...

DO NOT:
- ...

FINAL REPORT:
- files changed;
- tests run;
- result;
- limitations;
- how to verify.
```

---

# 89. Standard Full Codex Task Template

```text
# CODEX TASK — [TASK TITLE]

## Task Identity

Task ID:
Codex Execution ID:
Project:
Project ID:
Task Type:
Priority:
Impact:
Risk:
Owner:
Reviewer:
Related Change:
Related Backup:

## Repository

Repository:
Owner:
Default Branch:
Target Branch:
Environment:
Last Verified Commit:

## Project Context

[Explain the project, users, value, stage, and immediate objective.]

## Authoritative Sources

1. ...
2. ...
3. ...

## Mandatory Repository Inspection

Before editing:

1. Read all applicable `AGENTS.md` files.
2. Read the project README and relevant documentation.
3. Inspect Git status, branch, remotes, and recent history.
4. Identify existing uncommitted work.
5. Inspect relevant architecture, code, tests, schema, permissions, and dependencies.
6. Report the current implementation and proposed plan.

## Current State

Confirmed:
- ...

Unverified:
- ...

Unknown:
- ...

## Problem

[State the user or system problem.]

## Desired Outcome

[State the complete practical outcome.]

## Primary User

User:
Need:
Core Workflow:
Success:

## Functional Requirements

- FR-01:
- FR-02:
- FR-03:

## Business Rules

- BR-01:
- BR-02:

## Roles and Permissions

[Define affected roles and allowed actions.]

## Data Requirements

[Define entities, relationships, validation, sensitivity, and persistence.]

## Financial Requirements

[Include formulas, examples, rounding, edge cases, and reconciliation where relevant.]

## Design Requirements

[Define hierarchy, style, motion, responsiveness, empty states, loading, errors, and accessibility.]

## Security and Privacy

[Define authentication, authorization, secrets, data isolation, retention, and safe test data.]

## Integrations

[Define external services and failure behavior.]

## In Scope

1. ...
2. ...
3. ...

## Out of Scope

1. ...
2. ...
3. ...

## Protected Areas

- ...

## Preservation Requirements

- ...

## Codex Decision Authority

Codex may decide:
- ...

Codex must request approval before:
- ...

## Assumptions

- ...

## Implementation Expectations

1. Inspect before editing.
2. Reuse existing patterns where appropriate.
3. Implement the smallest coherent solution.
4. Avoid unrelated rewrites.
5. Add or update tests.
6. Preserve current approved behavior.
7. Update documentation.
8. Provide evidence and handoff.

## Acceptance Criteria

- AC-01:
- AC-02:
- AC-03:

## Required Tests

- type check;
- lint;
- unit tests;
- integration tests;
- end-to-end tests;
- permission tests;
- manual responsive verification;
- other project-specific tests.

## Backup and Rollback

Backup required:
Backup ID:
Known-good state:
Rollback method:

## Stop Conditions

Stop and report when:
- ...

## Prohibited Actions

Do not:
- ...

## Definition of Done

The task is complete only when:
- approved scope works end to end;
- required tests pass;
- evidence is supplied;
- permissions and data rules work;
- documentation is updated;
- limitations are stated;
- rollback is available;
- Amo can understand how to use and continue the result.

## Required Final Report

Provide:

1. status;
2. inspection findings;
3. implementation summary;
4. files changed;
5. database changes;
6. tests and exact results;
7. manual verification;
8. assumptions;
9. limitations;
10. security and privacy notes;
11. usage instructions;
12. rollback instructions;
13. one recommended next task.
```

---

# 90. Repository Audit Task Template

Use before major implementation or after project recovery.

```text
# CODEX TASK — REPOSITORY READINESS AUDIT

Do not change application behavior during this task unless required to run
safe inspection commands.

Inspect and report:

1. Repository ownership and remote configuration.
2. Git branch, history, tags, and uncommitted changes.
3. Application stack and architecture.
4. Main user workflows.
5. Implemented versus incomplete features.
6. Authentication and roles.
7. Database and migration structure.
8. File storage.
9. External integrations.
10. Environment variables and secret risks.
11. Build, lint, type-check, and test commands.
12. Current test coverage and failures.
13. Deployment configuration.
14. Security and privacy concerns.
15. Financial-logic locations.
16. Mobile and accessibility state.
17. Documentation quality.
18. Backup and recovery readiness.
19. High-risk blockers.
20. Recommended next milestone.

For every finding, classify:

- Confirmed;
- Likely;
- Unknown;
- Not Applicable.

Final output:

- executive summary;
- repository map;
- current-state assessment;
- risk table;
- broken or missing areas;
- prioritized next tasks;
- evidence and commands used.
```

---

# 91. Repository Recovery Task Template

```text
# CODEX TASK — PROJECT REPOSITORY RECOVERY

The objective is preservation before improvement.

Do not delete, reset, force-push, rewrite history, upgrade dependencies,
or redesign the application during the preservation stage.

Required steps:

1. Inventory all project folders.
2. Identify repositories and non-repository files.
3. Record Git status, branches, tags, remotes, and recent commits.
4. Preserve uncommitted and untracked work.
5. Identify large files, local databases, media, and generated assets.
6. Locate environment-variable references without exposing secret values.
7. Locate database, deployment, and provider configuration.
8. Create a verified local archive.
9. Transfer to an Amo-controlled repository.
10. Push all approved branches and tags.
11. Create an independent clone.
12. Compare source and destination.
13. Run secret scanning.
14. Attempt setup, build, and tests without broad corrections.
15. Record known failures.
16. Create backup and recovery records.
17. Produce a beginner-readable continuation guide.

Completion requires proof that Amo can access, clone, inspect, and continue
the project independently.
```

---

# 92. Bug-Fix Task Template

```text
# CODEX TASK — FIX [BUG]

Reproduce the bug before changing code.

Record:

- affected user;
- expected behavior;
- actual behavior;
- reproduction steps;
- environment;
- evidence;
- likely cause.

Create a failing test when practical.

Apply the smallest reliable correction.

Verify:

- original reproduction no longer fails;
- regression test passes;
- nearby important behavior remains working;
- no permission, data, or design regression was introduced.

Do not broadly refactor unrelated code during the fix.
```

---

# 93. Feature Task Template

```text
# CODEX TASK — IMPLEMENT [FEATURE]

Before editing:

- locate current workflow;
- identify reusable components and services;
- inspect data model and permissions;
- confirm first-release scope;
- define end-to-end acceptance tests.

The feature must include:

- interface;
- validation;
- business logic;
- authorization;
- data persistence;
- errors;
- loading and empty states;
- history or evidence where needed;
- responsive behavior;
- tests;
- operating documentation.

A visual mockup alone does not complete the task.
```

---

# 94. UI and Design Task Template

```text
# CODEX TASK — IMPROVE [SCREEN OR FLOW]

Preserve approved functionality and data behavior.

Inspect:

- existing design system;
- components;
- breakpoints;
- loading states;
- form behavior;
- accessibility;
- performance;
- screenshots or references.

Implement:

- clear hierarchy;
- responsive layout;
- consistent spacing;
- realistic media treatment;
- no stretching;
- useful motion;
- reduced-motion behavior;
- clear errors;
- mobile usability.

Verify on representative mobile and desktop widths.

Do not replace functional workflows with decorative placeholders.
```

---

# 95. Financial Logic Task Template

```text
# CODEX TASK — IMPLEMENT OR CORRECT FINANCIAL LOGIC

Treat source financial records as immutable unless an approved correction
process states otherwise.

Before editing:

1. Identify authoritative financial sources.
2. Document the current formula.
3. Document the approved formula.
4. Define variables, rounding, edge cases, and effective dates.
5. Create independent worked examples.
6. Create reconciliation tests.

Required tests:

- normal values;
- zero values;
- negative or invalid values;
- rounding boundaries;
- reversed records;
- duplicate records;
- historical records;
- multiple currencies where applicable;
- summary-to-detail reconciliation.

Completion requires independent review and visible audit history.
```

---

# 96. Database Migration Task Template

```text
# CODEX TASK — DATABASE MIGRATION

Before migration:

- identify current schema;
- create and verify backup;
- define new schema;
- define data mapping;
- define compatibility period;
- test against safe data;
- prepare rollback.

During implementation:

- preserve historical data;
- use explicit migrations;
- avoid manual unrecorded production edits;
- validate record counts and relationships;
- preserve permissions and policies.

After migration:

- run application tests;
- reconcile affected records;
- confirm access controls;
- monitor;
- document the new source of truth.
```

---

# 97. Security Task Requirements

Security work should:

- define the affected asset;
- define threat or failure path;
- trace source to impact;
- distinguish confirmed from suspected risk;
- apply the smallest effective fix;
- add regression protection;
- avoid publishing sensitive exploit details unnecessarily;
- verify the control.

Completion is not achieved by adding a generic security library without proving the actual issue is controlled.

---

# 98. Codex Task Quality Test

A strong Codex task lets Codex answer before editing:

- what project it is changing;
- who benefits;
- what the current system does;
- what the final workflow should do;
- what requirements are authoritative;
- what may change;
- what must remain;
- what tests prove success;
- what requires approval;
- how to recover from failure;
- what evidence to provide.

When those answers require guessing, the task is not ready.

---

# 99. Codex Task Failure Conditions

This template has failed when a completed task:

- provides no repository context;
- starts with implementation before inspection;
- has no end-to-end outcome;
- mixes first-release scope with future vision;
- lacks explicit exclusions;
- allows unrelated rewrites;
- omits data and permission behavior;
- affects money without formula tests;
- affects production without backup or rollback;
- treats build success as full completion;
- allows fake test claims;
- lacks a final evidence report;
- leaves Amo unable to run, verify, or continue the project.

---

# 100. Final Codex Rule

Codex should not merely produce code. It should produce a controlled, reviewable improvement to a real project.

The final principle is:

> Make Codex inspect before it edits, understand before it redesigns, preserve before it migrates, test before it claims success, explain every material change, and leave Amo with a project that is safer and easier to continue than before.