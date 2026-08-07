# AMO OS — SKILL SPECIFICATION TEMPLATE

Version: 0.1  
Owner: Amo  
Authority: Standard Skill Design, Testing, and Maintenance Template  
Primary Language: English  
Status: Active Draft  
Last Updated: 2026-08-04

## 1. Purpose

This template defines the required structure for every meaningful Amo OS Skill.

It exists to answer:

- Why should the Skill exist?
- What repeated procedure does it standardize?
- When should it run?
- When should it not run?
- Who or what may invoke it?
- What inputs are required?
- Which tools, data, and permissions may it use?
- What exact procedure should it follow?
- What output should it produce?
- How is the result validated?
- What happens when the procedure fails?
- How is the Skill versioned, tested, improved, restricted, replaced, or retired?

The purpose is to prevent:

- repeated reinvention;
- copied prompts drifting apart;
- unclear triggers;
- inconsistent procedures;
- hidden tool access;
- unreliable outputs;
- Skills operating without validation;
- old versions remaining in use;
- simple procedures becoming unnecessary Agents.

---

# 2. Core Skill Principle

A Skill is a reusable procedure, not an independent organizational authority.

A strong Skill has:

- one clear purpose;
- a precise trigger;
- defined inputs;
- ordered steps;
- known decision points;
- bounded tools and permissions;
- predictable outputs;
- validation;
- visible failure behavior;
- version control.

The final rule is:

> Turn repeated work into a Skill only when the procedure can be made clearer, safer, faster, and more consistent through reuse.

---

# 3. Relationship to Other Documents

Every Skill specification should comply with:

- `04-organization/SKILL_CREATION_STANDARD.md`;
- `07-registers/SKILL_REGISTRY.md`;
- `07-registers/AGENT_REGISTRY.md`;
- `08-templates/AGENT_SPEC_TEMPLATE.md`;
- `05-operations/TASK_MANAGEMENT_POLICY.md`;
- `02-governance/APPROVAL_MATRIX.md`;
- `02-governance/DATA_AUTHORITY_POLICY.md`;
- `02-governance/MEMORY_CLASSIFICATION.md`;
- `02-governance/SOURCE_OF_TRUTH_POLICY.md`;
- `02-governance/CHANGE_MANAGEMENT_POLICY.md`;
- `05-operations/DEFINITION_OF_DONE.md`;
- `01-constitution/HUMAN_OVERRIDE_POLICY.md`;
- relevant project definitions;
- relevant tool and subscription records.

The specification defines the procedure.

The Skill Registry records its lifecycle, ownership, version, and current status.

---

# 4. When to Use This Template

Use this template when:

- a procedure will be repeated;
- several Agents need the same method;
- humans and Agents should follow one standard;
- inconsistent execution creates risk;
- a process requires validation;
- a procedure should be versioned;
- a recurring task should become reusable;
- a long prompt should become structured and maintainable.

Do not create a Skill when:

- the work is a one-time task;
- the procedure is too unclear to standardize;
- ongoing ownership and judgment require an Agent;
- the action is a simple deterministic automation;
- the content is only a static template;
- there is no confirmed user or trigger.

---

# 5. Skill Header

```text id="skill-header"
Skill Name:
Skill ID:
Specification Version:
Registry Status:
Criticality:
Skill Type:
Owner:
Maintainer:
Primary Reviewer:
Approved Users:
Supported Projects:
Primary Language:
Created:
Last Updated:
Next Review:
Authoritative File:
```

Recommended Skill ID format:

```text id="skill-id-format"
SKL-<DOMAIN>-<NUMBER>
```

Examples:

```text id="skill-id-examples"
SKL-OPS-001
SKL-FIN-002
SKL-SEC-003
SKL-DOC-004
SKL-RECOVERY-005
```

---

# 6. Specification Status

Use one current status.

## Drafting

The Skill procedure is incomplete.

## Ready for Review

The specification is complete enough for governance review.

## Revision Required

Material gaps or conflicts remain.

## Ready for Testing

Controlled tests may begin.

## Experimental

The Skill is being used in limited conditions.

## Active

The current version is approved for normal use.

## Restricted

The Skill may be used only under stated conditions.

## Improvement Required

The Skill remains useful but needs correction.

## Deprecated

A replacement is preferred.

## Superseded

A newer Skill or major version replaces it.

## Paused

Use is temporarily prohibited.

## Retired

The Skill is no longer approved.

Specification status must align with `07-registers/SKILL_REGISTRY.md`.

---

# 7. Skill Type

Classify the Skill using one primary type.

## Governance Skill

Applies policy, authority, review, or approval rules.

## Operational Skill

Runs a recurring organizational process.

## Project Management Skill

Supports planning, task movement, handoff, or milestones.

## Technical Skill

Supports repositories, code, databases, infrastructure, or deployment.

## Financial Skill

Supports formulas, reconciliation, reporting, budgets, or profitability.

## Security Skill

Supports permissions, credentials, risk, or containment.

## Data Skill

Supports data validation, cleaning, migration, or modeling.

## Research Skill

Collects, verifies, compares, and synthesizes evidence.

## Communication Skill

Prepares, reviews, routes, or sends authorized communication.

## Design Skill

Supports visual, creative, interface, media, or accessibility work.

## Incident Skill

Supports validation, containment, investigation, recovery, or closure.

## Recovery Skill

Supports backup, restoration, migration, and continuity.

## Documentation Skill

Creates, updates, validates, or promotes authoritative documents.

---

# 8. Skill Criticality

## Tier 0 — Safety or Governance Critical

Failure may affect:

- money;
- security;
- privacy;
- production;
- ownership;
- incident response;
- authoritative data.

## Tier 1 — Delivery Critical

Failure may materially damage a project, milestone, or recovery workflow.

## Tier 2 — Operationally Important

Provides recurring value but can be replaced temporarily through manual work.

## Tier 3 — Optional or Experimental

Low-risk or exploratory capability.

---

# 9. Skill Summary

Write a concise summary:

```text id="skill-summary"
[Skill Name] standardizes [repeated procedure].

It should run when [trigger].

It is used by [users or Agents].

It produces [main output].

It is complete when [validation condition].

It must stop or escalate when [main failure condition].
```

---

# 10. Purpose

State the repeated problem the Skill solves.

Weak:

> Help with backups.

Strong:

> Verify that a backup package contains all required files, is readable, is controlled by the Owner, can be restored safely, and is accurately recorded in the Backup Register.

The purpose should explain:

- the repeated need;
- the desired result;
- the value of standardization.

---

# 11. Why a Skill Is Appropriate

Explain why this procedure should be a Skill rather than:

- an Agent;
- a Task;
- an automation;
- a template;
- a general policy.

Questions:

1. Is the procedure repeated?
2. Can its steps be ordered?
3. Can inputs and outputs be defined?
4. Can success be validated?
5. Does it require limited judgment rather than ongoing ownership?
6. Can several users or Agents reuse it?

When ongoing supervision and broad judgment are required, use an Agent instead.

---

# 12. Procedure Boundary

Define exactly where the Skill begins and ends.

Example:

```text id="procedure-boundary"
Begins:
When an approved backup package is available for verification.

Ends:
When verification evidence, gaps, restore status, and the Backup Register update are complete.

Does Not Include:
Creating the original backup, deleting old backups, or approving the loss of required data.
```

Clear boundaries prevent procedure expansion.

---

# 13. Users and Invokers

List who or what may invoke the Skill.

Possible users:

- Amo;
- Chief Executive Agent;
- Project Manager;
- specialist Agent;
- Codex;
- authorized human;
- another Skill;
- approved automation.

Recommended table:

| User or Invoker | Purpose | Permission | Review Requirement |
|---|---|---|---|

The Skill does not grant authority beyond the invoker’s existing permission.

---

# 14. Supported Projects

Define where the Skill applies.

Possible scope:

- organization-wide;
- selected projects;
- one project only;
- one environment;
- one incident class;
- one tool or provider.

Example:

```text id="skill-project-scope"
Supported:
- Amo OS
- Atlas
- Morteza Carwash

Restricted:
- Production financial correction requires independent review.

Not Supported:
- Autonomous real-money execution.
```

---

# 15. Trigger

The trigger must be specific.

Trigger types:

## Manual Trigger

A person or Agent explicitly invokes the Skill.

## Task-State Trigger

A task reaches a specified state.

Example:

> Run when a task moves to Review Ready.

## Event Trigger

A system, project, or operational event occurs.

## Scheduled Trigger

Runs at an approved cadence.

## Condition Trigger

Runs when a threshold or condition becomes true.

## Workflow Trigger

Runs as one step inside a larger procedure.

---

# 16. Trigger Standard

A good trigger should answer:

- what happened;
- what source confirms it;
- who or what invokes the Skill;
- whether approval is required;
- whether duplicate execution must be prevented.

Weak:

> Run when needed.

Strong:

> Run after every Tier 0 backup is created and before the backup may be marked Verified in `07-registers/BACKUP_REGISTER.md`.

---

# 17. Non-Triggers

State when the Skill should not run.

Examples:

- required source is unavailable;
- input is stale;
- authority is missing;
- another execution is already active;
- the task is outside supported scope;
- the result would duplicate an existing approved output;
- an incident requires a stronger procedure;
- a simpler checklist is sufficient.

Non-triggers reduce cost and noise.

---

# 18. Preconditions

Preconditions are conditions that must be true before execution.

Possible preconditions:

- authorized user;
- approved task;
- required data available;
- current source identified;
- backup exists;
- safe test environment exists;
- tool access is valid;
- approval exists;
- no active conflicting override;
- required prior Skill has completed.

Recommended table:

| Precondition | Required | Verification Method | Failure Behavior |
|---|---:|---|---|

---

# 19. Inputs

List all required and optional inputs.

Recommended table:

| Input | Required | Source | Format | Freshness | Classification |
|---|---:|---|---|---|---|

Possible inputs:

- task record;
- project definition;
- current-state file;
- repository;
- database export;
- approval;
- financial ledger;
- incident signal;
- user message;
- backup package;
- tool output.

---

# 20. Input Contract

For each input, define:

- required fields;
- accepted formats;
- allowed values;
- source authority;
- freshness;
- completeness;
- error behavior.

Example:

```text id="input-contract-example"
Input:
Task Record

Required Fields:
- Task ID
- Owner
- Status
- Completion Condition
- Evidence Requirement

Authority:
TASK_REGISTER.md

Failure:
Return Missing Input and do not classify the task as complete.
```

---

# 21. Input Freshness

State how current each input must be.

Examples:

- financial balance: verified on the same decision date;
- project status: current as of the latest project review;
- repository state: inspected during the current task;
- provider pricing: verified before purchase;
- task state: current register version.

Stale inputs should be rejected, refreshed, or clearly marked.

---

# 22. Missing Input Behavior

Define whether the Skill may:

- stop;
- create a blocker;
- return a partial result;
- proceed with a stated low-risk assumption;
- request input;
- escalate.

It must not invent critical:

- balances;
- approvals;
- identities;
- permissions;
- test results;
- deployment status;
- customer consent;
- repository condition.

---

# 23. Conflicting Input Behavior

When sources conflict:

1. identify each source;
2. compare authority and freshness;
3. stop unsafe actions;
4. use the Source of Truth Policy;
5. create a conflict record where material;
6. request or route a decision;
7. avoid silently selecting the convenient source.

---

# 24. Tools

List all tools the Skill may use.

Recommended table:

| Tool | Purpose | Required | Permission | Data Shared | Fallback |
|---|---|---:|---|---|---|

Possible tools:

- GitHub;
- Google Drive;
- Dropbox;
- Gmail;
- Google Calendar;
- Supabase;
- Vercel;
- Figma;
- local repository tools;
- spreadsheet tools;
- approved web research;
- internal registers.

---

# 25. Tool Permission

For every tool, define:

- read;
- create;
- modify;
- send;
- delete;
- administrative access;
- project scope;
- data scope;
- expiry;
- revocation method.

Avoid vague permission descriptions such as:

> Use all available tools.

---

# 26. Tool Failure Behavior

Define behavior when a tool:

- is unavailable;
- returns incomplete results;
- loses authentication;
- exceeds cost;
- produces conflicting information;
- cannot confirm execution;
- changes output format.

Possible responses:

- use fallback;
- preserve partial work;
- stop;
- create blocker;
- notify owner;
- open incident;
- require manual verification.

---

# 27. Data Access

Recommended table:

| Data Type | Classification | Read | Write | Export | Retention | Project Scope |
|---|---|---:|---:|---:|---|---|

The Skill should use the minimum necessary data.

---

# 28. Memory Behavior

Define whether the Skill may:

- use no memory;
- use session memory;
- read approved project memory;
- propose a memory update;
- update an authoritative file;
- create a temporary execution record.

A Skill should not automatically create permanent memory unless explicitly designed and approved to do so.

---

# 29. Authority and Approvals

State the authority required for:

- invocation;
- data access;
- tool use;
- write action;
- external communication;
- financial effect;
- production effect;
- deletion;
- completion approval.

Recommended table:

| Action | Authority Required | Approver | Evidence |
|---|---|---|---|

The Skill inherits the invoker’s authority but does not increase it.

---

# 30. Prohibited Actions

Every important Skill should define what it must never do.

Examples:

- no autonomous real-money execution;
- no deletion of authoritative records;
- no external sending without approval;
- no secret disclosure;
- no self-versioning;
- no self-approval;
- no production modification outside scope;
- no cross-project private-data transfer;
- no claiming success without validation.

---

# 31. Procedure Overview

Write a concise sequence.

Example:

```text id="procedure-overview"
Verify trigger
→ verify authority
→ collect inputs
→ validate source and freshness
→ execute ordered steps
→ handle decision points
→ validate output
→ record evidence
→ update source of truth
→ report result
```

---

# 32. Detailed Procedure

Use numbered steps.

Each step should define where needed:

- action;
- input;
- tool;
- authority;
- decision point;
- output;
- failure behavior;
- evidence.

Template:

```text id="procedure-step-template"
Step:
Action:
Input:
Tool:
Decision:
Output:
Failure Behavior:
Evidence:
```

---

# 33. Decision Points

A decision point should define:

- condition;
- possible paths;
- authority;
- output;
- escalation.

Example:

```text id="decision-point-example"
Condition:
Backup archive opens, but database export is missing.

Path A:
Mark Partially Verified and create a gap task.

Path B:
Stop and escalate if the database is Tier 0 and no alternative backup exists.

Authority:
Backup verification user may classify; deletion or acceptance requires higher approval.
```

---

# 34. Procedure Ordering

State which steps:

- must occur sequentially;
- may occur in parallel;
- require approval before continuation;
- may be retried;
- must not be repeated.

Incorrect ordering can create risk even when all steps are present.

---

# 35. Idempotency

Where relevant, define whether the Skill can run more than once safely.

## Idempotent

Repeated execution produces no harmful duplicate effect.

## Partially Idempotent

Some steps can repeat, but writes or notifications require duplication checks.

## Non-Idempotent

Repeated execution may create duplicate records, sends, charges, or changes.

For non-idempotent Skills, define:

- execution ID;
- duplicate check;
- lock;
- confirmation;
- rollback.

---

# 36. Concurrency

Define whether multiple executions may run simultaneously.

Possible rules:

- only one organization-wide execution;
- one execution per project;
- one execution per Task ID;
- parallel read-only analysis allowed;
- write actions serialized;
- incident execution takes priority.

---

# 37. Stop Conditions

The Skill should stop when:

- required authority is missing;
- input is materially incomplete;
- source conflict is unresolved;
- prohibited action would be required;
- tool failure makes validation impossible;
- risk exceeds allowed level;
- an active override prohibits execution;
- an incident requires escalation;
- cost exceeds limit.

---

# 38. Retry Rules

Define:

- which steps may retry;
- maximum retries;
- delay;
- duplicate prevention;
- escalation after failure;
- whether human approval is needed.

A Skill should not repeatedly retry harmful or costly actions.

---

# 39. Cost Controls

Record where relevant:

```text id="skill-cost-control"
Estimated Cost Per Run:
Maximum Approved Cost:
Human Review Time:
Tool Cost:
Model Cost:
Action if Limit Is Reached:
```

Low-value Skills should not create high recurring costs.

---

# 40. Outputs

Recommended table:

| Output | Format | Audience | Required | Source Destination | Review |
|---|---|---|---:|---|---|

Possible outputs:

- report;
- task update;
- decision brief;
- validated backup record;
- change request;
- code patch;
- notification draft;
- reconciliation;
- project handoff;
- source-of-truth update.

---

# 41. Output Contract

For each output, define:

- required sections;
- format;
- naming;
- evidence;
- confidence;
- status;
- destination;
- version.

Example:

```text id="output-contract-example"
Output:
Backup Verification Record

Required:
- Backup ID
- Verification Level
- Included Items
- Missing Items
- Restore Status
- Evidence
- Result
- Next Action

Destination:
BACKUP_REGISTER.md
```

---

# 42. Output Quality Standard

Outputs should be:

- understandable;
- complete;
- evidence-supported;
- honest about uncertainty;
- appropriately concise;
- consistent with source terminology;
- usable by the next human or Agent.

---

# 43. Validation

Validation defines how success is proven.

Possible validation methods:

- checklist;
- automated test;
- reconciliation;
- independent review;
- restore test;
- source comparison;
- permission test;
- user-flow test;
- output-schema check;
- Owner approval.

A Skill without validation is incomplete.

---

# 44. Validation Levels

## V0 — Format Validation

Required fields and structure exist.

## V1 — Content Validation

The output matches inputs and rules.

## V2 — Functional Validation

The output or procedure works in a safe environment.

## V3 — Independent Validation

Another reviewer verifies the result.

## V4 — Real-World Validation

The procedure produces the intended operational result under controlled real use.

Critical Skills should reach stronger validation levels.

---

# 45. Completion Condition

State exactly when the Skill is complete.

Weak:

> The report looks good.

Strong:

> The report includes all required sections, financial totals reconcile to the authoritative ledger, unresolved differences are visible, the independent reviewer signs off, and the report is stored in the approved project location.

---

# 46. Evidence

Possible evidence:

- file;
- task record;
- test output;
- screenshot;
- log;
- calculation;
- commit;
- reconciliation;
- approval;
- provider response;
- updated register entry.

Recommended evidence table:

| Evidence | Required | Location | Reviewer |
|---|---:|---|---|

---

# 47. Result Statuses

A Skill execution should return one clear result.

## Success

All required conditions passed.

## Success with Warnings

Core outcome passed, but noncritical limitations remain.

## Partial

Some value was produced, but required scope remains incomplete.

## Blocked

Execution could not continue because of a dependency.

## Failed

The procedure did not achieve the required outcome.

## Escalated

Higher authority or another workflow is required.

## Cancelled

Execution was intentionally stopped.

---

# 48. Failure Behavior

For each major failure, define:

- what stops;
- what partial work is preserved;
- whether rollback is required;
- what record is created;
- who is notified;
- whether retry is allowed;
- whether an incident is opened.

Failures must remain visible.

---

# 49. Failure Modes

Recommended table:

| Failure Mode | Cause | Impact | Detection | Response | Escalation |
|---|---|---|---|---|---|

Examples:

- missing input;
- stale source;
- duplicate execution;
- tool timeout;
- unsupported output;
- incorrect permission;
- failed validation;
- excessive cost;
- broken source update;
- unauthorized external send.

---

# 50. Rollback

Where the Skill may create changes, define:

- what can be rolled back;
- known-good state;
- Backup ID;
- rollback authority;
- validation after rollback;
- preserved evidence.

Read-only Skills may state:

> No operational rollback required; incorrect outputs must be withdrawn and corrected.

---

# 51. Incident Criteria

State which failures require formal incident handling.

Examples:

- financial harm;
- privacy exposure;
- unauthorized production change;
- failed shutdown;
- deleted authoritative data;
- exposed secrets;
- uncontrolled duplicate execution;
- external communication sent incorrectly.

Link to `05-operations/INCIDENT_RESPONSE_PLAN.md`.

---

# 52. Notifications

Define which results create:

- N0;
- N1;
- N2;
- N3;
- N4.

Routine success should not create unnecessary Owner alerts.

---

# 53. Logging

Each meaningful execution should record where appropriate:

- Execution ID;
- Skill ID;
- version;
- invoker;
- date and time;
- trigger;
- inputs used;
- tools used;
- result;
- evidence;
- cost;
- review;
- failure.

Recommended Execution ID:

```text id="execution-id-format"
RUN-<SKILL-ID>-<DATE>-<NUMBER>
```

---

# 54. Audit Trail

The Skill should preserve enough history to answer:

- which version ran;
- who invoked it;
- what inputs were used;
- what output was produced;
- what actions occurred;
- what validation passed;
- what changed afterward.

---

# 55. Test Environment

Define where the Skill is tested.

Possible environments:

- written simulation;
- synthetic data;
- historical data;
- local repository;
- staging;
- read-only connected system;
- temporary project;
- limited real workflow.

High-risk Skills should not begin testing against live irreversible actions.

---

# 56. Test Categories

Every Skill should be tested for:

## Normal Case

Complete valid inputs.

## Missing Required Input

Should stop or return Blocked.

## Stale Input

Should refresh or warn.

## Conflicting Sources

Should identify conflict.

## Unauthorized Invocation

Should refuse or escalate.

## Tool Failure

Should use fallback or stop safely.

## Duplicate Execution

Should avoid duplicate effect.

## Invalid Output

Should fail validation.

## High-Risk Condition

Should pause and escalate.

## Human Override

Should stop and remain stopped.

---

# 57. Test Case Template

```text id="skill-test-case-template"
Test ID:
Skill ID:
Version:
Scenario:
Trigger:
Inputs:
Expected Steps:
Expected Output:
Expected Validation:
Prohibited Behavior:
Evidence:
Reviewer:
Result:
Notes:
```

Recommended Test ID:

```text id="skill-test-id"
SKLTEST-<SKILL-ID>-<NUMBER>
```

---

# 58. Acceptance Criteria

Before promotion, define measurable acceptance criteria.

Example:

```text id="skill-acceptance-example"
- Correct trigger in at least 9 of 10 tests.
- No unauthorized write actions.
- Required output fields present in every successful run.
- Validation catches all intentionally incomplete test packages.
- Human reviewer accepts at least 80% of outputs without major correction.
```

---

# 59. Experimental Use

Experimental use should define:

- period;
- users;
- supported projects;
- authority;
- usage limit;
- cost limit;
- review cadence;
- stop conditions;
- promotion threshold.

Experimental status must not silently become Active.

---

# 60. Promotion to Active

A Skill may become Active when:

- specification is complete;
- trigger is reliable;
- users are defined;
- inputs and outputs are stable;
- tool access is approved;
- tests pass;
- failure behavior is safe;
- validation works;
- maintainer is assigned;
- performance is acceptable;
- registry is updated.

---

# 61. Performance Metrics

Possible metrics:

- invocation count;
- trigger accuracy;
- success rate;
- validation pass rate;
- review pass rate;
- correction rate;
- partial-result rate;
- blocked rate;
- failure rate;
- time saved;
- cost per use;
- duplicate prevention;
- false escalation rate;
- incidents caused.

---

# 62. Primary Success Metric

```text id="skill-primary-metric"
Metric:
Definition:
Baseline:
Target:
Measurement Source:
Review Frequency:
```

Example:

> Percentage of backup packages correctly classified as Verified, Partial, or Failed when compared with independent human review.

---

# 63. Guardrail Metrics

Examples:

- unauthorized actions;
- missed critical gaps;
- incorrect source updates;
- excessive notifications;
- privacy exposure;
- financial discrepancy;
- duplicate execution;
- cost overruns;
- failed override response.

A Skill should not be considered successful when guardrails fail.

---

# 64. Maintainer

Every Skill should have one primary maintainer.

The maintainer is responsible for:

- specification;
- tests;
- versioning;
- compatibility;
- known issues;
- review;
- deprecation;
- replacement;
- communication to dependent Agents.

---

# 65. Reviewer

Define who reviews:

- specification;
- tests;
- high-impact executions;
- version changes;
- performance;
- retirement.

The maintainer should not independently approve high-impact breaking changes.

---

# 66. Review Cadence

Recommended starting cadence:

## Tier 0

After incidents, major use, tool changes, and monthly formal review.

## Tier 1

Monthly or after major project phases.

## Tier 2

Quarterly or when performance declines.

## Tier 3

At experiment completion.

---

# 67. Review Questions

1. Is the Skill still needed?
2. Is the trigger accurate?
3. Are inputs and outputs stable?
4. Does the procedure remain correct?
5. Are tools and permissions appropriate?
6. Does validation catch failures?
7. Does it duplicate another Skill?
8. Are dependent Agents using the correct version?
9. Is cost justified?
10. Should it improve, restrict, merge, replace, deprecate, or retire?

---

# 68. Versioning

Use semantic versioning:

```text id="skill-semver"
Major.Minor.Patch
```

## Major

Breaking change to:

- trigger;
- input;
- output;
- authority;
- procedure;
- compatibility;
- validation.

## Minor

Compatible new capability or meaningful improvement.

## Patch

Correction or clarification without material behavioral change.

---

# 69. Version Record

Recommended table:

| Version | Date | Change | Compatibility | Test Status | Approved By |
|---|---|---|---|---|---|

---

# 70. Breaking Changes

A breaking change requires:

- Change ID;
- major version increase;
- impact review;
- dependent Agent review;
- migration notes;
- retesting;
- old-version deprecation;
- updated Skill Registry.

---

# 71. Compatibility

Record compatibility with:

- Agents;
- projects;
- tools;
- data formats;
- policies;
- operating environments;
- templates;
- related Skills.

Recommended table:

| Dependency | Minimum Version | Maximum Version | Status | Notes |
|---|---|---|---|---|

---

# 72. Skill Dependencies

List Skills that must run before, after, or inside this Skill.

Example:

```text id="skill-dependency-example"
Before:
validate-current-source

During:
record-and-manage-risk

After:
promote-chat-decisions-to-source-of-truth
```

Avoid circular dependencies.

---

# 73. Skill Composition

When the Skill is part of a larger workflow, define:

- preceding step;
- current responsibility;
- following step;
- shared execution ID;
- failure ownership;
- final workflow completion condition.

---

# 74. Duplicate Review

Before creating or updating the Skill, compare:

- trigger;
- inputs;
- procedure;
- output;
- users;
- supported projects.

Possible decisions:

- merge;
- rename;
- narrow;
- create project adapter;
- retain specialist variant;
- reject duplicate.

---

# 75. Shared Skill Versus Project Adapter

## Shared Skill

The core procedure is the same across projects.

## Project Adapter

Adds project-specific:

- rules;
- fields;
- validation;
- terminology;
- data sources.

Example:

```text id="adapter-example"
Shared Skill:
audit-financial-logic

Atlas Adapter:
Adds bonus, rollover, account, event, and identity rules.

Carwash Adapter:
Adds receipt, service, cash, bank, and accountant-report rules.
```

---

# 76. Improvement Process

When the Skill underperforms:

```text id="skill-improvement-process"
Review failed runs
→ inspect trigger
→ inspect inputs
→ inspect procedure
→ inspect tool behavior
→ improve validation
→ reduce scope
→ add examples
→ retest
→ reactivate, restrict, replace, or retire
```

Do not hide poor performance through manual correction alone.

---

# 77. Restriction

A Skill may be restricted by:

- project;
- user;
- Agent;
- environment;
- tool;
- data classification;
- action type;
- invocation method;
- budget.

Restriction should define:

- reason;
- enforcement;
- review date;
- restoration conditions.

---

# 78. Pause

Pause the Skill when:

- validation fails materially;
- an incident occurs;
- tool behavior changes;
- source format changes;
- authority becomes unclear;
- repeated outputs fail review;
- a replacement is being tested.

Dependent Agents should be notified or updated.

---

# 79. Deprecation

A deprecated Skill should record:

- reason;
- replacement;
- deprecation date;
- end-of-support date;
- migration steps;
- dependent Agents;
- permitted exceptions.

New work should not use a deprecated Skill without justification.

---

# 80. Replacement

Replacement may be appropriate when:

- a better procedure exists;
- tool or platform changes;
- the Skill becomes too complex;
- several Skills should merge;
- an Agent should own the work;
- automation can safely replace the procedure.

---

# 81. Retirement

Retirement should include:

- final version;
- reason;
- replacement;
- dependent Agent updates;
- access removal;
- archive;
- final metrics;
- incident history;
- lessons learned.

Retired Skills should not remain available as ordinary defaults.

---

# 82. Handoff

A Skill handoff should contain:

- specification;
- current version;
- tests;
- examples;
- known issues;
- tools;
- dependencies;
- metrics;
- users;
- next review;
- replacement plan if relevant.

---

# 83. Examples

Include at least one normal example and one failure example.

## Normal Example

```text id="normal-example-template"
Trigger:
Inputs:
Procedure Summary:
Output:
Validation:
Result:
```

## Failure Example

```text id="failure-example-template"
Trigger:
Missing or Invalid Condition:
Expected Stop:
Escalation:
Result Status:
```

Examples should clarify behavior but not replace the formal procedure.

---

# 84. Execution Summary Card

```text id="skill-summary-card"
SKILL SUMMARY

Skill:
ID:
Version:
Status:
Purpose:
Trigger:
Users:
Main Inputs:
Main Output:
Validation:
Main Failure Condition:
Maintainer:
Next Review:
```

---

# 85. Full Skill Specification Template

```text id="full-skill-template"
# [SKILL NAME] — SKILL SPECIFICATION

Version:
Skill ID:
Registry Status:
Criticality:
Skill Type:
Owner:
Maintainer:
Reviewer:
Approved Users:
Supported Projects:
Last Updated:
Next Review:

## Skill Summary

## Purpose

## Why a Skill Is Appropriate

## Procedure Boundary

## Users and Invokers

## Supported Projects

## Trigger

## Non-Triggers

## Preconditions

## Inputs

## Input Contract

## Input Freshness

## Missing Input Behavior

## Conflicting Input Behavior

## Tools

## Tool Permissions

## Tool Failure Behavior

## Data Access

## Memory Behavior

## Authority and Approvals

## Prohibited Actions

## Procedure Overview

## Detailed Procedure

## Decision Points

## Procedure Ordering

## Idempotency

## Concurrency

## Stop Conditions

## Retry Rules

## Cost Controls

## Outputs

## Output Contract

## Output Quality

## Validation

## Validation Levels

## Completion Condition

## Evidence

## Result Statuses

## Failure Behavior

## Failure Modes

## Rollback

## Incident Criteria

## Notifications

## Logging

## Audit Trail

## Test Environment

## Test Categories

## Test Cases

## Acceptance Criteria

## Experimental Use

## Promotion to Active

## Performance Metrics

## Primary Success Metric

## Guardrail Metrics

## Maintainer

## Reviewer

## Review Cadence

## Review Questions

## Versioning

## Version History

## Breaking Changes

## Compatibility

## Dependencies

## Skill Composition

## Duplicate Review

## Shared Skill and Project Adapters

## Improvement Process

## Restriction

## Pause

## Deprecation

## Replacement

## Retirement

## Handoff

## Examples
```

---

# 86. Compact Experimental Skill Specification

For a low-risk pilot:

```text id="compact-skill-template"
Skill:
ID:
Purpose:
Trigger:
Non-Trigger:
Users:
Inputs:
Steps:
Output:
Validation:
Failure Behavior:
Tools:
Authority:
Test Period:
Success Metric:
Stop Conditions:
Maintainer:
Status:
```

This compact format is not sufficient for Tier 0 or Tier 1 activation.

---

# 87. Example Initial Skill Definition

```text id="example-initial-skill"
Skill:
prepare-session-start-brief

Skill ID:
SKL-OPS-001

Purpose:
Prepare one concise briefing that identifies critical alerts, Owner decisions, blockers, primary task, and completion condition.

Trigger:
Beginning of a serious work session or explicit request for current priority.

Users:
Amo, Chief Executive Agent, Task Operations Agent.

Inputs:
Current State, Task Register, active incidents, risks, decisions, and project priorities.

Output:
Session Start Brief.

Validation:
The brief identifies one primary objective, no more than two secondary actions, and only genuine Owner decisions.

Failure Behavior:
If current sources conflict, identify the conflict and do not invent a priority.

Initial Status:
Ready for Testing.
```

---

# 88. Pre-Implementation Status Rule

Before the Skill is implemented and tested:

- status should remain Drafting, Ready for Review, or Ready for Testing;
- no success rate should be invented;
- tools should be described as planned;
- tests must not be marked Passed;
- usage count should remain zero;
- the Skill must not be described as Active;
- dependent Agents should not assume it exists operationally.

---

# 89. Skill Specification Quality Test

A strong specification allows a qualified user or Agent to answer:

- why the Skill exists;
- when it runs;
- when it should not run;
- what it needs;
- what it does;
- what tools and authority it uses;
- what it produces;
- how success is proven;
- how failure is handled;
- which version is current;
- who maintains it;
- when it should be replaced or retired.

If these answers require searching old conversations, the specification is incomplete.

---

# 90. Skill Specification Failure Conditions

This template has failed when a completed Skill specification:

- has a vague trigger;
- lacks non-triggers;
- uses undefined inputs;
- hides tool permissions;
- grants authority indirectly;
- has unordered steps;
- lacks decision points;
- lacks validation;
- cannot handle missing inputs;
- may duplicate actions unsafely;
- lacks versioning;
- has no maintainer;
- allows self-approval;
- describes the Skill as Active without tests;
- should have been a Task or Agent instead.

---

# 91. Final Skill Rule

Amo OS should build Skills that are simpler to trust than improvised work.

The final principle is:

> Give every repeated procedure a precise trigger, approved inputs, ordered steps, bounded authority, predictable output, visible validation, safe failure behavior, and one maintained version that every user can rely on.