# AMO OS — PROJECT DEFINITION TEMPLATE

Version: 0.1  
Owner: Amo  
Authority: Standard Project Source-of-Truth Template  
Primary Language: English  
Status: Active Draft  
Last Updated: 2026-08-04

## 1. Purpose

This template defines the required structure for every major Amo OS project.

It exists to create one authoritative project file that answers:

- What is the project?
- Why does it exist?
- Who is it for?
- What problem does it solve?
- What is the full long-term vision?
- What belongs in the first operational release?
- What is intentionally excluded?
- How should the product work?
- What business and financial rules apply?
- What data, roles, tools, and systems are required?
- What risks and assumptions remain?
- What does completion mean?
- What should happen next?

The purpose is to prevent:

- requirements being scattered across chats and prompts;
- uncontrolled scope growth;
- attractive designs hiding missing functionality;
- technical work beginning without a defined outcome;
- old instructions conflicting with newer decisions;
- repeated explanation to Codex, Agents, developers, or collaborators;
- projects remaining permanently “in progress.”

---

# 2. Core Project Definition Principle

A project definition should separate:

- confirmed facts;
- Owner decisions;
- working assumptions;
- future ideas;
- implementation status;
- first-release commitments.

The final rule is:

> One project should have one current definition, one clear first release, one current milestone, and one truthful statement of what is not yet built.

---

# 3. How to Use This Template

Create one file for each major project:

```text id="3mhn3p"
projects/<project-name>/PROJECT_DEFINITION.md
```

Recommended first projects:

```text id="1ytr96"
projects/atlas/PROJECT_DEFINITION.md
projects/alireza-universe/PROJECT_DEFINITION.md
projects/morteza-carwash/PROJECT_DEFINITION.md
projects/tarane/PROJECT_DEFINITION.md
```

When completing the template:

- preserve all approved requirements;
- identify contradictions;
- prefer the latest authorized decision;
- mark unverified claims as assumptions;
- move optional ideas into future phases;
- do not claim implementation without evidence;
- link tasks, changes, risks, decisions, and repositories.

---

# 4. Project Header

```text id="c82wba"
Project Name:
Project ID:
Project Version:
Owner:
Project Manager:
Status:
Priority:
Criticality:
Primary Language:
Created:
Last Updated:
Next Review:
Authoritative File:
```

Recommended Project ID format:

```text id="xqh0l1"
PRJ-<NAME>-<NUMBER>
```

Examples:

```text id="m7w7np"
PRJ-ATLAS-001
PRJ-UNIVERSE-001
PRJ-CARWASH-001
PRJ-TARANE-001
```

---

# 5. Project Status

Use one current status.

## Idea

The concept exists, but validation and definition are incomplete.

## Defining

Requirements, users, scope, and value are being consolidated.

## Validating

The project is testing demand, feasibility, or business assumptions.

## Ready for Implementation

The first release, requirements, authority, and dependencies are clear.

## Recovering

Existing code, data, accounts, or documentation are being recovered.

## In Development

Implementation is actively occurring.

## Testing

Core workflows are being verified.

## Pilot

Limited real users or operations are testing the project.

## Active

The project is operational for its intended current scope.

## Active with Limitations

Operational, but meaningful gaps or restrictions remain.

## Paused

Temporarily not receiving active work.

## Blocked

Cannot proceed because of a material dependency.

## Maintenance

Core delivery is complete and only support or improvement continues.

## Closing

The project is being shut down or transferred.

## Closed

No active operation remains.

## Archived

Preserved for history.

---

# 6. Executive Summary

Write a concise explanation of:

- what the project is;
- who it serves;
- its main value;
- its current stage;
- its immediate goal.

Template:

```text id="2ni83b"
[Project Name] is a [product/system/service] for [target users].

It solves [primary problem] by [main method].

The long-term vision is [vision].

The current project stage is [status].

The immediate objective is [next milestone or first-release goal].
```

---

# 7. Project Purpose

Explain why the project should exist.

Include:

- problem;
- desired change;
- value to users;
- value to Amo;
- strategic role.

Questions:

1. What pain or opportunity creates the need?
2. Why is the current alternative insufficient?
3. What would improve if the project succeeds?
4. Why does this project deserve attention now?
5. How does it fit the wider Amo OS portfolio?

---

# 8. Problem Statement

Use a direct structure:

> [Target user] experiences [problem] because [cause], resulting in [negative consequence].

Example:

> Atlas operators struggle to understand capital, account balances, event exposure, bonus rollover, and profitability because operational records are spread across identities, platforms, spreadsheets, and manual steps, resulting in financial uncertainty and avoidable errors.

The problem statement should not describe the solution yet.

---

# 9. Target Users

Define each meaningful user group.

For every user type, record:

```text id="j1cfsp"
User Type:
Description:
Primary Need:
Main Actions:
Permissions:
Pain Points:
Success Outcome:
Priority:
```

Possible user groups:

- Owner;
- administrator;
- manager;
- worker;
- shareholder;
- customer;
- creator;
- artist;
- accountant;
- visitor;
- subscriber;
- partner;
- investor.

Avoid creating roles that do not serve a real workflow.

---

# 10. Primary User

Identify the most important first-release user.

```text id="w48vfh"
Primary User:
Why this user comes first:
Main job to be done:
Most important workflow:
What success looks like:
```

A project with many user types should still identify one primary first-release user.

---

# 11. Secondary Users

List users who matter but should not control first-release scope.

For each secondary user, state:

- why they matter;
- what minimum access they need;
- what can wait until later.

---

# 12. User Problems

Recommended table:

| User Type | Problem | Frequency | Severity | Current Workaround | First-Release Importance |
|---|---|---:|---:|---|---|

Use evidence where available.

Do not treat imagined user preferences as facts.

---

# 13. Jobs to Be Done

For each main user:

> When [situation], I want to [action], so I can [desired result].

Example:

> When I finish an Atlas operating cycle, I want to reconcile deposits, withdrawals, bets, bonuses, expenses, and outcomes, so I can know the real profit and remaining capital.

---

# 14. Value Proposition

Define why the user would choose this project.

Template:

```text id="qwsiep"
For:
Who need:
The project provides:
Unlike:
Its strongest advantage is:
```

The value proposition should remain understandable without technical language.

---

# 15. Full Vision

Describe the mature long-term project.

The full vision may include:

- advanced features;
- additional users;
- automation;
- integrations;
- marketplace;
- analytics;
- AI;
- mobile applications;
- monetization;
- international expansion;
- advanced design.

The full vision is not the first-release commitment.

Label it clearly:

> Long-Term Vision — Not All Included in First Release.

---

# 16. First Operational Release

Define the smallest release that creates real end-to-end value.

It should include:

- primary user;
- core workflow;
- required roles;
- essential data;
- minimum reporting;
- essential safety;
- deployment or operational environment;
- support and recovery instructions.

Template:

```text id="nu0uey"
First Release Name:
Primary User:
Primary Problem:
Core Workflow:
Required Features:
Required Roles:
Required Data:
Required Reports:
Required Integrations:
Required Controls:
Excluded Features:
Launch Condition:
```

---

# 17. First-Release Test

A first release is valid only if:

- one real user can complete the main workflow;
- data are saved correctly;
- permissions are enforced;
- important calculations are correct;
- errors are visible;
- recovery is possible;
- the result has practical value.

A landing page alone is not a first operational release when the project requires authentication, data, roles, or business logic.

---

# 18. First-Release Scope Table

| Feature or Workflow | Required | Reason | Owner | Status | Evidence |
|---|---:|---|---|---|---|

Only include features necessary for the first real value cycle.

---

# 19. Explicit Exclusions

List what is not included in the first release.

Examples:

- native mobile app;
- advanced AI automation;
- marketplace;
- full 3D experience;
- social feed;
- advanced analytics;
- multi-country support;
- automated financial execution;
- complex subscription tiers.

Explicit exclusions protect the milestone.

---

# 20. Future Phases

Recommended structure:

## Phase 2

What becomes possible after the first release is stable.

## Phase 3

Expansion, automation, or monetization.

## Phase 4

Long-term ecosystem or platform vision.

For each phase, include:

- purpose;
- dependencies;
- entry conditions;
- major features;
- risks.

Future phases should not silently enter current scope.

---

# 21. Project Principles

Define project-specific rules that guide choices.

Examples:

- mobile-first;
- simple English;
- minimum number of actions;
- financial truth over attractive reporting;
- privacy by default;
- no autonomous real-money execution;
- editable source preserved;
- role-based access enforced;
- user consent required;
- functionality before visual expansion.

---

# 22. Non-Negotiable Requirements

List requirements that cannot be removed without Owner approval.

Examples:

- Owner has full control;
- financial totals reconcile;
- users see only authorized data;
- backups are verified;
- customer images remain private;
- all critical actions create evidence;
- account roles are enforced;
- no secret exists in source code;
- application works on mobile.

These should link to relevant decisions and policies.

---

# 23. Business Rules

Business rules define how the project operates.

Recommended format:

| Rule ID | Rule | Applies To | Authority | Source | Status |
|---|---|---|---|---|---|

Example Rule ID format:

```text id="80a6f3"
BR-<PROJECT>-<NUMBER>
```

Examples:

- profit-sharing calculation;
- bonus eligibility;
- account-retirement rule;
- booking deposit;
- marketplace commission;
- customer access;
- administrator permissions;
- cancellation;
- exclusivity.

Business rules must not remain hidden only in code.

---

# 24. Role Model

Recommended table:

| Role | Purpose | May View | May Create | May Modify | May Approve | May Delete |
|---|---|---|---|---|---|---|

Include:

- Owner;
- Admin;
- Manager;
- Worker;
- Customer;
- Project-specific roles.

For each role, define:

- default access;
- restricted data;
- approval limits;
- escalation path.

---

# 25. Permission Principles

State:

- least privilege;
- project separation;
- no role self-expansion;
- Owner override;
- temporary access expiry;
- sensitive actions require approval;
- permission changes are registered.

Link to:

- `02-governance/DATA_AUTHORITY_POLICY.md`;
- `02-governance/APPROVAL_MATRIX.md`;
- `01-constitution/HUMAN_OVERRIDE_POLICY.md`.

---

# 26. Core User Workflows

For every core workflow, use:

```text id="mjhr81"
Workflow ID:
Workflow Name:
Primary User:
Trigger:
Preconditions:
Steps:
Decision Points:
Data Created or Changed:
Notifications:
Errors:
Approval:
Completion Condition:
Evidence:
```

Recommended Workflow ID format:

```text id="5hhvla"
WF-<PROJECT>-<NUMBER>
```

---

# 27. End-to-End Workflow Standard

Every first-release workflow should cover:

1. entry;
2. authentication where needed;
3. permission check;
4. user input;
5. validation;
6. business logic;
7. data storage;
8. result;
9. notification or confirmation;
10. error handling;
11. audit evidence;
12. recovery or correction.

A workflow is incomplete when it stops at a visual form without functional processing.

---

# 28. Main User Journey

Describe the primary user’s complete journey.

Example format:

```text id="owg6gc"
Discover
→ Register
→ Receive or obtain access
→ Complete setup
→ Perform core action
→ Receive result
→ Review history
→ Get support or correct error
→ Return for repeated value
```

Identify where users may abandon or become confused.

---

# 29. Feature Register

Recommended table:

| Feature ID | Feature | User | Phase | Priority | Status | Dependency | Done When |
|---|---|---|---|---|---|---|---|

Feature ID format:

```text id="b4x32y"
FEAT-<PROJECT>-<NUMBER>
```

Feature status should distinguish:

- proposed;
- approved;
- designed;
- implemented;
- tested;
- active;
- deferred;
- removed.

---

# 30. Data Model Overview

List the main entities.

Template:

```text id="8cd3ee"
Entity:
Purpose:
Owner:
Key Fields:
Relationships:
Sensitivity:
Source of Truth:
Retention:
Deletion Rule:
```

Examples:

- User;
- Role;
- Account;
- Identity;
- Transaction;
- Event;
- Booking;
- Design;
- Service;
- Receipt;
- Investment;
- Project;
- Notification.

Do not finalize technical schema before understanding business relationships.

---

# 31. Data Relationships

Recommended table:

| Parent Entity | Relationship | Child Entity | Required | Business Meaning |
|---|---|---|---:|---|

Example:

| Identity | has many | Platform Accounts | Yes | One real operational identity may use several approved platform accounts |

Relationships should support:

- reporting;
- permissions;
- reconciliation;
- deletion;
- audit.

---

# 32. Data Classification

For every sensitive entity, classify:

- Public;
- Internal;
- Confidential;
- Highly Confidential;
- Restricted.

Record special handling for:

- financial records;
- identity information;
- customer images;
- private communications;
- credentials;
- health or body-related images;
- account access.

---

# 33. Source of Truth

For each major information type, record:

| Information | Authoritative Source | Maintainer | Update Method | Backup |
|---|---|---|---|---|

Examples:

- project requirements;
- users;
- financial ledger;
- source code;
- designs;
- credentials;
- task state;
- decisions.

Agent memory must not be listed as the authoritative source.

---

# 34. Data Quality Requirements

Define:

- required fields;
- uniqueness;
- validation;
- freshness;
- reconciliation;
- duplicate handling;
- corrections;
- audit history.

For financial projects, include:

- dated balances;
- source transaction reference;
- currency;
- original versus adjusted values;
- unresolved differences.

---

# 35. Financial Model

Where applicable, define:

- source of funds;
- costs;
- pricing;
- revenue;
- commissions;
- profit allocation;
- taxes or fees;
- refunds;
- protected capital;
- settlement;
- reporting periods.

Recommended table:

| Financial Rule | Formula or Method | Source | Reviewer | Effective Date |
|---|---|---|---|---|

---

# 36. Formula Standard

Any formula affecting real money should include:

- variable definitions;
- full formula;
- sample calculations;
- rounding;
- edge cases;
- invalid input behavior;
- historical treatment;
- independent review;
- reconciliation.

Do not place critical business logic only in UI code.

---

# 37. Monetization

Define the current monetization hypothesis.

Possible models:

- subscription;
- transaction fee;
- commission;
- paid design;
- booking deposit;
- service fee;
- profit share;
- digital product;
- consultation;
- advertising;
- premium access.

Template:

```text id="3hzuvm"
Payer:
What they pay for:
Price hypothesis:
Payment timing:
Main cost:
Expected margin:
Refund or cancellation:
Validation method:
Current evidence:
```

---

# 38. Market and Customer Validation

Record:

- target segment;
- evidence of need;
- interviews;
- prototype feedback;
- paid tests;
- usage;
- willingness to pay;
- main objections.

Status options:

- Not Started;
- Weak Evidence;
- Some Evidence;
- Strong Evidence;
- Paid Validation;
- Rejected.

Compliments alone do not equal validation.

---

# 39. Success Metrics

Metrics should measure value, not only activity.

Possible categories:

## User Value

- workflow completion;
- time saved;
- error reduction;
- repeated use;
- satisfaction.

## Business

- revenue;
- paid customers;
- margin;
- retention;
- cost per customer.

## Operational

- reconciliation rate;
- task completion;
- report accuracy;
- support load.

## Quality and Safety

- permission failures;
- incidents;
- backup success;
- financial differences;
- data errors.

---

# 40. Primary Success Metric

Define one main current metric.

```text id="m2j8ic"
Primary Success Metric:
Definition:
Current Baseline:
First Target:
Measurement Source:
Review Frequency:
```

The metric should match the current project phase.

---

# 41. Guardrail Metrics

Guardrails prevent success from creating hidden harm.

Examples:

- financial discrepancy rate;
- unauthorized access;
- customer complaints;
- support burden;
- refund rate;
- Agent correction rate;
- system cost;
- failed backups;
- privacy incidents.

---

# 42. Technical Environment

Record:

```text id="j7lx86"
Repository:
Repository Owner:
Primary Branch:
Application Stack:
Database:
Authentication:
File Storage:
Deployment:
Domain:
Analytics:
Monitoring:
Email:
Payments:
External APIs:
Development Device:
```

Use `Pending Verification` when unknown.

---

# 43. Architecture Overview

Explain the major components in plain language.

Example:

```text id="p8jip0"
Frontend:
What users interact with.

Backend:
Business logic and protected actions.

Database:
Authoritative operational records.

Authentication:
User identity and role enforcement.

Storage:
Images, documents, and exports.

External Services:
Payments, email, analytics, or AI.

Admin Interface:
Management and review.
```

Do not create unnecessary technical complexity before the first release.

---

# 44. Integration Register

Recommended table:

| Integration | Purpose | Data Shared | Permission | Owner | Cost | Fallback | Status |
|---|---|---|---|---|---|---|---|

Integrations should link to `07-registers/TOOL_AND_SUBSCRIPTION_REGISTER.md`.

---

# 45. Tool and Provider Decisions

For each important provider, record:

- why selected;
- alternatives;
- account owner;
- cost;
- data access;
- export method;
- lock-in;
- fallback;
- review trigger.

Do not choose providers only because they are familiar or visually attractive.

---

# 46. Design Direction

Define:

- desired emotional effect;
- visual personality;
- typography;
- layout;
- motion;
- imagery;
- accessibility;
- mobile behavior;
- desktop behavior;
- performance limits.

Separate:

- design principles;
- approved references;
- experimental ideas;
- final implementation status.

---

# 47. Creative Quality Standard

Where visual quality matters, state:

- what should feel premium;
- what must remain realistic;
- what should not become generic;
- what motion supports the experience;
- where imagery is required;
- how distortion or stretching is prevented;
- which design decisions require Owner review.

---

# 48. Accessibility

Define minimum requirements:

- readable text;
- sufficient contrast;
- keyboard access where relevant;
- clear form labels;
- error explanation;
- touch-target size;
- responsive layout;
- reduced-motion consideration;
- alternative text;
- simple language.

Accessibility should not be postponed automatically.

---

# 49. Mobile and Desktop Requirements

Record:

- primary device;
- minimum widths;
- navigation behavior;
- table behavior;
- form behavior;
- modal behavior;
- performance expectations;
- offline or weak-connection needs.

For Amo’s projects, mobile usability should normally be treated as essential.

---

# 50. Security Requirements

Define:

- authentication;
- MFA where needed;
- role enforcement;
- secret handling;
- logging;
- session control;
- rate limiting where relevant;
- file access;
- provider ownership;
- production access;
- incident response;
- vulnerability handling.

Link to relevant security and data policies.

---

# 51. Privacy Requirements

Define:

- personal data collected;
- reason;
- consent;
- visibility;
- retention;
- deletion;
- download or export;
- third-party processing;
- cross-project separation;
- backup treatment.

Do not collect data merely because it may be useful later.

---

# 52. Legal, Platform, and Compliance Constraints

Record any material:

- platform terms;
- identity requirements;
- contracts;
- intellectual-property issues;
- privacy obligations;
- financial restrictions;
- local requirements;
- age restrictions;
- content restrictions.

Status should distinguish:

- verified;
- requires review;
- unknown;
- prohibited.

---

# 53. Project Risks

Link to the central Risk Register and project-specific risks.

Recommended table:

| Risk ID | Risk | Probability | Impact | Owner | Control | Status |
|---|---|---|---|---|---|---|

Include only the most material risks in the main Project Definition.

---

# 54. Project Assumptions

Recommended table:

| Assumption ID | Assumption | Confidence | Used By | Validation | Review Trigger |
|---|---|---|---|---|---|

Critical low-confidence assumptions should be tested before expensive implementation.

---

# 55. Project Decisions

Recommended table:

| Decision ID | Decision | Status | Effective Date | Review Trigger |
|---|---|---|---|---|

This section should summarize decisions, not duplicate the full Decision Log.

---

# 56. Dependencies

List internal and external dependencies.

Possible categories:

- device;
- repository;
- account;
- provider;
- data;
- payment;
- design;
- legal review;
- Owner approval;
- partner;
- customer;
- Agent;
- Skill.

For each dependency, state:

- owner;
- status;
- failure consequence;
- fallback.

---

# 57. Constraints

Possible constraints:

- budget;
- device;
- time;
- staffing;
- account access;
- provider limits;
- data quality;
- legal uncertainty;
- project complexity;
- mobile-first needs;
- Owner attention.

Constraints should influence scope.

---

# 58. Project Budget

Where known, record:

```text id="87qfwi"
Approved Budget:
Protected Funds:
Available Funds:
Expected Costs:
Recurring Costs:
Contingency:
Approval Authority:
Review Trigger:
```

If unknown, use:

> Pending current financial verification.

---

# 59. Milestones

Recommended table:

| Milestone ID | Milestone | Entry Condition | Done When | Owner | Status |
|---|---|---|---|---|---|

Milestone ID format:

```text id="crn5jo"
MS-<PROJECT>-<NUMBER>
```

Each milestone should produce a usable outcome, not only internal activity.

---

# 60. Current Milestone

```text id="2y1tj1"
Current Milestone:
Purpose:
Entry Condition:
Required Tasks:
Completion Condition:
Owner:
Target Trigger:
Status:
```

A project should normally have one current major milestone.

---

# 61. Current Primary Task

Link one task from `07-registers/TASK_REGISTER.md`.

```text id="5vcx1h"
Primary Task ID:
Primary Task:
Why it matters:
Done when:
Current blocker:
Next action:
```

---

# 62. Backlog

The Project Definition should summarize backlog categories rather than include unlimited task detail.

Recommended sections:

- First Release;
- Required Later;
- Improvement;
- Research;
- Deferred Vision;
- Rejected or Removed.

Detailed execution belongs in the Task Register.

---

# 63. Definition of Done

Define completion at several levels.

## Feature Done

- implementation complete;
- tests pass;
- permissions work;
- documentation updated;
- evidence exists.

## Milestone Done

- all critical features pass;
- user workflow works end to end;
- risks are acceptable;
- deployment or operational state is verified.

## First Release Done

- primary user receives practical value;
- data and roles work;
- support and recovery exist;
- Owner approves launch.

## Project Done

Use only when the project’s defined objective has genuinely been completed or the project is formally closed.

---

# 64. Acceptance Tests

Recommended table:

| Test ID | Workflow or Requirement | Test | Expected Result | Evidence | Status |
|---|---|---|---|---|---|

Test ID format:

```text id="wvcxsj"
TEST-<PROJECT>-<NUMBER>
```

Acceptance tests should represent real user outcomes.

---

# 65. Review Requirements

Define required review for:

- financial logic;
- security;
- privacy;
- user roles;
- production deployment;
- design;
- legal constraints;
- completion.

High-risk work should not be self-approved.

---

# 66. Backup and Recovery

Record:

- backup assets;
- backup frequency;
- Backup IDs;
- known-good state;
- restore procedure;
- recovery time;
- recovery owner;
- last restore test.

Use `Pending` honestly when not implemented.

---

# 67. Project Handoff

State what must exist before handoff:

- repository;
- database ownership;
- account inventory;
- project definition;
- current state;
- task register;
- known issues;
- backup;
- restore guide;
- beginner guide;
- next milestone.

---

# 68. Beginner Operating Guide

Every operational project should eventually contain:

```text id="7fyj6j"
START_HERE_SIMPLE_GUIDE.md
```

It should explain:

- how to open the project;
- how to run it;
- how to use core workflows;
- how to add or manage users;
- how to read reports;
- what common errors mean;
- how to stop unsafe activity;
- how to recover;
- where to ask for technical help.

---

# 69. Communication and Notification

Define:

- who receives project updates;
- what requires Amo;
- what may be grouped;
- what requires immediate escalation;
- what can remain silent;
- what external messages require approval.

Link to `05-operations/COMMUNICATION_POLICY.md` and `05-operations/NOTIFICATION_POLICY.md`.

---

# 70. Agent Involvement

Recommended table:

| Agent ID | Role in Project | Authority | Inputs | Outputs | Status |
|---|---|---|---|---|---|

No Agent should be listed as Active without technical implementation and evidence.

---

# 71. Skill Involvement

Recommended table:

| Skill ID | Skill | Use Case | Version | Status |
|---|---|---|---|---|

List only Skills actually relevant to the project.

---

# 72. Codex Use

Define:

- repository access;
- branch rules;
- task format;
- allowed changes;
- prohibited actions;
- testing;
- evidence;
- review;
- deployment authority.

Every substantial Codex assignment should use `08-templates/CODEX_TASK_TEMPLATE.md`.

---

# 73. Source Document History

Record which prior sources were consolidated.

| Source | Date | Content Used | Status |
|---|---|---|---|

Possible status:

- Integrated;
- Partially Integrated;
- Superseded;
- Historical Reference;
- Conflict Requires Decision.

This section prevents old prompts from remaining secretly active.

---

# 74. Requirement Conflict Record

Use when sources conflict.

```text id="n1z16p"
Conflict ID:
Requirement A:
Source A:
Requirement B:
Source B:
Impact:
Recommended Resolution:
Decision Required:
Decision ID:
Resolved:
```

No developer or Agent should silently choose between material conflicts.

---

# 75. Known Gaps

List:

- missing information;
- unverified implementation;
- unavailable access;
- unclear rules;
- missing evidence;
- incomplete testing;
- deferred scope.

Known gaps should be visible without reading the entire file.

---

# 76. Current Blockers

Recommended table:

| Blocker | Type | Owner | Action Required | Escalation Trigger | Status |
|---|---|---|---|---|---|

A blocker should always have a next action.

---

# 77. Stop Conditions

A project should pause, reduce scope, or close when:

- risk becomes unacceptable;
- project lacks user value;
- cost exceeds potential return;
- legal or provider constraints make operation unsafe;
- protected capital is threatened;
- Owner control cannot be established;
- recovery is impossible;
- continued work creates repeated scope without completion.

Project-specific stop conditions should be stated explicitly.

---

# 78. Launch Conditions

A first release may launch only when:

- core workflows pass;
- roles and permissions work;
- data are protected;
- important formulas pass review;
- backup exists;
- recovery instructions exist;
- known severe risks are controlled;
- Owner approves;
- the release is truthfully described.

---

# 79. Post-Launch Monitoring

Define:

- monitoring period;
- error metrics;
- user feedback;
- financial checks;
- permission checks;
- support;
- cost;
- rollback trigger;
- review date.

Launch does not end project governance.

---

# 80. Project Review

Recommended review questions:

1. Does the project still solve an important problem?
2. Is the first-release scope still controlled?
3. What real evidence has changed?
4. What milestone moved?
5. What is blocked?
6. Are financial assumptions current?
7. Are risks increasing?
8. Is Owner attention being used well?
9. Should scope expand, contract, pause, or close?
10. What is the next primary task?

---

# 81. Update Procedure

When this file changes:

1. identify the approved source;
2. create or link a Change ID if material;
3. update version;
4. update Last Updated;
5. update affected tasks and tests;
6. mark old requirements superseded;
7. notify affected roles;
8. preserve history.

Do not replace the Project Definition with a new prompt.

---

# 82. Project Definition Summary

At the top or end of the completed project file, maintain:

```text id="u1emfm"
PROJECT SUMMARY

Project:
Status:
Priority:
Primary User:
Primary Problem:
First Release:
Current Milestone:
Primary Task:
Main Blocker:
Critical Risk:
Owner Decision Required:
Next Review:
```

This enables rapid project orientation.

---

# 83. Full Project Definition Template

```text id="0mx9eh"
# [PROJECT NAME] — PROJECT DEFINITION

Version:
Project ID:
Owner:
Project Manager:
Status:
Priority:
Last Updated:
Next Review:

## Project Summary

Primary User:
Primary Problem:
First Release:
Current Milestone:
Primary Task:
Main Blocker:
Critical Risk:
Decision Required:

## Executive Summary

## Purpose

## Problem Statement

## Strategic Role

## Target Users

## Primary User

## User Problems

## Jobs to Be Done

## Value Proposition

## Full Vision

## First Operational Release

## First-Release Scope

## Explicit Exclusions

## Future Phases

## Project Principles

## Non-Negotiable Requirements

## Business Rules

## Roles and Permissions

## Core Workflows

## Main User Journey

## Feature Register

## Data Model

## Data Relationships

## Data Classification

## Source of Truth

## Data Quality

## Financial Model

## Monetization

## Validation Evidence

## Success Metrics

## Guardrail Metrics

## Technical Environment

## Architecture

## Integrations

## Tools and Providers

## Design Direction

## Mobile and Desktop

## Accessibility

## Security

## Privacy

## Legal and Platform Constraints

## Risks

## Assumptions

## Decisions

## Dependencies

## Constraints

## Budget

## Milestones

## Current Milestone

## Primary Task

## Backlog

## Definition of Done

## Acceptance Tests

## Review Requirements

## Backup and Recovery

## Handoff Requirements

## Beginner Guide

## Communications

## Agents

## Skills

## Codex Use

## Source History

## Requirement Conflicts

## Known Gaps

## Current Blockers

## Stop Conditions

## Launch Conditions

## Post-Launch Monitoring

## Review Process

## Change History
```

---

# 84. Compact Early-Stage Project Definition

For a project still being validated:

```text id="mwx7sy"
Project:
Owner:
Status:

Problem:
Target User:
Proposed Value:
Current Evidence:
Main Assumptions:
First Test:
Budget Limit:
Success Condition:
Failure Condition:
Next Decision:
```

This compact version should later expand before implementation.

---

# 85. Project Definition Quality Test

A strong Project Definition allows a new qualified person or Agent to answer:

- what is being built;
- why;
- for whom;
- what comes first;
- what is excluded;
- how it works;
- where data live;
- who may do what;
- how money works;
- what is risky;
- how success is tested;
- what task should happen next.

If the reader must search several old conversations to answer these questions, the definition is incomplete.

---

# 86. Project Definition Failure Conditions

This template has failed when a completed project file:

- mixes first release with long-term vision;
- hides unresolved conflicts;
- treats assumptions as facts;
- lacks one primary user;
- lacks core workflow;
- lacks business rules;
- lacks data authority;
- lacks completion tests;
- lists features without value;
- claims implementation without evidence;
- does not identify the next task;
- requires old chats to understand the project.

---

# 87. Final Project Definition Rule

Amo OS projects should become easier to understand as they grow, not harder.

The final principle is:

> Preserve the full vision, control the first release, define the real workflows, record the rules and evidence, and give every project one current source of truth that can guide people, Agents, and code.