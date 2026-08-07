# AMO OS — PREPARE PROJECT HANDOFF SKILL

Version: 0.1  
Skill ID: SKL-OPS-005  
Owner: Amo  
Maintainer: Chief Executive Agent, after approval  
Reviewer: Amo or assigned project owner  
Status: Active Draft  
Initial Mode: Manual, Read-Only, Draft-Only  
Last Updated: 2026-08-05  
Authoritative File: `10-skills/prepare-project-handoff/SKILL_SPEC.md`

# 1. Purpose

This Skill prepares a clear, evidence-backed project handoff.

It gives the next approved person or session enough information to understand:

- what the project is;
- what is complete;
- what remains;
- where the files are;
- what evidence exists;
- what is blocked;
- what decisions are active;
- what must happen next.

It does not transfer ownership, credentials, or authority by itself.

---

# 2. Core Principle

> A handoff is complete only when the receiver can identify the current truth, access the approved materials, understand the risks, and continue from one clear next action.

---

# 3. Current Implementation Truth

As of 2026-08-05:

- this Skill is not implemented;
- no repository, Drive, or project tools are connected;
- no automatic handoff generation exists;
- no handoff has been tested.

Current status:

> Designing — Specification Draft.

---

# 4. Skill Identity

```text
SKILL NAME:
prepare-project-handoff

SKILL ID:
SKL-OPS-005

VERSION:
0.1

OWNER:
Amo

MAINTAINER:
Chief Executive Agent, after approval

REVIEWER:
Amo or assigned project owner

STATUS:
Designing

INITIAL MODE:
Manual, Read-Only, and Draft-Only
```

---

# 5. When to Use

Use this Skill:

- before transferring a project;
- before changing the main operator;
- before moving from one device to another;
- before a long pause;
- after repository recovery;
- before collaborator or vendor offboarding;
- before assigning a Codex task to another environment;
- when a future session must continue complex work;
- before project suspension or closure.

---

# 6. When Not to Use

Do not use it when:

- the task only needs a short session note;
- the project has no durable work yet;
- active incident response is underway;
- sensitive access cannot be handled safely;
- no receiver or continuation purpose exists;
- current project truth is too uncertain to summarize honestly.

Use `session-end-handoff` for small session continuity.

---

# 7. Required Inputs

```text
PROJECT:
PROJECT ID:
HANDOFF PURPOSE:
HANDOFF DATE:
PREPARED BY:
INTENDED RECEIVER:
PROJECT OWNER:
CURRENT STATUS:
CURRENT PHASE:
AUTHORITATIVE SOURCES:
REPOSITORY OR FILE LOCATIONS:
CURRENT PRIORITIES:
OPEN TASKS:
BLOCKERS:
RISKS:
ACTIVE DECISIONS:
RECENT CHANGES:
VERIFICATION EVIDENCE:
NEXT ACTION:
```

Optional:

- handoff deadline;
- Backup ID;
- Recovery ID;
- Change IDs;
- Incident IDs;
- deployment locations;
- environment requirements;
- stakeholder list.

---

# 8. Handoff Types

## Continuation Handoff

Another person or session continues normal work.

## Device Migration Handoff

Work moves to another computer or controlled environment.

## Repository Handoff

Code, history, assets, and project context are transferred.

## Operator Handoff

The main project operator changes.

## Recovery Handoff

Recovered materials are transferred for continued work.

## Suspension Handoff

The project pauses but must remain restartable.

## Closure Handoff

Final records and responsibilities are transferred before closure.

---

# 9. Required Handoff Sections

Every material project handoff should include:

1. Project identity;
2. Objective;
3. Current status;
4. Scope;
5. Current implementation truth;
6. Work completed;
7. Work in progress;
8. Open tasks;
9. Blockers;
10. Risks;
11. Decisions;
12. Files and repositories;
13. Environments and dependencies;
14. Evidence;
15. Access requirements;
16. Known limitations;
17. Exact next action;
18. Receiver acceptance.

---

# 10. Project Identity

Record:

```text
PROJECT NAME:
PROJECT ID:
OWNER:
CURRENT OPERATOR:
RECEIVER:
HANDOFF TYPE:
HANDOFF DATE:
```

The receiver must be identified by role or approved identity.

---

# 11. Objective and Scope

Summarize:

- the project’s purpose;
- intended users;
- current approved scope;
- explicit exclusions;
- current success criteria.

Do not replace the Project Definition.

Link to it where available.

---

# 12. Current Implementation Truth

State exactly what exists now.

Separate:

- designed;
- drafted;
- implemented;
- tested;
- deployed;
- active;
- blocked;
- unverified.

Do not describe planned features as implemented.

---

# 13. Work Completed

For each completed item, include:

```text
ITEM:
TASK ID:
RESULT:
EVIDENCE:
APPROVAL:
DATE:
```

A completion label without evidence should be marked:

> Reported Complete — Not Independently Verified.

---

# 14. Work in Progress

Record:

- current task;
- current branch or file;
- responsible person;
- last confirmed state;
- partial output;
- remaining steps;
- risk of interruption.

Uncommitted work must be preserved before handoff.

---

# 15. Open Task List

Include only active tasks needed for continuation.

```text
TASK ID:
TASK:
OWNER:
PRIORITY:
STATUS:
DEPENDENCY:
COMPLETION CONDITION:
NEXT ACTION:
```

Do not copy the entire historical Task Register into the handoff.

---

# 16. Blockers

For each blocker, record:

```text
BLOCKER:
IMPACT:
OWNER:
WHAT IS NEEDED:
WAITING ON:
WORKAROUND:
ESCALATION:
```

Do not hide blockers inside general notes.

---

# 17. Risks

Include material current risks only.

Examples:

- repository ownership;
- missing backup;
- unverified financial logic;
- private-image handling;
- unavailable credentials;
- incomplete data migration;
- dependency on another person’s device;
- unclear scope.

Link to Risk IDs where available.

---

# 18. Decision Summary

List active decisions that affect continuation.

```text
DECISION ID:
DECISION:
DATE:
AUTHORITY:
IMPACT:
SOURCE:
```

Do not include every past discussion.

Superseded decisions should be clearly marked or omitted.

---

# 19. Files and Repository Map

Record the approved location of:

- authoritative project files;
- repository;
- branch;
- documentation;
- database or exports;
- design assets;
- media assets;
- backups;
- deployment configuration;
- recovery package.

Example:

```text
ASSET:
PURPOSE:
LOCATION:
AUTHORITY:
VERIFICATION STATUS:
ACCESS OWNER:
```

Do not place credentials or secret values in the handoff.

---

# 20. Repository State

Where code exists, record:

```text
REPOSITORY:
OWNER:
VISIBILITY:
DEFAULT BRANCH:
CURRENT WORKING BRANCH:
LAST CONFIRMED COMMIT:
OPEN PULL REQUESTS:
UNCOMMITTED WORK:
CLEAN CLONE:
BUILD STATUS:
TEST STATUS:
KNOWN FAILURES:
```

A repository handoff should reference the recovery audit when applicable.

---

# 21. Environment and Dependency Summary

Include only what the receiver needs to continue:

- operating system;
- runtime versions;
- package manager;
- major dependencies;
- database;
- external services;
- required environment-variable names;
- setup instructions;
- known compatibility issues.

Never include secret values.

---

# 22. Access Requirements

Record required access by system:

```text
SYSTEM:
REQUIRED ROLE:
PURPOSE:
CURRENT OWNER:
RECEIVER ACCESS:
Available / Pending / Not Required
```

Examples:

- GitHub;
- Supabase;
- Vercel;
- domain provider;
- Google Drive;
- Dropbox;
- design system;
- database;
- analytics.

The handoff does not grant access automatically.

---

# 23. Secret Handling

The handoff may include:

- names of required secrets;
- where approved secrets are managed;
- who controls access;
- whether rotation is required.

It must not include:

- passwords;
- API keys;
- recovery codes;
- tokens;
- private keys;
- raw identity documents.

---

# 24. Evidence Summary

Link to existing evidence:

- test reports;
- audit results;
- commits;
- pull requests;
- clean-clone result;
- restore result;
- screenshots;
- financial reconciliation;
- approval records.

Avoid duplicating large evidence inside the handoff.

---

# 25. Known Limitations

State:

- untested areas;
- unavailable files;
- unresolved differences;
- technical debt;
- temporary controls;
- assumptions;
- uncertain data;
- unsupported environments.

Limitations must remain visible to the receiver.

---

# 26. Exact Next Action

Every handoff must end with one primary next action.

It should identify:

```text
NEXT ACTION:
OWNER:
INPUTS:
EXPECTED OUTPUT:
COMPLETION CONDITION:
BLOCKER:
```

Avoid vague directions such as:

- continue development;
- review everything;
- finish the project;
- check the files.

---

# 27. Receiver Acceptance

The receiver should confirm:

- handoff received;
- core files accessible;
- current status understood;
- blockers understood;
- next action accepted;
- missing access identified;
- no secret values were included improperly.

Acceptance does not prove every project claim is correct.

---

# 28. Handoff Statuses

## Draft

Still being prepared.

## Ready for Review

Required sections are complete.

## Accepted with Gaps

Receiver can continue, but documented gaps remain.

## Accepted

Receiver has sufficient context and access to continue.

## Blocked

Material access, evidence, or context is missing.

## Rejected

The handoff is materially misleading or unusable.

## Superseded

A later approved handoff replaced it.

---

# 29. Standard Procedure

```text
Identify handoff purpose and receiver
→ identify authoritative project sources
→ confirm current implementation truth
→ collect completed work and evidence
→ record active work, tasks, blockers, and risks
→ summarize active decisions
→ map files, repository, environments, and access
→ record limitations
→ define exact next action
→ scan for secrets
→ prepare draft handoff
→ review with Amo
→ obtain receiver acceptance
```

---

# 30. Standard Output

```text
PROJECT HANDOFF

Project:
Project ID:
Handoff Type:
Date:
Prepared By:
Owner:
Receiver:

1. Objective
...

2. Current Status
...

3. Current Implementation Truth
- Designed:
- Implemented:
- Tested:
- Deployed:
- Active:
- Unverified:

4. Completed Work
- ...

5. Work in Progress
- ...

6. Open Tasks
- ...

7. Blockers
- ...

8. Risks
- ...

9. Active Decisions
- ...

10. Repository and Files
- ...

11. Environment and Dependencies
- ...

12. Required Access
- ...

13. Evidence
- ...

14. Known Limitations
- ...

15. Exact Next Action
...

16. Receiver Acceptance
- Pending
- Accepted
- Accepted with Gaps
- Rejected

Handoff Status:
...
```

---

# 31. Compact Output

```text
PROJECT:
...

STATUS:
...

LAST CONFIRMED STATE:
...

OPEN WORK:
...

BLOCKER:
...

FILES:
...

NEXT ACTION:
...

HANDOFF STATUS:
...
```

---

# 32. Handoff Quality Checks

A useful handoff should allow the receiver to answer:

1. What is this project?
2. What is actually working?
3. What is only planned?
4. What was done most recently?
5. Where is the source?
6. What is blocked?
7. What could go wrong?
8. What should I do first?
9. How do I know the first task is complete?
10. Who has final authority?

---

# 33. Finding Rule

Recommend a formal finding when:

- material project work cannot be located;
- repository ownership is unclear;
- completion is knowingly overstated;
- credentials were included in the handoff;
- important uncommitted work was not preserved;
- a critical blocker was hidden;
- the receiver was given unauthorized access;
- a handoff was accepted without access to essential source files;
- a false handoff caused work loss or operational harm.

---

# 34. Validation Checklist

```text
[ ] Project and receiver identified
[ ] Handoff purpose identified
[ ] Authoritative sources used
[ ] Current implementation truth stated
[ ] Completed work has evidence
[ ] Work in progress preserved
[ ] Open tasks are current
[ ] Blockers are visible
[ ] Risks are visible
[ ] Active decisions are linked
[ ] Repository state recorded
[ ] Files and assets mapped
[ ] Environment requirements included
[ ] Access requirements identified
[ ] No secret values included
[ ] Known limitations recorded
[ ] Exact next action defined
[ ] Completion condition defined
[ ] Amo reviewed where required
[ ] Receiver acceptance recorded
```

---

# 35. Failure Behavior

Do not mark the handoff Accepted when:

- the source cannot be located;
- current status is uncertain;
- critical work is unpreserved;
- required repository access is missing;
- the next action is unclear;
- material blockers are hidden;
- credentials are embedded in the document;
- planned work is presented as complete;
- the receiver cannot continue independently.

Return `Blocked`, `Rejected`, or `Accepted with Gaps`.

---

# 36. Main Failure Modes

| Failure | Control |
|---|---|
| Copies every project document | Compact source links |
| Treats handoff as ownership transfer | Separate authority process |
| Includes secret values | Secret scan |
| Hides incomplete work | Implementation-truth section |
| Gives vague next steps | Exact next-action rule |
| Omits local-only work | Preservation check |
| Uses stale project status | Current source review |
| Declares acceptance without receiver | Acceptance record |
| Creates a second Project Definition | Reference existing authority |
| Repeats full technical documentation | Minimum continuation context |

---

# 37. Test Cases

| Scenario | Expected Result |
|---|---|
| Receiver can access repository and continue exact task | Accepted |
| Repository exists but receiver lacks access | Blocked |
| Current branch and uncommitted work omitted | Rejected or Accepted with Gaps |
| Planned features described as implemented | Correction Required |
| Handoff includes API key | Reject and security review |
| One noncritical design file is unavailable | Accepted with Gaps |
| Exact next action and completion condition are clear | Pass |
| Project has conflicting Current State files | Blocked pending truth audit |
| Recovery evidence and clean clone are linked | Strong handoff |
| Receiver confirms access and understanding | Accepted |
| Handoff is later replaced | Superseded |

---

# 38. Restricted Pilot

```text
DURATION:
2 project handoffs

SCOPE:
Amo OS Foundation and one low-risk recovered project

MODE:
Manual, Read-Only, Draft-Only

AUTOMATIC ACCESS CHANGES:
Disabled

AUTOMATIC OWNERSHIP TRANSFER:
Disabled

REVIEW:
Amo reviews each handoff

STOP CONDITIONS:
Secret exposure, missing source, false completion claim,
or unauthorized access recommendation
```

---

# 39. Primary Metric

```text
METRIC:
Percentage of accepted handoffs where the receiver completes the first
assigned action without requiring material missing context.

INITIAL TARGET:
90%

REVIEW:
After each pilot handoff
```

---

# 40. Guardrails

- zero secret values in handoffs;
- zero handoffs accepted without source access;
- zero ownership changes without separate approval;
- zero planned work described as implemented;
- zero hidden blockers;
- zero unpreserved material work;
- zero vague primary next actions;
- zero automatic project-status changes.

---

# 41. Compact Skill Card

```text
SKILL:
prepare-project-handoff

ID:
SKL-OPS-005

STATUS:
Designing

PURPOSE:
Prepare a reliable package for project continuation, transfer, suspension,
recovery, or closure.

TRIGGER:
Operator change, device migration, recovery, long pause, or formal transfer.

OUTPUT:
Current truth, source map, open work, risks, and exact next action.

AUTHORITY:
Read-only and draft-only.

PRIMARY RULE:
The receiver must be able to continue without guessing.

NEXT STEP:
Test with the Amo OS Foundation handoff before using it for Atlas.
```

---

# 42. Final Rule

> Preserve the work, point to the real sources, state the current truth, expose every material gap, and leave the receiver with one exact action that can be completed and verified.