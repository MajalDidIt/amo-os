# AMO OS — PROJECT HANDOFF TEMPLATE

Version: 0.1  
Owner: Amo  
Authority: Standard Project Transfer and Continuation Package  
Primary Language: English  
Status: Active Draft  
Last Updated: 2026-08-04

## 1. Purpose

This template defines how a project should be handed from:

- one device to another;
- one person to another;
- one Agent to another;
- one Project Manager to another;
- one development environment to another;
- one provider to another;
- one work session to another;
- active development into maintenance;
- incident response back into normal operation.

It exists to answer:

- What is being transferred?
- Why is the handoff happening?
- What is the current project state?
- What has been completed?
- What remains unfinished?
- Where are the source code, data, designs, accounts, and documents?
- Who owns each system?
- Which access permissions are required?
- What is currently working or broken?
- Which risks, assumptions, decisions, and blockers matter?
- What should the receiving party do first?
- How can the previous state be restored?
- When is the handoff officially accepted?

The purpose is to prevent:

- code loss;
- hidden local files;
- missing credentials;
- unclear ownership;
- undocumented business rules;
- repeated repository inspection;
- unfinished work being mistaken for completed work;
- providers remaining under the wrong account;
- Agents continuing with stale context;
- a receiving person being unable to operate the project.

---

# 2. Core Handoff Principle

A handoff is not complete because files were copied or a repository link was sent.

A complete handoff transfers:

- ownership;
- source;
- data;
- context;
- authority;
- current state;
- evidence;
- operational knowledge;
- recovery ability;
- next responsibility.

The final rule is:

> A project is not handed over until the receiving party can locate it, access it, understand it, run it, verify it, recover it, and continue the correct next task independently.

---

# 3. Relationship to Other Amo OS Documents

Every material handoff should comply with:

- `PROJECT_DEFINITION.md`;
- `CURRENT_STATE.md`;
- `07-registers/TASK_REGISTER.md`;
- `07-registers/DECISION_LOG.md`;
- `07-registers/ASSUMPTION_LOG.md`;
- `07-registers/RISK_REGISTER.md`;
- `07-registers/CHANGE_REGISTER.md`;
- `07-registers/INCIDENT_REGISTER.md`;
- `07-registers/BACKUP_REGISTER.md`;
- `07-registers/TOOL_AND_SUBSCRIPTION_REGISTER.md`;
- `02-governance/DATA_AUTHORITY_POLICY.md`;
- `02-governance/SOURCE_OF_TRUTH_POLICY.md`;
- `06-continuity/PROJECT_HANDOFF_STANDARD.md`;
- `06-continuity/REPOSITORY_RECOVERY_PROTOCOL.md`;
- `08-templates/CODEX_TASK_TEMPLATE.md`;
- relevant Agent and Skill specifications.

The Project Definition explains the project.

The Current State explains where it stands.

This handoff package transfers responsibility and proves that the receiver can continue.

---

# 4. When to Use This Template

Use this template when:

- moving work from Windows to Mac;
- transferring repositories to Amo-controlled GitHub;
- handing a project from a friend or developer to Amo;
- moving work between Codex sessions;
- replacing a Project Manager;
- changing a technical provider;
- changing a database or deployment account;
- pausing and later restarting a project;
- transferring incident recovery to normal operations;
- assigning the project to a new Agent;
- preparing the project for sale, partnership, or maintenance.

A compact handoff may be used for a small low-risk task, but full projects should use this complete template.

---

# 5. Handoff Header

```text id="handoff-header"
HANDOFF ID:
PROJECT:
PROJECT ID:
HANDOFF TYPE:
HANDOFF STATUS:
CRITICALITY:
SENDING PARTY:
RECEIVING PARTY:
OWNER:
HANDOFF COORDINATOR:
TECHNICAL REVIEWER:
DATE STARTED:
TARGET ACCEPTANCE DATE:
DATE COMPLETED:
RELATED TASK:
RELATED CHANGE:
RELATED BACKUP:
RELATED INCIDENT:
```

Recommended Handoff ID:

```text id="handoff-id"
HND-<PROJECT>-<YEAR>-<NUMBER>
```

Examples:

```text id="handoff-examples"
HND-ATLAS-2026-001
HND-CARWASH-2026-002
HND-TARANE-2026-003
HND-ORG-2026-004
```

---

# 6. Handoff Types

## Device Handoff

Moves a project between devices.

## Human Handoff

Transfers responsibility between people.

## Agent Handoff

Transfers work between Agents.

## Project Manager Handoff

Transfers project coordination authority.

## Repository Handoff

Transfers source ownership or control.

## Provider Handoff

Moves database, deployment, domain, storage, email, or other provider ownership.

## Operational Handoff

Transfers day-to-day operation.

## Maintenance Handoff

Moves a project from active development into support.

## Incident Handoff

Transfers responsibility during or after an incident.

## Session Handoff

Preserves enough context for a later session to continue correctly.

## Closure Handoff

Transfers final records, assets, and obligations during project closure.

---

# 7. Handoff Statuses

Use one current status.

## Planned

The handoff is approved but preparation has not begun.

## Preparing

Files, access, context, and records are being collected.

## Verification Pending

The package is assembled but not yet verified.

## Ready for Transfer

The sender believes the package is complete.

## Transferring

Access, files, or responsibility are being moved.

## Receiver Validation

The receiver is testing access and understanding.

## Changes Required

Gaps were found and must be corrected.

## Accepted with Conditions

The receiver accepts responsibility with documented noncritical gaps.

## Accepted

The receiver can independently continue.

## Failed

The transfer did not achieve a usable handoff.

## Suspended

The handoff is temporarily paused.

## Cancelled

The transfer will not continue.

## Superseded

A newer handoff replaces this one.

## Closed

Transfer, acceptance, and required follow-up are complete.

---

# 8. Handoff Criticality

## Tier 0 — Organizational Survival

Includes:

- critical repositories;
- production databases;
- financial systems;
- Owner accounts;
- credentials and recovery;
- domains;
- Amo OS foundation.

## Tier 1 — Project Critical

Loss or failed transfer would materially delay a project.

## Tier 2 — Operationally Important

Important, but recoverable through moderate rework.

## Tier 3 — Low Risk

Contained or replaceable material.

Tier 0 and Tier 1 handoffs require strong verification.

---

# 9. Handoff Summary

Use a concise summary:

```text id="handoff-summary"
This handoff transfers [project or responsibility] from [sender] to [receiver].

The reason is [reason].

The project is currently [status].

The most important completed outcome is [outcome].

The most important unfinished item is [item].

The receiver’s first task is [task].

The handoff is accepted only when [acceptance condition].
```

---

# 10. Reason for Handoff

Possible reasons:

- new device;
- Owner-control requirement;
- collaborator change;
- Agent replacement;
- provider migration;
- project pause;
- maintenance transition;
- incident recovery;
- workload redistribution;
- security correction;
- project sale or partnership;
- end of contract.

The reason should be recorded honestly because it affects risk and review.

---

# 11. Scope of Handoff

Define exactly what is being transferred.

```text id="handoff-scope"
INCLUDED:

1. ...
2. ...
3. ...

NOT INCLUDED:

1. ...
2. ...
3. ...
```

Possible included items:

- repository;
- database;
- storage assets;
- designs;
- documents;
- provider accounts;
- domain;
- deployment;
- current tasks;
- business rules;
- Agent or Skill ownership;
- support responsibility.

---

# 12. Responsibility Transfer

State which responsibilities move.

Recommended table:

| Responsibility | Current Owner | New Owner | Effective Date | Approval |
|---|---|---|---|---|

Examples:

- repository maintenance;
- deployment;
- financial reporting;
- user support;
- backup verification;
- project management;
- incident escalation;
- provider billing;
- design approval.

A file transfer does not automatically transfer authority.

---

# 13. Authority After Handoff

Define what the receiver may:

- view;
- edit;
- approve;
- deploy;
- send;
- delete;
- purchase;
- access;
- delegate.

Also define what remains with Amo or another authority.

Recommended table:

| Action | Receiver Authority | Additional Approval | Notes |
|---|---|---|---|

---

# 14. Project Identity

```text id="project-identity"
PROJECT NAME:
PROJECT ID:
PROJECT VERSION:
OWNER:
PROJECT MANAGER:
STATUS:
PRIORITY:
CRITICALITY:
PRIMARY USER:
PRIMARY PURPOSE:
CURRENT MILESTONE:
PRIMARY TASK:
```

---

# 15. Executive Project Summary

Explain in simple language:

- what the project does;
- who uses it;
- why it matters;
- what exists today;
- what the next stage is.

The receiver should understand the project without reading old conversations first.

---

# 16. Current State

Separate facts by confidence.

```text id="handoff-current-state"
CONFIRMED:
- ...

PARTIALLY VERIFIED:
- ...

BELIEVED BUT UNVERIFIED:
- ...

UNKNOWN:
- ...
```

Include:

- current features;
- current users;
- current deployment;
- repository state;
- database state;
- test state;
- financial state;
- known failures;
- project status.

---

# 17. Completed Work

List completed outcomes, not only activity.

Recommended table:

| Completed Item | Evidence | Date | Reviewer | Notes |
|---|---|---|---|---|

Examples:

- authentication implemented;
- repository transferred;
- database backup verified;
- mobile workflow tested;
- financial report reconciled;
- design system created.

---

# 18. Incomplete Work

List every meaningful unfinished item.

| Item | Current State | Remaining Work | Owner | Priority |
|---|---|---|---|---|

Do not hide partially completed features.

---

# 19. Current Primary Task

```text id="handoff-primary-task"
TASK ID:
TASK:
WHY IT MATTERS:
CURRENT STATUS:
CURRENT OWNER:
BLOCKER:
NEXT ACTION:
DONE WHEN:
```

The receiver should know what to do first.

---

# 20. Current Milestone

```text id="handoff-current-milestone"
MILESTONE:
PURPOSE:
ENTRY CONDITION:
COMPLETION CONDITION:
STATUS:
REQUIRED TASKS:
MAIN RISK:
```

---

# 21. Repository Inventory

Recommended table:

| Repository | Owner | URL or Path | Branch | Status | Backup |
|---|---|---|---|---|---|

For each repository, record:

- repository name;
- local path;
- remote;
- Owner;
- visibility;
- default branch;
- active branch;
- uncommitted changes;
- tags;
- submodules;
- Git LFS;
- archive;
- last verified commit.

---

# 22. Git State Record

```text id="handoff-git-state"
REPOSITORY:
CURRENT BRANCH:
LAST COMMIT:
UNCOMMITTED CHANGES:
UNTRACKED FILES:
REMOTE:
REMOTE OWNER:
BRANCHES:
TAGS:
SUBMODULES:
GIT LFS:
KNOWN CONFLICTS:
```

The sender should not clean or reset the repository merely to make the handoff appear tidy.

---

# 23. Local-Only Work

Record any work that does not exist remotely.

| Item | Location | Type | Importance | Preservation Method |
|---|---|---|---|---|

Examples:

- uncommitted code;
- local database;
- design source;
- images;
- `.env`;
- generated reports;
- notes;
- test data;
- deployment configuration.

Local-only work is a major handoff risk.

---

# 24. Repository Transfer Verification

Verify:

- receiver can access repository;
- clone succeeds;
- expected branches exist;
- expected tags exist;
- commit history exists;
- submodules work;
- large files exist;
- uncommitted work was preserved;
- no secrets were exposed;
- repository ownership is correct.

---

# 25. Application Stack

```text id="application-stack"
FRONTEND:
BACKEND:
LANGUAGES:
FRAMEWORKS:
PACKAGE MANAGER:
DATABASE:
AUTHENTICATION:
FILE STORAGE:
DEPLOYMENT:
DOMAIN:
EMAIL:
PAYMENTS:
ANALYTICS:
MONITORING:
AI SERVICES:
OTHER SERVICES:
```

Use `Pending Verification` when uncertain.

---

# 26. Local Development Environment

Record:

```text id="local-environment"
SUPPORTED OPERATING SYSTEM:
RUNTIME VERSIONS:
PACKAGE MANAGER VERSION:
DATABASE REQUIREMENTS:
REQUIRED SERVICES:
INSTALL COMMAND:
DEVELOPMENT COMMAND:
BUILD COMMAND:
TEST COMMAND:
LINT COMMAND:
TYPE-CHECK COMMAND:
```

The receiver should be able to reproduce the environment.

---

# 27. Environment Variables

List variable names without secret values.

| Variable | Purpose | Required | Environment | Secret Location |
|---|---|---:|---|---|

Do not place actual secret values inside the handoff document.

---

# 28. Dependency State

Record:

- dependency lockfile;
- runtime versions;
- unsupported packages;
- security concerns;
- local installations;
- external binaries;
- setup problems;
- upgrade restrictions.

The receiver should not upgrade everything during handoff unless separately approved.

---

# 29. Database Inventory

```text id="database-inventory"
PROVIDER:
PROJECT:
OWNER:
ENVIRONMENT:
DATABASE NAME:
REGION:
SCHEMA VERSION:
MIGRATION SYSTEM:
LAST BACKUP:
BACKUP ID:
RESTORE STATUS:
KNOWN ISSUES:
```

---

# 30. Database Contents

Summarize:

- important tables;
- relationships;
- sensitive data;
- record counts;
- historical data;
- file-storage links;
- financial tables;
- known orphaned or duplicate records.

Do not include unnecessary private records in the handoff summary.

---

# 31. Database Transfer Verification

Verify where applicable:

- receiver account access;
- database connection;
- schema visibility;
- migrations available;
- sample queries work;
- permissions work;
- backups exist;
- restore method is known;
- record counts are reasonable;
- application connects successfully.

---

# 32. File Storage Inventory

Recommended table:

| Storage or Bucket | Purpose | Owner | Data Type | Access | Backup |
|---|---|---|---|---|---|

Include:

- customer uploads;
- media;
- tattoo images;
- reports;
- receipts;
- design assets;
- exports;
- documents.

---

# 33. Design Asset Inventory

Record:

- Figma files;
- editable sources;
- exported images;
- video project files;
- fonts references;
- brand assets;
- motion files;
- licenses;
- current approved design.

Recommended table:

| Asset | Source | Owner | Editable | Current | Backup |
|---|---|---|---:|---:|---|

Final exported files should not replace editable sources.

---

# 34. Documentation Inventory

List:

- README;
- Project Definition;
- Current State;
- setup guide;
- Beginner Guide;
- API guide;
- data model;
- deployment guide;
- recovery guide;
- financial rules;
- support guide;
- Agent instructions;
- decision records.

Recommended table:

| Document | Location | Version | Status | Maintainer |
|---|---|---|---|---|

---

# 35. Business Rules

Summarize the most important project rules.

| Rule ID | Rule | Source | Status |
|---|---|---|---|

Examples:

- permissions;
- financial formulas;
- commissions;
- account use;
- booking deposits;
- customer visibility;
- cancellation;
- image privacy;
- rollover;
- profit share.

The receiver should not be forced to infer business rules from code.

---

# 36. Roles and Permissions

Recommended table:

| Role | Purpose | Access | Restrictions | Approval Limits |
|---|---|---|---|---|

Include both application users and project operators.

---

# 37. Main Workflows

For each workflow, record:

```text id="handoff-workflow"
WORKFLOW:
PRIMARY USER:
TRIGGER:
STEPS:
DATA AFFECTED:
PERMISSIONS:
SUCCESS RESULT:
COMMON FAILURE:
RECOVERY:
```

The handoff should cover the core workflow, not every minor feature.

---

# 38. Current Deployment

```text id="current-deployment"
PROVIDER:
PROJECT:
OWNER:
ENVIRONMENT:
URL:
DOMAIN OWNER:
CURRENT RELEASE:
LAST DEPLOYMENT:
DEPLOYMENT METHOD:
ROLLBACK METHOD:
STATUS:
KNOWN ISSUES:
```

Do not claim a deployment is healthy without verification.

---

# 39. Deployment Access Verification

Confirm:

- receiver can view project;
- correct role exists;
- billing ownership is known;
- environment variables are available through approved storage;
- deployment logs are accessible;
- rollback is understood;
- production access matches authority.

---

# 40. Domain and DNS

Record:

```text id="domain-record"
DOMAIN:
REGISTRAR:
ACCOUNT OWNER:
RENEWAL DATE:
AUTO-RENEWAL:
DNS PROVIDER:
CURRENT RECORDS:
SSL:
RECOVERY:
```

Domain ownership is a Tier 0 concern for active projects.

---

# 41. Tool and Provider Inventory

Recommended table:

| Tool or Provider | Purpose | Account Owner | Plan | Cost | Access | Exit Method |
|---|---|---|---|---|---|---|

Include:

- GitHub;
- Supabase;
- Vercel;
- Google Drive;
- Dropbox;
- Figma;
- email;
- analytics;
- payments;
- AI providers;
- domain registrar;
- automation tools.

---

# 42. Credential Handling

The handoff should record:

- password-manager location;
- account owner;
- recovery email;
- MFA status;
- access role;
- credential rotation need;
- temporary-access expiry.

It must not record actual:

- passwords;
- API keys;
- tokens;
- recovery codes;
- private keys.

---

# 43. Account Ownership Transfer

For every critical provider:

| Provider | Previous Owner | New Owner | Transfer Status | Verification |
|---|---|---|---|---|

Possible statuses:

- Not Started;
- Invitation Sent;
- Accepted;
- Ownership Changed;
- Access Verified;
- Old Access Revoked;
- Failed.

---

# 44. Access Removal

The handoff should define which old access must be:

- retained;
- reduced;
- made temporary;
- removed;
- revoked after acceptance.

Access should not remain indefinitely merely because it once existed.

---

# 45. Backup Inventory

Recommended table:

| Backup ID | Asset | Date | Location | Status | Restore Test |
|---|---|---|---|---|---|

Include:

- repository archive;
- database export;
- storage assets;
- project documents;
- designs;
- provider configuration;
- recovery guide.

---

# 46. Known-Good State

```text id="known-good-state"
APPLICATION COMMIT:
APPLICATION RELEASE:
DATABASE BACKUP:
CONFIGURATION VERSION:
DESIGN VERSION:
LAST VERIFIED DATE:
VERIFIED BY:
```

The receiver should know which state is safe to restore.

---

# 47. Restore Procedure

Summarize:

1. source to restore;
2. required account access;
3. repository restoration;
4. dependency installation;
5. database restoration;
6. configuration;
7. storage restoration;
8. deployment;
9. validation;
10. rollback if recovery fails.

Link to the full Restore Guide where available.

---

# 48. Recovery Verification

The receiver should verify:

- repository restores;
- database restores;
- application starts;
- core workflow works;
- permissions work;
- important totals reconcile;
- files are accessible;
- documentation is understandable.

---

# 49. Current Tests

Record:

```text id="current-tests"
TYPE CHECK:
LINT:
UNIT TESTS:
INTEGRATION TESTS:
END-TO-END TESTS:
PERMISSION TESTS:
FINANCIAL TESTS:
BUILD:
LAST VERIFIED:
```

Use exact states:

- Passed;
- Failed;
- Partial;
- Not Run;
- Unknown.

---

# 50. Known Failures

Recommended table:

| Failure | Impact | Reproduction | Workaround | Owner | Priority |
|---|---|---|---|---|---|

Do not hide known failures to accelerate acceptance.

---

# 51. Technical Debt

List only debt relevant to continued operation.

Examples:

- weak test coverage;
- hardcoded business rules;
- incomplete migrations;
- duplicate components;
- old dependencies;
- weak error handling;
- missing logs;
- unclear architecture;
- manual deployment.

Separate debt from active defects.

---

# 52. Security and Privacy State

Summarize:

- authentication;
- authorization;
- secrets;
- file access;
- customer-data handling;
- logging;
- provider ownership;
- known vulnerabilities;
- recent security review;
- pending actions.

Use:

- Verified;
- Partially Verified;
- Unverified;
- Known Issue.

---

# 53. Financial State

Where relevant, record:

- current authoritative ledger;
- last reconciled period;
- current unresolved difference;
- formula version;
- protected capital rules;
- pending financial review;
- financial-report location.

Do not include stale balances as current.

---

# 54. Current Users and Operations

Record where appropriate:

- active users;
- test users;
- administrators;
- operators;
- customer support;
- usage volume;
- current operational schedule;
- current manual workarounds.

Protect personal information.

---

# 55. Current Decisions

Summarize material active decisions.

| Decision ID | Decision | Effective | Review Trigger |
|---|---|---|---|

Do not duplicate the entire Decision Log.

---

# 56. Current Assumptions

| Assumption ID | Assumption | Confidence | Risk if Wrong | Validation |
|---|---|---|---|---|

Low-confidence critical assumptions should be visible.

---

# 57. Current Risks

| Risk ID | Risk | Severity | Owner | Control | Status |
|---|---|---|---|---|---|

Include only the risks that matter to the receiving party immediately.

---

# 58. Current Incidents

| Incident ID | Incident | Severity | Status | Receiver Responsibility |
|---|---|---|---|---|

Open incidents must be transferred explicitly.

---

# 59. Current Changes

| Change ID | Change | Status | Receiver Responsibility |
|---|---|---|---|

The receiver should know which implementation work is active, pending, or rolled back.

---

# 60. Current Overrides

| Override ID | Component | Restriction | Status | Reactivation Condition |
|---|---|---|---|---|

A new operator or Agent must not accidentally reactivate a restricted system.

---

# 61. Current Blockers

Recommended table:

| Blocker | Type | Owner | Action Required | Escalation Trigger |
|---|---|---|---|---|

Every blocker should have a next action.

---

# 62. External Dependencies

Record:

- third-party provider;
- person;
- partner;
- customer;
- device;
- account;
- approval;
- legal review;
- data source.

For each dependency:

| Dependency | Owner | Status | Risk | Fallback |
|---|---|---|---|---|

---

# 63. Cost and Subscription State

Summarize:

- active subscriptions;
- monthly or annual cost;
- billing owner;
- renewal date;
- cancellation status;
- critical free-tier limits;
- usage-based risks.

Link to `07-registers/TOOL_AND_SUBSCRIPTION_REGISTER.md`.

---

# 64. Communication Obligations

Record:

- project updates;
- customer communication;
- provider tickets;
- support requests;
- partner follow-up;
- reporting deadlines;
- pending approvals.

---

# 65. Agent Involvement

Recommended table:

| Agent ID | Role | Status | Authority | Current Work | Supervisor |
|---|---|---|---|---|---|

Agents should not be marked Active without technical evidence.

---

# 66. Skill Involvement

| Skill ID | Skill | Version | Purpose | Status |
|---|---|---|---|---|

Include only Skills actually used or required next.

---

# 67. Current Codex Work

Record:

- active Codex branch;
- task;
- execution ID;
- files changed;
- uncommitted work;
- tests;
- known limitations;
- next step;
- final report location.

This is critical when moving between Codex sessions or devices.

---

# 68. Session Handoff Note

For short session continuity:

```text id="session-handoff"
SESSION DATE:
PRIMARY OBJECTIVE:
WHAT WAS COMPLETED:
CURRENT STATE:
FILES CHANGED:
TESTS:
OPEN QUESTIONS:
BLOCKER:
NEXT EXACT ACTION:
DO NOT REPEAT:
SOURCE OF TRUTH:
```

This should not replace a full project handoff.

---

# 69. Sender Responsibilities

The sender must:

- collect all required material;
- state gaps honestly;
- preserve source and evidence;
- avoid deleting old access too early;
- prepare setup and recovery instructions;
- support receiver validation;
- correct missing handoff items;
- update current-state records.

---

# 70. Receiver Responsibilities

The receiver must:

- verify access;
- inspect the package;
- reproduce setup;
- test core workflows;
- review risks and blockers;
- confirm authority;
- record missing items;
- accept or reject the handoff;
- take ownership of the next action after acceptance.

---

# 71. Handoff Coordinator

The coordinator should:

- maintain one checklist;
- prevent conflicting transfers;
- track access changes;
- ensure backups exist;
- collect acceptance evidence;
- escalate missing critical items;
- close the handoff formally.

---

# 72. Pre-Transfer Checklist

Before transfer:

- scope defined;
- receiver identified;
- responsibilities defined;
- source inventory complete;
- current Git state recorded;
- local-only work preserved;
- database backup created;
- storage assets identified;
- documents collected;
- accounts inventoried;
- permissions planned;
- current risks and blockers recorded;
- rollback available.

---

# 73. Transfer Checklist

During transfer:

- send or grant repository access;
- transfer provider access;
- transfer documents;
- transfer editable design sources;
- transfer database or access;
- transfer storage;
- transfer domain or deployment access;
- verify MFA;
- preserve temporary old access;
- record each completed transfer.

---

# 74. Receiver Validation Checklist

The receiver should confirm:

## Ownership and Access

- repository access works;
- provider accounts work;
- billing ownership is understood;
- password-manager references work;
- MFA works;
- required data are visible.

## Technical Continuity

- repository clones;
- dependencies install;
- application starts;
- tests run;
- build works or known failure is documented;
- database connects;
- main workflow works.

## Operational Understanding

- Project Definition is understandable;
- current task is clear;
- risks and blockers are clear;
- deployment and recovery are understood;
- support and communication obligations are known.

---

# 75. Acceptance Conditions

A handoff may be accepted only when:

1. Required assets are accessible.
2. Repository ownership is clear.
3. Local-only work is preserved.
4. Critical data are available.
5. Important accounts are controlled.
6. Core setup can be reproduced.
7. Main workflow can be tested.
8. Known failures are visible.
9. Backups and recovery are documented.
10. Current task and milestone are clear.
11. Authority and responsibilities are accepted.
12. No critical secret or ownership gap remains hidden.

---

# 76. Accepted with Conditions

This status may be used when:

- the project is usable;
- critical ownership and recovery are secure;
- noncritical gaps remain;
- each gap has an owner and task;
- the receiver explicitly accepts the limitations.

Unacceptable conditions include:

- missing repository;
- missing production database ownership;
- no critical backup;
- unknown domain owner;
- unavailable credentials;
- unpreserved local work;
- unclear financial source of truth.

---

# 77. Handoff Rejection

The receiver should reject the handoff when:

- essential access is missing;
- project cannot be reproduced;
- repository is incomplete;
- critical data are absent;
- secrets are exposed;
- ownership remains with an unauthorized party;
- current state is materially misrepresented;
- recovery is impossible;
- critical known incidents are hidden.

Rejection should list exact corrections required.

---

# 78. Changes Required Record

```text id="handoff-changes-required"
GAP:
IMPACT:
REQUIRED CORRECTION:
OWNER:
PRIORITY:
EVIDENCE REQUIRED:
REVIEW DATE:
```

---

# 79. Old Access Revocation

Old access should be removed only after:

- receiver access is verified;
- critical data are preserved;
- recovery is tested;
- pending work is transferred;
- Owner approves where required.

Then verify:

- sessions terminated;
- API keys rotated;
- roles removed;
- shared links reviewed;
- local copies handled appropriately;
- temporary access expired.

---

# 80. Ownership Verification

For Tier 0 assets, confirm that Amo can independently:

- sign in;
- recover the account;
- manage MFA;
- change billing;
- change administrators;
- export data;
- revoke access;
- contact support.

Nominal ownership without recovery control is insufficient.

---

# 81. Rollback of Handoff

Define what happens when transfer fails.

Possible rollback:

- retain old environment temporarily;
- restore previous provider ownership;
- use verified archive;
- restore known-good database;
- return responsibility to previous operator;
- pause project;
- open incident.

The rollback should not destroy newly discovered evidence.

---

# 82. Dual-Operation Period

A temporary dual-operation period may be used when:

- provider migration is complex;
- operational risk is high;
- receiver needs supervised practice;
- customer service must continue.

Define:

- duration;
- source of truth;
- who may write;
- conflict handling;
- exit condition.

Two systems must not both become uncontrolled authorities.

---

# 83. Knowledge Transfer Session

A handoff may include a live or recorded walkthrough covering:

- project purpose;
- main workflow;
- repository;
- setup;
- database;
- deployment;
- common failures;
- recovery;
- current task;
- known risks.

Record:

- date;
- participants;
- topics;
- unanswered questions;
- recording or notes location.

---

# 84. Beginner Guide Requirement

For Amo-facing operational handoffs, include:

`START_HERE_SIMPLE_GUIDE.md`

It should explain:

- where the project is;
- how to open it;
- how to run it;
- how to use the main workflow;
- where reports are;
- how to stop unsafe behavior;
- how to restore it;
- who or what to contact;
- what not to change manually.

---

# 85. First-Day Plan

The receiver’s first day should normally include:

1. verify all access;
2. clone or open source;
3. read Project Definition and Current State;
4. run the application;
5. run tests;
6. test the primary workflow;
7. inspect current task;
8. review risks and incidents;
9. confirm backup;
10. report acceptance gaps.

---

# 86. First-Week Plan

For a major handoff:

1. complete receiver validation;
2. observe actual operation;
3. confirm provider ownership;
4. resolve critical setup issues;
5. verify reporting and data;
6. review permissions;
7. test recovery;
8. update documentation;
9. confirm project milestone;
10. close or conditionally accept handoff.

---

# 87. Handoff Evidence

Possible evidence:

- repository URL;
- clone output;
- commit;
- branch list;
- provider ownership screenshots;
- account invitations;
- database connection result;
- test output;
- deployment verification;
- backup verification;
- restore test;
- knowledge-transfer notes;
- acceptance signature.

---

# 88. Handoff Evidence Table

| Evidence | Purpose | Location | Result | Reviewer |
|---|---|---|---|---|

---

# 89. Acceptance Record

```text id="acceptance-record"
HANDOFF ID:
PROJECT:
SENDING PARTY:
RECEIVING PARTY:
DATE:

ACCESS VERIFIED:
REPOSITORY VERIFIED:
DATABASE VERIFIED:
DEPLOYMENT VERIFIED:
BACKUP VERIFIED:
CORE WORKFLOW VERIFIED:
DOCUMENTATION REVIEWED:
AUTHORITY ACCEPTED:
CURRENT TASK ACCEPTED:

KNOWN CONDITIONS:
- ...

RESULT:
- Accepted
- Accepted with Conditions
- Changes Required
- Rejected

RECEIVER:
REVIEWER:
OWNER APPROVAL:
```

---

# 90. Handoff Completion

The handoff may be marked Closed only when:

- acceptance is recorded;
- old access treatment is complete;
- responsibilities are updated;
- Task Register is updated;
- provider ownership is recorded;
- Backup Register is updated;
- current state reflects the new owner;
- remaining conditions have tasks;
- no critical transfer action remains unassigned.

---

# 91. Post-Handoff Monitoring

After a major handoff, monitor:

- access failures;
- deployment issues;
- data differences;
- missing files;
- permission conflicts;
- support gaps;
- duplicate work;
- unexpected old-account activity;
- billing;
- backup health.

Define a monitoring period appropriate to criticality.

---

# 92. Handoff Metrics

Useful metrics include:

- transfer duration;
- missing assets found;
- setup success;
- receiver acceptance time;
- access failures;
- undocumented dependencies;
- uncommitted work discovered;
- restore success;
- post-handoff incidents;
- conditions remaining;
- time to independent operation.

---

# 93. Handoff Audit Checks

The Internal Systems Auditor should verify:

- project state was represented honestly;
- source and data were preserved;
- ownership actually changed;
- old access was handled;
- critical backups exist;
- receiver can continue independently;
- business rules were transferred;
- known risks and incidents are visible;
- acceptance evidence exists;
- current records reflect the new state.

---

# 94. Full Project Handoff Template

```text id="full-handoff-template"
# [PROJECT NAME] — PROJECT HANDOFF

Version:
Handoff ID:
Project ID:
Handoff Type:
Status:
Criticality:
Owner:
Sending Party:
Receiving Party:
Coordinator:
Reviewer:
Started:
Target Acceptance:
Completed:

## Handoff Summary

## Reason

## Scope

## Responsibility Transfer

## Authority After Handoff

## Project Identity

## Executive Summary

## Current State

## Completed Work

## Incomplete Work

## Current Primary Task

## Current Milestone

## Repository Inventory

## Git State

## Local-Only Work

## Application Stack

## Local Environment

## Environment Variables

## Dependencies

## Database Inventory

## Database Contents

## File Storage

## Design Assets

## Documentation

## Business Rules

## Roles and Permissions

## Main Workflows

## Deployment

## Domain and DNS

## Tools and Providers

## Credential Handling

## Account Ownership Transfer

## Access Removal

## Backup Inventory

## Known-Good State

## Restore Procedure

## Current Tests

## Known Failures

## Technical Debt

## Security and Privacy

## Financial State

## Current Users and Operations

## Current Decisions

## Current Assumptions

## Current Risks

## Current Incidents

## Current Changes

## Current Overrides

## Current Blockers

## External Dependencies

## Cost and Subscriptions

## Communication Obligations

## Agents

## Skills

## Current Codex Work

## Sender Responsibilities

## Receiver Responsibilities

## Pre-Transfer Checklist

## Transfer Checklist

## Receiver Validation

## Acceptance Conditions

## Required Corrections

## Old Access Revocation

## Rollback

## Dual-Operation Period

## Knowledge Transfer

## Beginner Guide

## First-Day Plan

## First-Week Plan

## Evidence

## Acceptance Record

## Post-Handoff Monitoring

## Final Notes
```

---

# 95. Compact Session Handoff Template

```text id="compact-session-handoff"
PROJECT:
DATE:
CURRENT OBJECTIVE:

COMPLETED:
- ...

CURRENT STATE:
- ...

FILES CHANGED:
- ...

TESTS:
- ...

OPEN QUESTIONS:
- ...

BLOCKER:
- ...

NEXT EXACT ACTION:
- ...

DO NOT REPEAT:
- ...

AUTHORITATIVE SOURCES:
- ...
```

---

# 96. Compact Human-to-Human Handoff

```text id="compact-human-handoff"
PROJECT:
FROM:
TO:
DATE:

WHAT THE PROJECT DOES:
CURRENT STATUS:
CURRENT TASK:
MAIN BLOCKER:
FILES AND SYSTEMS:
ACCOUNTS REQUIRED:
KNOWN FAILURE:
BACKUP:
NEXT ACTION:
ACCEPTANCE:
```

---

# 97. Agent-to-Agent Handoff Template

```text id="agent-handoff"
PROJECT:
SENDING AGENT:
RECEIVING AGENT:
SUPERVISOR:
DATE:

MISSION TRANSFERRED:
CURRENT TASKS:
CURRENT AUTHORITY:
INPUT SOURCES:
TOOLS:
MEMORY TRANSFER:
OPEN RISKS:
ACTIVE OVERRIDES:
PENDING APPROVALS:
OUTPUTS PRODUCED:
NEXT ACTION:
REVIEW DATE:
```

An Agent handoff must not transfer authority beyond the receiving Agent’s approved specification.

---

# 98. Windows-to-Mac Handoff Template

```text id="windows-mac-handoff"
SOURCE DEVICE:
DESTINATION DEVICE:
OWNER:
DATE:

PROJECT FOLDERS:
REPOSITORIES:
UNCOMMITTED WORK:
LOCAL DATABASES:
MEDIA:
DESIGN FILES:
DOCUMENTS:
ENVIRONMENT FILE REFERENCES:
DEPENDENCIES:
LOCAL TOOLS:
PROVIDER ACCOUNTS:

PRESERVATION ARCHIVE:
ARCHIVE CHECKSUM:
GITHUB TRANSFER:
INDEPENDENT BACKUP:
MAC CLONE:
BUILD RESULT:
TEST RESULT:
KNOWN GAPS:
OLD DEVICE RETENTION:
OLD DEVICE DELETION APPROVAL:
```

The old device should not be cleaned until the destination and backups are verified.

---

# 99. Handoff Quality Test

A strong handoff allows the receiver to answer:

- what the project is;
- what currently works;
- what is unfinished;
- where every critical asset lives;
- who owns each account;
- how to run the project;
- how to test it;
- how to deploy it;
- how to recover it;
- what the next task is;
- what is prohibited;
- which risks and incidents remain.

When these answers require asking the sender to reconstruct old conversations, the handoff is incomplete.

---

# 100. Handoff Failure Conditions

This template has failed when a completed handoff:

- sends only a repository link;
- omits local-only work;
- omits database or storage;
- leaves ownership unclear;
- exposes secrets;
- lacks a current task;
- hides known failures;
- lacks backup or recovery;
- transfers files without operational knowledge;
- removes old access before receiver verification;
- allows two uncontrolled sources of truth;
- claims acceptance without receiver testing;
- leaves Amo dependent on the previous operator.

---

# 101. Final Handoff Rule

Amo OS should never lose control or momentum when responsibility changes.

The final principle is:

> Transfer the entire ability to continue—not only the files—by preserving source, data, ownership, context, authority, recovery, and one exact next action, then close the handoff only after the receiver proves independent operation.