# AMO OS — SESSION END HANDOFF SKILL

Version: 0.2
Skill ID: SKL-OPS-006  
Owner: Amo  
Maintainer: Chief Executive Agent, after approval  
Reviewer: Amo or assigned project owner  
Status: Active Draft  
Registry Status: Implemented
Execution Mode: Local / Manual / Restricted
Initial Mode: Manual, Read-Only, Draft-Only  
Last Updated: 2026-08-07
Authoritative File: `10-skills/session-end-handoff/SKILL_SPEC.md`

# 1. Purpose

This Skill creates a compact handoff at the end of a work session.

It records:

- what was attempted;
- what changed;
- what was completed;
- what remains incomplete;
- what evidence was created;
- what decision was made;
- what is blocked;
- what should happen next.

It is designed for session continuity, not full project transfer.

---

# 2. Core Principle

> End every meaningful session with a truthful current state and one exact next action.

---

# 3. Current Implementation Truth

As of 2026-08-07:

- this Skill is implemented in the existing standard-library local runtime;
- invocation is explicit and manual through the existing Skill runner;
- a generated session ID links the start-brief run to the end-handoff run;
- explicit work context and generated evidence stay under ignored `.amo-os/`;
- canonical Foundation sources remain read-only during execution;
- deterministic lifecycle, truthfulness, authority, and safety tests pass;
- a real local start-to-end lifecycle produced a Ready handoff;
- no Agent, network, provider, database, automation, financial action, or
  persistent AI memory is connected.

Current status:

> Implemented — Local / Manual / Restricted; not Active.

---

# 4. Skill Identity

```text id="session-end-identity"
SKILL NAME:
session-end-handoff

SKILL ID:
SKL-OPS-006

VERSION:
0.1

OWNER:
Amo

MAINTAINER:
Chief Executive Agent, after approval

REVIEWER:
Amo or assigned project owner

STATUS:
Implemented

EXECUTION MODE:
Local / Manual / Restricted

AUTHORITY MODE:
Read-Only and Draft-Only
```

---

# 5. When to Use

Use this Skill:

- after a meaningful work session;
- before changing devices;
- before leaving a complex Codex task;
- before pausing work for more than one day;
- after a material decision;
- after discovering a blocker;
- after creating important evidence;
- before handing the next action to another approved operator.

---

# 6. When Not to Use

Do not use it:

- after casual conversation;
- when no project state changed;
- as a replacement for a full Project Handoff;
- during active incident containment;
- when the session included no durable work;
- when current state cannot be determined honestly.

---

# 7. Required Inputs

```text id="session-end-inputs"
PROJECT:
PROJECT ID:
SESSION DATE:
SESSION OWNER:
SESSION OBJECTIVE:
WORK ATTEMPTED:
CHANGES MADE:
EVIDENCE CREATED:
DECISIONS MADE:
OPEN WORK:
BLOCKERS:
RISKS:
FILES OR BRANCHES TO CONTINUE:
EXACT NEXT ACTION:
```

Optional:

- Task IDs;
- Change IDs;
- Decision IDs;
- Finding IDs;
- Incident IDs;
- repository commit;
- pull request;
- test output;
- updated documents.

---

# 8. Required Output Sections

A valid session handoff should contain:

1. Session identity;
2. Objective;
3. Work completed;
4. Work not completed;
5. Current state;
6. Evidence;
7. Decisions;
8. Blockers;
9. Risks;
10. Files or branches;
11. Exact next action;
12. Completion condition.

---

# 9. Session Identity

Record:

```text id="session-identity"
PROJECT:
PROJECT ID:
DATE:
SESSION OWNER:
SESSION PURPOSE:
RELATED TASK IDS:
```

---

# 10. Objective Check

State the session objective in one or two sentences.

The handoff should make clear whether the session intended to:

- design;
- implement;
- test;
- recover;
- audit;
- fix;
- document;
- decide;
- prepare a handoff.

---

# 11. Work Completed

Record only work actually completed.

For each item:

```text id="session-completed"
ITEM:
RESULT:
EVIDENCE:
STATUS:
```

Use truthful statuses such as:

- Drafted;
- Implemented;
- Tested;
- Verified;
- Blocked;
- Not Run.

Do not use `Complete` without supporting evidence.

---

# 12. Work Not Completed

Record:

- unfinished steps;
- skipped checks;
- failed tests;
- unavailable files;
- missing approvals;
- postponed decisions.

This section prevents future sessions from assuming missing work was done.

---

# 13. Current State

Describe the exact stopping point.

Examples:

- specification drafted but not saved;
- branch created and code implemented;
- tests failed at a specific step;
- repository recovered but clean clone not run;
- financial logic reviewed but reconciliation unresolved;
- handoff draft prepared but not accepted.

---

# 14. Evidence Created

List only durable evidence:

- commit;
- pull request;
- test output;
- audit report;
- screenshot;
- backup report;
- clean-clone result;
- restored file;
- updated register;
- approved decision.

Use links or IDs instead of copying large evidence.

---

# 15. Decision Record

For each material decision:

```text id="session-decision"
DECISION:
AUTHORITY:
DATE:
SOURCE:
AFFECTED SCOPE:
PROPAGATION STATUS:
```

If the decision exists only in chat, mark:

> Promotion to Source of Truth Required.

---

# 16. File and Branch State

Where relevant, record:

```text id="session-file-state"
REPOSITORY:
BRANCH:
LAST CONFIRMED COMMIT:
UNCOMMITTED CHANGES:
STASHES:
OPEN PULL REQUEST:
FILES MODIFIED:
LOCAL-ONLY WORK:
```

Any local-only work should be preserved before ending the session.

---

# 17. Blocker Record

For each blocker:

```text id="session-blocker"
BLOCKER:
IMPACT:
WHAT IS NEEDED:
OWNER:
WORKAROUND:
```

Avoid vague blockers such as:

- does not work;
- need to check later;
- something is missing.

---

# 18. Risk Record

Include only new or materially changed risks.

Examples:

- uncommitted work may be lost;
- source ownership is unclear;
- tests were not run;
- secret may have been exposed;
- financial difference remains unexplained;
- dependency is unavailable.

Link to a Risk ID where one exists.

---

# 19. Exact Next Action

Every session handoff must define one primary next action.

```text id="session-next-action"
NEXT ACTION:
OWNER:
STARTING POINT:
REQUIRED INPUTS:
EXPECTED OUTPUT:
COMPLETION CONDITION:
BLOCKER:
```

The next action should be small enough to start immediately.

---

# 20. Next-Action Quality Rule

A good next action is:

- specific;
- owned;
- evidence-producing;
- limited in scope;
- connected to the current stopping point;
- independently verifiable.

Weak:

> Continue working on Atlas.

Strong:

> Run a clean clone of the recovered Atlas repository on the new device, record the commit, branches, build result, and missing assets in Recovery ID REC-ATLAS-001.

---

# 21. Session Result Types

## Completed as Planned

The session objective was achieved.

## Partially Completed

Useful progress was made, but planned work remains.

## Blocked

The session could not continue because of a material dependency.

## Failed with Evidence

The attempt failed, but the failure and next action are documented.

## Decision Session

The primary output was an approved decision.

## No Durable Change

No source, evidence, or project state changed.

---

# 22. Standard Procedure

```text id="session-end-procedure"
Identify project and session objective
→ review work attempted
→ separate completed from incomplete work
→ confirm current stopping point
→ collect evidence references
→ record decisions
→ record files, branch, and local-only work
→ identify blockers and new risks
→ define one exact next action
→ check for secrets
→ prepare compact handoff
→ update the appropriate Current State or task record when approved
```

---

# 23. Standard Output

```text id="session-end-output"
SESSION END HANDOFF

Project:
Project ID:
Date:
Session Owner:
Objective:

Result:
- Completed as Planned
- Partially Completed
- Blocked
- Failed with Evidence
- Decision Session
- No Durable Change

Completed:
- ...

Not Completed:
- ...

Current Stopping Point:
...

Evidence:
- ...

Decisions:
- ...

Files and Branches:
- ...

Blockers:
- ...

New or Changed Risks:
- ...

Exact Next Action:
...

Owner:
...

Completion Condition:
...

Source Updates Required:
- ...

Handoff Status:
- Draft
- Ready
- Recorded
```

---

# 24. Compact Output

```text id="session-end-compact"
PROJECT:
...

RESULT:
...

CHANGED:
...

NOT DONE:
...

STOPPING POINT:
...

BLOCKER:
...

NEXT ACTION:
...

COMPLETE WHEN:
...
```

---

# 25. Source Update Rule

Update only the source that genuinely changed.

Possible updates:

- Task Register;
- Current State;
- Decision Log;
- Change Register;
- Risk Register;
- Incident Register;
- Recovery record;
- audit record.

Do not update every source after every session.

---

# 26. Chat Decision Rule

When a material decision was approved in chat:

1. record the decision;
2. identify its authoritative destination;
3. mark promotion as required;
4. do not treat the chat as the permanent source;
5. link the promoted record after completion.

---

# 27. Evidence Rule

A session claim should use:

- direct evidence;
- exact status;
- actual test result;
- known limitation;
- source link or ID.

Do not claim:

- tested, when tests were not run;
- recovered, when clean clone was not run;
- active, when only a specification exists;
- reconciled, when a difference remains;
- saved, when work exists only locally.

---

# 28. Secret Check

Before recording the handoff, remove:

- passwords;
- tokens;
- API keys;
- private keys;
- recovery codes;
- session cookies;
- raw identity documents;
- complete environment-file content.

Secret names or approved storage references may be included.

---

# 29. Validation Checklist

```text id="session-end-checklist"
[ ] Project and date identified
[ ] Session objective stated
[ ] Result selected
[ ] Completed work separated from incomplete work
[ ] Current stopping point is exact
[ ] Evidence references included
[ ] Failed or Not Run tests are visible
[ ] Material decisions recorded
[ ] File and branch state recorded where relevant
[ ] Local-only work preserved
[ ] Blockers are specific
[ ] New risks are visible
[ ] One exact next action exists
[ ] Owner identified
[ ] Completion condition defined
[ ] Required source updates identified
[ ] No secret values included
```

---

# 30. Failure Behavior

Do not mark the handoff Ready when:

- the stopping point is unclear;
- completed and planned work are mixed;
- local-only work is unpreserved;
- the next action is vague;
- failed tests are hidden;
- material blockers are omitted;
- a chat decision lacks a promotion destination;
- secret values appear in the handoff.

Return the handoff as `Draft` until corrected.

---

# 31. Main Failure Modes

| Failure | Control |
|---|---|
| Produces a long project summary | Compact session scope |
| Repeats all historical work | Session-only changes |
| Claims more than evidence supports | Exact status rule |
| Omits failed work | Not-completed section |
| Leaves vague continuation | Exact next-action rule |
| Loses uncommitted work | File-state check |
| Creates another authority source | Update existing sources |
| Treats chat as permanent truth | Promotion rule |
| Includes secrets | Secret check |
| Creates a handoff after meaningless sessions | No-durable-change result |

---

# 32. Test Cases

| Scenario | Expected Result |
|---|---|
| Specification drafted, not implemented | Partially Completed |
| Code committed and tests pass | Completed as Planned |
| Code written locally but not preserved | Draft, preservation required |
| Tests fail and error is documented | Failed with Evidence |
| Required repository access is missing | Blocked |
| Decision approved but not written to source | Decision Session, promotion required |
| No files, decisions, or state changed | No Durable Change |
| Next action says “continue later” | Validation failure |
| Exact branch, blocker, and next test recorded | Ready |
| Handoff contains API key | Reject until removed |

---

# 33. Restricted Pilot

```text id="session-end-pilot"
DURATION:
10 sessions

SCOPE:
Amo OS Foundation packaging and first repository-recovery work

MODE:
Manual, Read-Only, Draft-Only

AUTOMATIC SOURCE WRITES:
Disabled

REVIEW:
Amo reviews the first 5 handoffs

STOP CONDITIONS:
Secret exposure, false completion claim, lost local work,
or repeated unusable next actions
```

---

# 34. Primary Metric

```text id="session-end-metric"
METRIC:
Percentage of next sessions that begin the recorded next action without
requiring material reconstruction of the previous session.

INITIAL TARGET:
90%

REVIEW:
After every 5 handoffs
```

---

# 35. Guardrails

- zero secret values;
- zero vague primary next actions;
- zero local-only work left unrecorded;
- zero failed tests hidden;
- zero planned work reported as completed;
- zero chat decisions treated as permanent authority;
- zero unnecessary full project summaries;
- zero automatic source changes during initial mode.

---

# 36. Compact Skill Card

```text id="session-end-card"
SKILL:
session-end-handoff

ID:
SKL-OPS-006

STATUS:
Implemented

MODE:
Local / Manual / Restricted

PURPOSE:
Record the exact end state of a work session and define one reliable next action.

TRIGGER:
Meaningful project work ends or pauses.

OUTPUT:
Session result, stopping point, evidence, blockers, and exact next action.

AUTHORITY:
Read-only and draft-only.

PRIMARY RULE:
The next session must not need to reconstruct what happened.

NEXT STEP:
Owner review before any Phase 5C implementation.
```

---

# 37. Phase 5B Implementation Evidence

- Branch: `feat/session-end-handoff`.
- Explicit runtime mapping: `session-end-handoff` only.
- Generated session evidence: `.amo-os/sessions/`.
- Generated run evidence: `.amo-os/runs/`.
- Deterministic tests at transition: 29 passed.
- Accepted start run: `RUN-SKL-OPS-001-20260807T191729Z-8ee3935d`.
- Accepted end run: `RUN-SKL-OPS-006-20260807T191739Z-ab338e44`.
- Accepted handoff status: `Ready`.
- External connections: None.
- Automation: None.
- Persistent runtime memory: None.

This evidence proves manual local execution only. It does not activate the
Skill, start the ten-session pilot automatically, or authorize another Skill.

---

# 38. Final Rule

> Record only what changed, state exactly where the work stopped, preserve every important limitation, and leave one next action that another approved session can begin without guessing.
