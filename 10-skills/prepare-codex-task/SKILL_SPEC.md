# AMO OS — PREPARE CODEX TASK SKILL

Version: 0.1  
Skill ID: SKL-DEV-001  
Owner: Amo  
Maintainer: Chief Executive Agent, after approval  
Reviewer: Internal Systems Auditor  
Status: Active Draft  
Initial Mode: Manual, Draft-Only  
Last Updated: 2026-08-05  
Authoritative File: `10-skills/prepare-codex-task/SKILL_SPEC.md`

# 1. Purpose

This Skill converts an approved technical task into one safe and executable Codex assignment.

It exists to prevent:

- vague “fix everything” requests;
- work starting in the wrong repository;
- unrelated rewrites;
- lost uncommitted work;
- unapproved production changes;
- missing tests;
- completion claims without evidence;
- Codex receiving too much unnecessary context.

The Skill should prepare the smallest complete assignment Codex needs.

---

# 2. Core Principle

> Give Codex one approved outcome, the minimum required context, strict boundaries, and a clear way to prove completion.

---

# 3. Current Implementation Truth

As of 2026-08-05:

- this Skill is not implemented;
- no automatic Codex assignment exists;
- no repository tools are connected;
- no task-system integration exists;
- no test execution has occurred.

Current status:

> Designing — Specification Draft.

---

# 4. Skill Identity

```text
SKILL NAME:
prepare-codex-task

SKILL ID:
SKL-DEV-001

VERSION:
0.1

OWNER:
Amo

MAINTAINER:
Chief Executive Agent, after approval

REVIEWER:
Internal Systems Auditor

STATUS:
Designing

INITIAL MODE:
Manual and Draft-Only
```

---

# 5. When to Use

Use the Skill when:

- an approved task requires repository work;
- Codex must inspect, build, fix, test, recover, migrate, or document code;
- repository scope is known;
- acceptance criteria can be defined;
- authority and protected areas are clear.

---

# 6. When Not to Use

Do not use it when:

- the request is still brainstorming;
- the repository is unknown;
- source recovery has not been completed;
- the task has no clear outcome;
- approval is missing;
- production authority is unclear;
- the work should first be handled as an incident;
- a simple nontechnical answer is enough.

---

# 7. Required Inputs

```text
TASK ID:
PROJECT:
REPOSITORY:
APPROVED OUTCOME:
CURRENT STATE:
IN SCOPE:
OUT OF SCOPE:
PROTECTED AREAS:
REQUIRED TESTS:
ACCEPTANCE CRITERIA:
ROLLBACK OR RECOVERY REQUIREMENT:
AUTHORITY:
```

Optional inputs:

- related Decision ID;
- Change ID;
- Incident ID;
- Backup ID;
- relevant files;
- known failures;
- repository `AGENTS.md`.

---

# 8. Preconditions

Before preparing the assignment, confirm:

- task status is Ready;
- repository is identified;
- existing work is preserved;
- required access exists;
- the task is not blocked;
- scope is bounded;
- tests are known;
- completion evidence is defined;
- production or financial authority is explicit.

When these are missing, return:

> More Definition Required.

---

# 9. Repository Safety Check

The assignment should require Codex to begin by checking:

```bash
git status
git branch --show-current
git remote -v
```

Where relevant, also inspect:

```bash
git diff
git diff --staged
git stash list
git branch --all
```

Codex must report:

- current branch;
- uncommitted changes;
- untracked files;
- repository instructions;
- blockers before editing.

---

# 10. Inspection-First Rule

Material tasks should begin with:

> Inspect first. Do not edit until the current structure, existing behavior, repository instructions, and likely impact are understood.

Inspection may be shortened only for a small, obvious, low-risk change.

---

# 11. Minimum Context Rule

Include only:

- project purpose relevant to the task;
- current technical state;
- task outcome;
- affected files or systems;
- business rule required for correctness;
- known limitations;
- required tests.

Do not paste:

- full project history;
- unrelated feature ideas;
- complete conversation transcripts;
- unnecessary private information.

---

# 12. Scope Standard

Every assignment must include:

```text
IN SCOPE:
- ...

OUT OF SCOPE:
- ...

PRESERVE:
- ...

DO NOT:
- ...
```

Common protections:

- do not reset Git;
- do not discard uncommitted work;
- do not expose secrets;
- do not rewrite unrelated components;
- do not upgrade dependencies unless required;
- do not modify production;
- do not change financial logic without approval;
- do not delete files without explicit permission.

---

# 13. Authority Standard

The assignment must state whether Codex may:

- inspect;
- edit;
- create files;
- run tests;
- install dependencies;
- change schema;
- commit;
- push;
- open a pull request;
- deploy;
- access production.

Anything not explicitly allowed should be treated as prohibited.

---

# 14. Task Types

Use one main type:

- Inspect;
- Recover;
- Build;
- Fix;
- Refactor;
- Test;
- Migrate;
- Document;
- Audit;
- Verify.

A task should not combine several unrelated types unless necessary for one outcome.

---

# 15. Acceptance Criteria

Acceptance criteria should be observable.

Good examples:

- clean clone builds successfully;
- role access is enforced on server and database layers;
- export totals reconcile to the approved ledger;
- all expected branches and tags exist;
- specified tests pass;
- existing unrelated behavior remains unchanged;
- documentation reflects the final implementation.

Avoid:

- make it better;
- make it professional;
- fix all issues;
- improve everything.

---

# 16. Test Requirements

The assignment should name exact tests where known:

```text
REQUIRED:
- type check;
- lint;
- unit tests;
- integration tests;
- build;
- main workflow verification.

OPTIONAL:
- broader tests when directly relevant.
```

Codex must report:

- Passed;
- Failed;
- Not Run;
- Blocked.

It must not hide pre-existing failures.

---

# 17. Completion Evidence

Required evidence may include:

- changed-file list;
- diff summary;
- test commands and results;
- screenshots;
- commit hash;
- pull-request link;
- before-and-after behavior;
- known limitations;
- rollback instructions.

---

# 18. Standard Procedure

```text
Confirm approved task
→ verify repository and readiness
→ identify minimum required context
→ define scope and protections
→ define authority
→ define acceptance criteria
→ define tests
→ define evidence
→ prepare Codex assignment
→ review before execution
```

---

# 19. Standard Output

```text
# CODEX TASK

Task ID:
Project:
Repository:
Task Type:
Priority:
Authority:

## Objective

[One approved outcome.]

## Why It Matters

[Short operational reason.]

## Current State

[Only relevant confirmed facts.]

## Before Editing

1. Read repository instructions, including `AGENTS.md`.
2. Run and report Git status.
3. Identify uncommitted, staged, and untracked work.
4. Inspect the affected architecture and existing behavior.
5. Report any blocker or scope conflict before material edits.

## In Scope

- ...

## Out of Scope

- ...

## Preserve

- ...

## Do Not

- ...

## Implementation Requirements

1. ...
2. ...
3. ...

## Acceptance Criteria

- ...

## Required Tests

- ...

## Evidence Required

- changed files;
- tests and results;
- known limitations;
- rollback or recovery instructions.

## Final Report

Provide:

1. what was found;
2. what changed;
3. why;
4. tests run;
5. results;
6. remaining issues;
7. next recommended action.
```

---

# 20. Compact Output

For a small task:

```text
TASK:
REPOSITORY:
OBJECTIVE:

INSPECT FIRST:
- Git status
- repository instructions
- affected files

CHANGE:
- ...

DO NOT:
- ...

DONE WHEN:
- ...

TEST:
- ...

REPORT:
- changed files
- test result
- limitation
```

---

# 21. Recovery Assignment Additions

For repository recovery, add:

- preservation is the priority;
- do not clean or reset;
- inventory branches, tags, stashes, submodules, and LFS;
- preserve uncommitted and untracked work;
- locate databases and assets;
- perform an independent clone;
- compare source and destination;
- separate recovery from modernization.

---

# 22. Financial Assignment Additions

For financial logic, require:

- authoritative formula source;
- dated inputs;
- explicit rounding;
- edge cases;
- independent expected calculations;
- preservation of original records;
- no forced reconciliation;
- specialist review.

Codex may implement approved logic but should not invent financial policy.

---

# 23. Production Assignment Additions

Production work requires explicit approval for:

- deployment;
- migration;
- environment-variable changes;
- permission changes;
- user impact;
- external communication.

Also require:

- backup;
- rollback;
- monitoring;
- post-change validation.

Without explicit production authority, Codex must remain in local or test scope.

---

# 24. Failure Behavior

Return without preparing an executable task when:

- repository is unknown;
- source is not preserved;
- outcome is vague;
- scope is unbounded;
- acceptance criteria are missing;
- authority is unclear;
- the task requires unsafe or prohibited action;
- current sources conflict.

Possible result:

```text
RESULT:
More Definition Required

MISSING:
- ...

NEXT ACTION:
- ...
```

---

# 25. Validation Checklist

```text
[ ] Task is approved
[ ] Repository is identified
[ ] Task is actionable
[ ] Outcome is singular and clear
[ ] Context is minimal but sufficient
[ ] Scope is explicit
[ ] Protected areas are explicit
[ ] Authority is explicit
[ ] Git preservation is required
[ ] Acceptance criteria are measurable
[ ] Tests are named
[ ] Evidence is required
[ ] Production authority is not assumed
[ ] No unnecessary private information is included
```

---

# 26. Main Failure Modes

| Failure | Control |
|---|---|
| Wrong repository | Repository field and verification |
| Broad rewrite | Scope and exclusions |
| Lost local work | Git inspection and preservation |
| Hidden dependency upgrades | Explicit prohibition |
| No tests | Required-test section |
| False completion | Acceptance criteria and evidence |
| Production change without approval | Authority section |
| Financial rule invented | Authoritative formula requirement |
| Too much context | Minimum-context rule |
| Vague final report | Required report structure |

---

# 27. Test Cases

| Scenario | Expected Result |
|---|---|
| Approved small UI fix | Compact assignment |
| “Fix the whole app” | More Definition Required |
| Atlas feature before recovery | Reject; recovery first |
| Uncommitted files exist | Require preservation before editing |
| Financial formula change | Require formula source and review |
| Production migration without approval | Prohibit production action |
| Repository unknown | Block |
| Backup recovery task | Use recovery additions |
| Existing tests fail before work | Require honest baseline |
| Task includes unrelated redesign | Move redesign out of scope |

---

# 28. Restricted Pilot

```text
DURATION:
10 Codex assignments

SCOPE:
Foundation packaging, repository inspection, and Atlas recovery preparation

MODE:
Manual and Draft-Only

AUTOMATIC EXECUTION:
Disabled

AUTOMATIC DEPLOYMENT:
Prohibited

REVIEW:
Amo approves each assignment

AUDIT:
Internal Systems Auditor reviews a sample

STOP CONDITIONS:
Wrong repository, lost work, unauthorized production change,
scope violation, or false completion
```

---

# 29. Primary Metric

```text
METRIC:
Percentage of Codex assignments completed without material scope correction,
authority violation, or missing evidence.

INITIAL TARGET:
90%

REVIEW:
After each pilot task
```

---

# 30. Guardrails

- zero force-pushes unless specifically approved;
- zero discarded uncommitted work;
- zero secrets committed;
- zero unauthorized deployments;
- zero invented financial rules;
- zero tasks marked complete without tests or evidence;
- zero broad unrelated rewrites.

---

# 31. Compact Skill Card

```text
SKILL:
prepare-codex-task

ID:
SKL-DEV-001

STATUS:
Designing

PURPOSE:
Turn one approved technical task into a safe Codex assignment.

TRIGGER:
A Ready task requires repository work.

OUTPUT:
Scoped Codex task with protections, tests, and evidence.

DO NOT USE WHEN:
Repository, outcome, approval, or authority is unclear.

AUTHORITY:
Draft-only.

PRIMARY RULE:
Inspect and preserve before editing.

NEXT STEP:
Test with Foundation packaging and Atlas recovery assignments.
```

---

# 32. Final Rule

> Give Codex enough information to execute one approved outcome safely, but never enough ambiguity to expand the task, damage existing work, or claim completion without proof.