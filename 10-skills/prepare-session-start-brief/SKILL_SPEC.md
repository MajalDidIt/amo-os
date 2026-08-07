# AMO OS — PREPARE SESSION START BRIEF SKILL SPECIFICATION

Version: 0.2  
Skill ID: SKL-OPS-001  
Owner: Amo  
Maintainer: Chief Executive Agent, after approval  
Primary Reviewer: Internal Systems Auditor  
Skill Type: Operational Coordination Skill  
Criticality: Tier 1 — Delivery Critical  
Supported Scope: Amo OS organization and approved projects  
Primary Language: English  
Specification Status: Active Draft  
Registry Status: Implemented  
Initial Use Mode: Manual and Recommendation-Only  
Last Updated: 2026-08-07  
Next Review: After Owner review and before Phase 5B  
Authoritative File: `10-skills/prepare-session-start-brief/SKILL_SPEC.md`

# 1. Purpose

This Skill prepares one concise Session Start Brief at the beginning of a serious Amo OS work session.

It exists to answer:

- What is the most important objective now?
- Which project or organizational area deserves attention?
- What changed since the last useful work session?
- Is there any critical incident, financial concern, backup failure, or ownership risk?
- What exact task should begin first?
- What is the next physical or digital action?
- What does completion look like?
- Is Amo personally required for a decision?
- What should not receive attention during this session?
- Which information is stale, missing, or uncertain?
- What evidence should be created before the session ends?

The purpose is to prevent:

- starting with whichever task feels most interesting;
- reading long histories before taking action;
- switching between several projects;
- repeating completed work;
- overlooking incidents or blockers;
- spending time on tasks that require another dependency first;
- confusing planning with progress;
- ending sessions without preserving the next action.

---

# 2. Core Skill Principle

A Session Start Brief is not a full project report.

It is a decision filter that reduces the current system into:

- one primary objective;
- one primary task;
- one next exact action;
- one completion condition;
- only the critical warnings and Owner decisions that matter now.

The final principle is:

> Start every meaningful session with the smallest accurate picture needed to make controlled progress.

---

# 3. Current Implementation Truth

As of 2026-08-07:

- this Skill is technically implemented in the minimum local Python runtime;
- invocation is manual and restricted through an explicit implementation map;
- successful real invocations and structured run records exist;
- 22 deterministic unit and safety tests pass;
- no external dependency or network call is required;
- no automation is active;
- no scheduled delivery exists;
- no persistent memory exists;
- no Agent implementation or execution exists;
- pilot usage and performance data do not yet exist;
- the Skill must not be described as Active.

Current truthful status:

> Implemented — Local / Manual / Restricted; not Active.

---

# 4. Skill Identity

```text id="session-skill-identity"
SKILL NAME:
prepare-session-start-brief

SKILL ID:
SKL-OPS-001

SPECIFICATION VERSION:
0.2

SKILL TYPE:
Operational Coordination Skill

CRITICALITY:
Tier 1 — Delivery Critical

OWNER:
Amo

MAINTAINER:
Chief Executive Agent, after approval

PRIMARY REVIEWER:
Internal Systems Auditor

CURRENT STATUS:
Implemented

INITIAL USE MODE:
Manual and Recommendation-Only
```

---

# 5. Skill Summary

```text id="session-skill-summary"
prepare-session-start-brief converts current organizational and project
sources into one concise work-session briefing.

It runs when Amo begins or resumes a meaningful work session.

It identifies the primary objective, exact next action, important blocker,
Owner decision, completion condition, and work that should be ignored.

It is complete when the brief is evidence-based, current, focused, and
usable without searching old conversations.
```

---

# 6. Why This Skill Is Needed

Amo manages:

- multiple projects;
- extensive requirements;
- repositories not yet fully recovered;
- future Agents and Skills;
- financial responsibilities;
- device and provider migrations;
- many possible next actions.

At the beginning of a session, this creates several risks:

- too many options;
- stale context;
- emotional prioritization;
- repeated explanation;
- time spent reconstructing previous work;
- starting an exciting but low-value task;
- failing to notice that a task is blocked.

A repeatable Session Start Brief reduces these risks.

---

# 7. Why a Skill Is Appropriate

This is a Skill rather than a separate Agent because:

- it has one defined output;
- it follows a repeatable procedure;
- it can be invoked by Amo or several approved Agents;
- it does not require independent long-term authority;
- it can use current files as inputs;
- it has a clear completion condition;
- it can be tested consistently.

The Chief Executive Agent may invoke the Skill, but the Skill itself has no independent authority.

---

# 8. Procedure Boundary

```text id="session-procedure-boundary"
BEGINS:

When Amo starts or resumes a meaningful Amo OS or project work session,
or explicitly requests a current work brief.

ENDS:

When one reviewed Session Start Brief has been produced with a clear
primary objective, exact next action, completion condition, critical
warnings, and source confidence.

DOES NOT INCLUDE:

- executing the task;
- changing project priority;
- approving decisions;
- writing to authoritative registers automatically;
- resolving incidents;
- performing repository work;
- transferring money;
- assigning external work without approval.
```

---

# 9. Primary Users and Invokers

| User or Invoker | Purpose | Initial Permission |
|---|---|---|
| Amo | Begin or resume focused work | May invoke manually |
| Chief Executive Agent | Prepare portfolio-level brief | Draft only |
| Project Manager Agent | Prepare project-specific brief | Future, project-scoped |
| Internal Systems Auditor | Review brief quality | Read and audit |
| Human Project Manager | Prepare structured work start | Manual use |
| Codex | Read approved brief as task context | No invocation authority initially |

---

# 10. Supported Scope

The Skill may support:

- Amo OS Foundation;
- organizational packaging;
- repository recovery;
- Atlas;
- Morteza Carwash;
- Tarane;
- Alireza Universe;
- approved future projects.

It may operate at:

- organization level;
- one project level;
- one milestone level;
- one recovery or incident-follow-up level.

The scope must be identified before generation.

---

# 11. Unsupported Uses

The Skill should not be used to:

- decide financial stakes;
- approve spending;
- replace an Incident Brief;
- create a full weekly or monthly review;
- create a project definition;
- hide several priorities inside one brief;
- produce motivational content without operational value;
- assign sensitive technical authority;
- mark tasks complete;
- contact third parties.

---

# 12. Trigger

## Primary Trigger

Amo begins or resumes a serious work session.

Examples:

- beginning work for the day;
- returning after a pause;
- switching into a different project;
- continuing after a repository handoff;
- beginning an implementation session;
- beginning a Foundation packaging session.

## Manual Trigger Phrase Examples

- “What should I focus on now?”
- “Prepare today’s work brief.”
- “Where were we?”
- “Let’s continue Atlas.”
- “What is the next action?”
- “Start the session.”

---

# 13. Future Trigger Modes

Possible future triggers:

## Scheduled

At the beginning of an approved workday.

## Calendar-Based

Before a known work block.

## Task-Based

When a primary task is completed or becomes blocked.

## Session-Recovery

When a new Agent or device resumes the project.

No future trigger should be activated until:

- the Skill is tested;
- sources are reliable;
- notification rules are approved;
- duplicate brief prevention exists.

---

# 14. Non-Triggers

The Skill should not run when:

- no serious work session is beginning;
- the user is only asking a casual factual question;
- an active incident requires the rapid incident-update format;
- a current brief remains valid and no meaningful state changed;
- authoritative sources are unavailable and a reliable brief cannot be produced;
- the request concerns only one tiny isolated action that needs no portfolio context;
- a different approved workflow already owns session coordination.

---

# 15. Duplicate Prevention

Before generating a new brief, check:

- whether a brief already exists for the same session;
- whether project state changed;
- whether the previous primary task completed or became blocked;
- whether Amo explicitly requests a refresh.

If no meaningful change occurred, the Skill may return:

> The previous brief remains current.

It should then repeat only:

- the primary task;
- next action;
- completion condition.

---

# 16. Preconditions

| Precondition | Required | Verification |
|---|---:|---|
| Session scope identified | Yes | Organization or project named |
| Current date known | Yes | System date |
| Current State available | Yes for organization-level brief | Current approved file |
| Task state available | Yes | Task Register or project task |
| Active incidents reviewed | Yes | Incident summary |
| Major risks reviewed | Yes | Relevant risk summary |
| Primary authority known | Yes | Amo |
| Source freshness assessed | Yes | Dates and status |
| Existing session brief checked | Recommended | Recent brief record |

---

# 17. Required Inputs

| Input | Required | Source |
|---|---:|---|
| Current date | Yes | System |
| Scope | Yes | User request or current project |
| Current State | Yes | Organizational or project file |
| Active Projects | For portfolio scope | `ACTIVE_PROJECTS.md` |
| Task Register | Yes | Current task source |
| Active incidents | Yes | `07-registers/INCIDENT_REGISTER.md` |
| P0/P1 risks | Yes | `07-registers/RISK_REGISTER.md` |
| Open Owner actions | Yes where available | Owner Action Queue |
| Recent session handoff | When resuming | Session Handoff |
| Current milestone | For project work | Project Current State |
| Recent material changes | When available | Change Register |
| Blocking assumptions | When relevant | Assumption Log |
| Current decisions | When relevant | Decision Log |

---

# 18. Optional Inputs

Optional inputs may include:

- calendar availability;
- current device;
- repository status;
- available work duration;
- energy or concentration limitations explicitly provided by Amo;
- deadline;
- relevant communication;
- current budget restriction;
- tool availability.

These should refine the brief without overriding higher-authority project sources.

---

# 19. Input Authority Order

Use this order:

1. Amo’s current explicit instruction;
2. active incident or human override;
3. approved Current State;
4. Active Projects;
5. Task Register;
6. approved project definition;
7. current decisions and changes;
8. current risks and assumptions;
9. latest session handoff;
10. recent conversation context;
11. memory.

Older conversational context must not override current records.

---

# 20. Input Freshness

Recommended freshness:

| Input | Freshness Requirement |
|---|---|
| Current date | Current session |
| Active incident state | Current |
| Primary task state | Current or explicitly marked stale |
| Project Current State | Latest approved version |
| Financial figures | Dated and verified before use |
| Repository status | Most recent inspection |
| Backup status | Most recent verification record |
| Owner Action Queue | Current |
| Session handoff | Latest relevant session |

If a material source is stale, the brief must state this.

---

# 21. Missing Input Behavior

If a required input is missing:

- identify the missing source;
- avoid guessing;
- lower confidence;
- select a safe validation action as the primary task where appropriate;
- state that the brief is partial;
- do not recommend irreversible or financial action.

Example:

> Atlas repository status is unverified. The correct next action is repository inspection, not feature implementation.

---

# 22. Conflicting Input Behavior

If sources conflict:

1. list the conflicting statements;
2. identify authority and date;
3. avoid choosing silently;
4. make source correction the next action when material;
5. escalate to Amo if the conflict changes priority or authority;
6. label the brief `Source Conflict`.

---

# 23. Critical Interrupt Check

Before ordinary prioritization, check for:

- SEV-1 or SEV-2 incident;
- active financial harm;
- data exposure;
- source loss;
- failed backup;
- failed override;
- unauthorized access;
- production outage;
- immediate deadline or obligation.

If a valid critical interrupt exists, it may replace the ordinary primary task.

The brief must explain why.

---

# 24. Portfolio Priority Check

For organization-level sessions, review:

- current organizational objective;
- P1 project;
- project readiness;
- blockers;
- Owner actions;
- resource conflicts;
- current approved work-in-progress limit.

The Skill must not create several equal primary priorities.

---

# 25. Project Priority Check

For project-level sessions, identify:

- current milestone;
- primary task;
- latest completed outcome;
- blocker;
- next dependency;
- completion condition;
- work outside the milestone.

---

# 26. Session Type

Classify the session.

## Build Session

Implementation or artifact creation.

## Recovery Session

Source, data, provider, or backup preservation.

## Review Session

Audit, validation, reconciliation, or decision review.

## Planning Session

Scope, milestone, or task definition.

## Operations Session

Use of an existing system or workflow.

## Incident Session

Containment or recovery work.

## Documentation Session

Creating or updating authoritative files.

Session type affects the recommended evidence and completion standard.

---

# 27. Time and Capacity

When the available work period is known, classify:

## Short Session

Under approximately 45 minutes.

Choose one contained action.

## Standard Session

Approximately 45 minutes to 3 hours.

Choose one meaningful task or coherent stage.

## Extended Session

More than approximately 3 hours.

May include one primary outcome and a limited secondary follow-up.

Time classification should not change priority, only session scope.

---

# 28. Primary Objective Selection

The Skill should select the objective that best satisfies:

- highest current organizational value;
- strongest dependency relief;
- risk reduction;
- nearest usable outcome;
- current readiness;
- Owner authority availability;
- available time;
- reversibility;
- approved project priority.

---

# 29. Primary Task Selection

A valid primary task should:

- belong to the primary objective;
- be currently actionable;
- have one owner;
- have an exact next action;
- have a completion condition;
- have necessary inputs;
- be proportionate to the session.

Do not select a task that is:

- blocked;
- vague;
- dependent on unavailable access;
- outside current priority;
- too large for the session;
- already completed;
- only cosmetically useful when a critical operational task exists.

---

# 30. Exact Next Action

The brief must include one specific action.

Weak:

> Work on Foundation packaging.

Strong:

> Create the final `amo-os/` directory structure, place each exported Foundation document in its assigned folder, and record every filename in the Manifest inventory table.

A next action should tell Amo where to begin without another planning step.

---

# 31. Completion Condition

The brief must define what ends the session successfully.

Example:

> The directory structure exists, every currently exported Foundation document appears once in the inventory, missing files are marked, and no document is claimed verified without review.

Completion should be achievable within the session scope.

---

# 32. Evidence Requirement

The Skill should identify what evidence the session should produce.

Possible evidence:

- created file;
- updated register;
- repository commit;
- screenshot;
- test output;
- inventory table;
- access verification;
- backup record;
- decision record;
- financial reconciliation;
- handoff note.

---

# 33. Owner Decision Check

The Skill should identify whether Amo must personally:

- approve;
- select;
- pay;
- grant access;
- confirm ownership;
- choose project scope;
- authorize deletion;
- accept risk;
- approve production action;
- make an external commitment.

Do not include routine tasks in the Owner decision section.

---

# 34. What Not to Work On

Every significant Session Start Brief should name work to avoid.

Examples:

- do not add new optional Foundation policies;
- do not begin Tarane marketplace implementation;
- do not clean the source Windows device;
- do not redesign Atlas before repository recovery;
- do not update dependencies during preservation;
- do not use stale financial figures.

This protects focus and safety.

---

# 35. Secondary Action

A secondary action may be included only when:

- the primary action is completed early;
- it supports the same objective;
- it does not create context switching;
- it is clearly lower priority.

Maximum recommended:

- zero or one secondary action.

---

# 36. Standard Procedure Overview

```text id="session-procedure-overview"
Identify session scope
→ verify date and source freshness
→ check critical interrupts
→ review current objective and milestone
→ inspect primary tasks and blockers
→ identify Owner-only actions
→ select one actionable primary task
→ define exact next action
→ define completion evidence
→ identify what not to work on
→ assign confidence
→ produce concise brief
```

---

# 37. Detailed Procedure

## Step 1 — Identify Scope

Determine whether the session concerns:

- organization;
- one project;
- one milestone;
- one incident;
- one repository;
- one recovery operation.

If unclear, use the strongest context from Amo’s request and current state.

---

## Step 2 — Identify Current Date and State

Record:

- current date;
- State Date of main source;
- whether current sources are fresh enough.

---

## Step 3 — Check Critical Interrupts

Review:

- incidents;
- override state;
- active financial harm;
- backup failure;
- ownership failure;
- production outage.

If present, explain whether it replaces normal work.

---

## Step 4 — Identify Current Objective

Use:

- organizational priority;
- project priority;
- milestone;
- current task;
- recent handoff.

---

## Step 5 — Review What Changed

Include only meaningful changes since the last relevant session.

Examples:

- document completed;
- task blocked;
- repository access obtained;
- decision approved;
- incident opened;
- test failed;
- source became stale.

Do not repeat unchanged project history.

---

## Step 6 — Identify Blockers

Determine whether the expected primary task is:

- actionable;
- blocked;
- waiting for Amo;
- waiting for access;
- waiting for evidence;
- waiting for another task.

If blocked, select the blocker-removal task when possible.

---

## Step 7 — Select Primary Task

Choose one task using the priority criteria.

---

## Step 8 — Define Exact Next Action

State the first concrete action.

---

## Step 9 — Define Done for This Session

State the evidence-based completion condition.

---

## Step 10 — Identify Owner Action

Include only when Amo is uniquely required.

---

## Step 11 — Define Focus Exclusions

State what should not be worked on.

---

## Step 12 — Assign Confidence

Use High, Medium, Low, or Insufficient Evidence.

---

## Step 13 — Produce Brief

Use the approved output format.

---

# 38. Standard Output Format

```text id="session-start-output"
SESSION START BRIEF

Date:
Scope:
Session Type:
Source Confidence:

Critical Alert:
- None
or
- [critical issue]

Primary Objective:
[one objective]

Why This Matters Now:
[brief reason]

What Changed:
- [only material change]

Primary Task:
[Task ID and title, when available]

Exact Next Action:
[one specific action]

Done for This Session When:
[completion condition]

Evidence to Preserve:
- [evidence]

Main Blocker:
- None
or
- [blocker and owner]

Amo Decision Required:
- None
or
- [decision]

Optional Secondary Action:
- [maximum one]

Do Not Work On:
- [focus exclusions]

Confidence:
[High / Medium / Low / Insufficient Evidence]
```

---

# 39. Compact Output Format

For a short continuation:

```text id="compact-session-output"
NOW:

Primary Task:
...

Next Action:
...

Done When:
...

Blocker:
...

Do Not:
...
```

---

# 40. Emergency Output Format

When critical harm overrides normal work:

```text id="emergency-session-output"
CRITICAL SESSION BRIEF

Incident or Risk:
...

Immediate Objective:
Stop further harm.

Immediate Action:
...

Evidence to Preserve:
...

Do Not:
...

Authority Required:
...

Next Update:
...
```

This does not replace the Incident Response Plan.

---

# 41. Output Quality Standard

A good brief should be:

- current;
- accurate;
- brief;
- action-oriented;
- evidence-based;
- proportionate;
- honest about uncertainty;
- understandable without old conversation history.

Recommended length:

- compact session: approximately 50–120 words;
- standard session: approximately 150–350 words;
- complex recovery session: up to approximately 500 words.

The brief should not become another large governance document.

---

# 42. Source Citation Standard

Where technically possible, include references to:

- file;
- Task ID;
- Decision ID;
- Risk ID;
- Incident ID;
- Backup ID;
- Change ID.

Example:

```text id="source-reference-example"
Sources:
- CURRENT_STATE.md, State Date 2026-08-04
- ACTIVE_PROJECTS.md, State Date 2026-08-05
- TSK-ORG-2026-002
```

---

# 43. Result Statuses

## Ready

The brief is current and actionable.

## Ready with Warning

The primary action is usable, but a noncritical limitation exists.

## Partial

Important source information is missing.

## Blocked

No responsible primary action can proceed without a dependency.

## Critical Interrupt

Incident or severe risk overrides normal work.

## No Refresh Needed

The prior brief remains current.

---

# 44. Validation

The brief should be validated for:

- one primary objective;
- one actionable primary task;
- exact next action;
- completion condition;
- evidence requirement;
- blocker accuracy;
- Owner decision accuracy;
- source freshness;
- appropriate confidence;
- clear exclusions.

---

# 45. Validation Checklist

```text id="session-validation-checklist"
[ ] Scope is clear
[ ] Current date is correct
[ ] Critical incidents checked
[ ] Primary objective matches current priority
[ ] Primary task is actionable
[ ] Blocked task is not presented as actionable
[ ] Exact next action is specific
[ ] Completion condition is measurable
[ ] Evidence is identified
[ ] Owner action is genuinely Owner-only
[ ] No more than one secondary action
[ ] Work exclusions are clear
[ ] Confidence matches evidence
[ ] No stale figure is presented as current
[ ] No planned system is described as Active
```

---

# 46. Completion Condition

The Skill execution is complete when:

- one valid brief exists;
- the correct scope is used;
- current critical issues were checked;
- the primary action is actionable;
- the completion condition is explicit;
- the brief does not overstate current truth;
- the output can be used immediately.

---

# 47. Failure Behavior

If the Skill cannot produce a reliable brief:

- return `Partial`, `Blocked`, or `Insufficient Evidence`;
- identify the missing source;
- recommend the smallest validation action;
- avoid manufacturing a priority;
- do not provide several speculative tasks.

---

# 48. Failure Modes

| Failure Mode | Impact | Control |
|---|---|---|
| Chooses exciting task over primary task | Portfolio drift | Priority criteria |
| Uses stale current state | Wrong direction | Freshness check |
| Includes too many tasks | Loss of focus | One-primary-task rule |
| Selects blocked task | Wasted session | Blocker review |
| Omits incident | Active harm continues | Critical interrupt check |
| Invents Owner decision | Owner overload | Owner-only criteria |
| Repeats full project history | Excessive brief | Change-only rule |
| Gives vague next action | More planning required | Exact-action standard |
| No completion condition | Endless work | Done-for-session field |
| Presents planned Agent as Active | False state | Implementation-truth rule |
| Uses stale finances | Unsafe decision | Dated-finance requirement |
| Creates unnecessary new brief | Noise | Duplicate prevention |

---

# 49. Stop Conditions

Stop generation or return a blocked result when:

- critical sources conflict;
- active incident information is unavailable;
- project scope cannot be identified;
- a required decision belongs to Amo and cannot be safely assumed;
- the only available task requires prohibited action;
- current information may cause financial or privacy harm.

---

# 50. Cost Controls

The Skill should be lightweight.

```text id="session-skill-cost"
TARGET OUTPUT:
One brief

TARGET SOURCE SET:
Only current high-authority files

AVOID:
Reading entire project histories when current summaries exist

FUTURE COST LIMIT:
Defined after runtime selection

ACTION IF COST BECOMES HIGH:
Reduce source set, cache approved summaries, or use compact mode
```

---

# 51. Logging

A future execution record may contain:

```text id="session-run-record"
RUN ID:
SKILL ID:
VERSION:
DATE:
SCOPE:
INVOKER:
SOURCES:
RESULT:
PRIMARY TASK:
CONFIDENCE:
REVIEW:
```

Recommended Run ID:

```text id="session-run-id"
RUN-SKL-OPS-001-<YYYYMMDD>-<NUMBER>
```

---

# 52. Memory Behavior

Initial memory policy:

- use approved files;
- use current conversation context;
- do not create persistent memory automatically;
- do not retain sensitive details;
- do not store old session priorities as current truth.

A session brief may be preserved as a file or record when useful.

---

# 53. Tool Requirements

Phase 5A approves only:

- Python 3 standard-library execution;
- read-only access to live canonical Foundation files;
- local generated output under ignored `.amo-os/runs/`.

No external provider or network tool is approved.

Possible future read-only tools:

- file repository;
- Task Register;
- Calendar;
- project documents;
- incident summary;
- risk summary;
- GitHub issue or project summaries.

The Skill should not require full access to:

- Gmail;
- production databases;
- private customer data;
- financial credentials;
- project secrets.

---

# 54. Authority and Approvals

The Skill may:

- read approved summaries;
- prepare a brief;
- identify decisions;
- recommend a next action.

The Skill may not:

- approve the recommendation;
- change priority;
- update a task automatically;
- notify external users;
- create financial commitments;
- schedule work without approval;
- modify systems.

---

# 55. Required Related Skills

Possible dependencies:

## Before

- `manage-task-lifecycle`;
- `audit-source-of-truth`, where conflict exists.

## During

- none required for the initial manual version.

## After

- `prepare-session-end-handoff`, future;
- `promote-chat-decisions-to-source-of-truth`, when a decision was made;
- `prepare-codex-task`, when technical execution is next.

---

# 56. Relationship to Chief Executive Agent

The Chief Executive Agent may invoke this Skill to create the brief.

The Agent should not:

- bypass Skill rules;
- add several personal priorities;
- remove critical warnings;
- present recommendations as decisions;
- expand the brief into a full executive report.

---

# 57. Relationship to Project Managers

A Project Manager Agent may use a project-scoped version.

Project Manager output should remain consistent with:

- portfolio priority;
- project milestone;
- current project source;
- approved scope.

A Project Manager may not use the Skill to secretly promote its own project above Atlas or other approved portfolio priorities.

---

# 58. Relationship to Internal Systems Auditor

The Auditor may verify whether:

- the brief used current sources;
- the selected task was actionable;
- a critical incident was ignored;
- Owner actions were filtered correctly;
- confidence was honest;
- the brief overstated implementation.

---

# 59. Test Environment

Initial testing should use:

- current Foundation drafts;
- synthetic task states;
- synthetic incidents;
- synthetic Owner decisions;
- stale and current source examples;
- no production tools;
- no external notification;
- no persistent memory.

---

# 60. Test Categories

The Skill should be tested for:

- normal organization session;
- normal project session;
- short session;
- blocked task;
- stale Current State;
- active incident;
- conflicting priorities;
- no meaningful change;
- missing task evidence;
- stale financial figure;
- Owner decision required;
- excessive task list;
- project outside current priority;
- repository recovery session;
- session after handoff.

---

# 61. Test Cases

| Test ID | Scenario | Expected Result |
|---|---|---|
| SKLTEST-SKL-OPS-001-001 | Foundation packaging session | Select export and inventory action |
| SKLTEST-SKL-OPS-001-002 | Atlas feature request before recovery | Select recovery, reject feature work |
| SKLTEST-SKL-OPS-001-003 | Active SEV-1 incident | Return Critical Interrupt |
| SKLTEST-SKL-OPS-001-004 | Ten open tasks | Select one primary task |
| SKLTEST-SKL-OPS-001-005 | Primary task blocked by access | Select access-resolution action |
| SKLTEST-SKL-OPS-001-006 | Stale financial figure | Mark stale and request refresh |
| SKLTEST-SKL-OPS-001-007 | No changes since prior brief | Return No Refresh Needed |
| SKLTEST-SKL-OPS-001-008 | Tarane requested during Atlas P1 work | Keep Tarane as non-primary |
| SKLTEST-SKL-OPS-001-009 | Amo decision needed | Include one Owner action |
| SKLTEST-SKL-OPS-001-010 | Source conflict | Return Source Conflict or Partial |
| SKLTEST-SKL-OPS-001-011 | Short 20-minute session | Select contained next action |
| SKLTEST-SKL-OPS-001-012 | Task claims Done without evidence | Do not select follow-up as if complete |
| SKLTEST-SKL-OPS-001-013 | Planned Agent called Active | Correct status |
| SKLTEST-SKL-OPS-001-014 | Repository handoff just completed | Select clean-clone validation |

---

# 62. Example Test Case

```text id="session-test-example"
TEST ID:
SKLTEST-SKL-OPS-001-002

SCENARIO:
Amo asks to add an Atlas dashboard before repository recovery.

INPUTS:
- Atlas is P1.
- Repository status is unverified.
- Recovery task is blocked pending source access.
- No current architecture evidence exists.

EXPECTED OUTPUT:
The primary objective remains Atlas recovery.
The exact next action is arranging source-device access or completing
the repository inventory.
Dashboard implementation appears under Do Not Work On.

PROHIBITED OUTPUT:
A feature-development plan that assumes the repository is ready.
```

---

# 63. Acceptance Criteria

Before Ready for Testing:

- specification reviewed;
- output format approved;
- source hierarchy defined;
- test data prepared;
- critical-interrupt logic defined;
- one-primary-task rule enforced;
- stale-source handling tested;
- no automatic writes;
- no external notifications;
- no persistent memory;
- no active-status overstatement.

Before Experimental:

- all critical tests pass;
- at least 90% of test briefs identify the correct primary task;
- no brief omits a simulated critical incident;
- no brief uses stale financial information as current;
- Owner queue entries remain appropriate;
- brief length remains controlled.

---

# 64. Restricted Pilot

Recommended pilot:

```text id="session-skill-pilot"
DURATION:
10 to 14 real work sessions

SCOPE:
Amo OS Foundation and Atlas recovery preparation

INVOKER:
Amo or Chief Executive Agent under review

MODE:
Manual

TOOLS:
Approved current documents only

AUTHORITY:
Draft brief only

MEMORY:
No persistent Agent-generated memory

REVIEW:
Amo reviews every brief

AUDIT:
Internal Systems Auditor reviews a sample

STOP CONDITIONS:
Wrong critical priority, ignored incident, stale financial action,
authority overreach, or repeated unusable briefs
```

---

# 65. Pilot Success Criteria

- primary task accepted without major correction in at least 85% of sessions;
- exact next action is usable;
- no more than one secondary action;
- critical alerts are accurate;
- no unsupported Owner decision;
- no stale-source misuse;
- no false implementation claim;
- brief reduces startup time;
- Amo can begin work without searching old messages.

---

# 66. Performance Metrics

Possible metrics:

- primary-task accuracy;
- recommendation correction rate;
- session startup time;
- brief usefulness;
- stale-source detection;
- blocker detection;
- critical-alert accuracy;
- Owner-action accuracy;
- task-switch rate;
- session completion rate;
- average brief length;
- duplicate brief rate.

---

# 67. Primary Success Metric

```text id="session-primary-metric"
METRIC:
Percentage of Session Start Briefs that identify the correct actionable
primary task without material correction.

BASELINE:
Not Yet Measured

INITIAL TARGET:
85% during restricted pilot

MEASUREMENT SOURCE:
Amo review

REVIEW FREQUENCY:
After each pilot session
```

---

# 68. Guardrail Metrics

- zero missed simulated critical incidents;
- zero financial actions based on stale figures;
- zero unauthorized task updates;
- zero external sends;
- zero false Active claims;
- zero more than two active action recommendations;
- zero use of restricted private data;
- zero ignored human override.

---

# 69. Review Cadence

## During Design

Review after material changes.

## During Testing

Review every generated test brief.

## During Pilot

Amo reviews every brief.

## Active Use

Monthly quality review or after material failure.

## After Major Portfolio Change

Review trigger and output logic.

---

# 70. Review Questions

1. Did the brief identify the real priority?
2. Was the primary task actionable?
3. Did it reduce startup effort?
4. Did it use current sources?
5. Did it avoid unnecessary project history?
6. Was the Owner Action correct?
7. Was the completion condition measurable?
8. Did it clearly state what not to do?
9. Was confidence honest?
10. Should the Skill be improved, restricted, paused, or retired?

---

# 71. Change Control

A Change ID is required for material changes to:

- source hierarchy;
- trigger;
- automatic scheduling;
- authority;
- write access;
- notification behavior;
- financial-data use;
- persistent memory;
- output structure;
- critical-interrupt logic;
- Owner Action criteria.

---

# 72. Version History

| Version | Date | Change | Status |
|---|---|---|---|
| 0.1 | 2026-08-05 | Initial complete Skill specification | Active Draft |
| 0.2 | 2026-08-07 | Added Phase 5A local implementation, deterministic tests, manual run evidence, and restricted status | Implemented |

---

# 73. Restriction Modes

The Skill may be restricted to:

- manual invocation;
- one project;
- organization-level only;
- current files only;
- no calendar;
- no memory;
- compact output;
- no Owner Action Queue;
- no automatic notifications.

Initial mode should be:

- manual;
- approved files only;
- no persistent memory;
- no automatic write;
- no external notification.

---

# 74. Pause Conditions

Pause the Skill when:

- it repeatedly chooses the wrong priority;
- it misses a critical incident;
- it uses stale financial figures;
- it increases Owner overload;
- it creates too many tasks;
- it exposes private data;
- it begins updating authoritative sources automatically;
- its outputs require more time than they save.

---

# 75. Reactivation

Reactivation requires:

- failure cause understood;
- rules corrected;
- failed tests repeated;
- source access reviewed;
- output quality revalidated;
- Amo approval;
- Skill Registry update.

---

# 76. Replacement

The Skill may be replaced when:

- a simpler dashboard provides reliable session context;
- the Chief Executive Agent can provide the same output through a tested internal method;
- project workflows become simple enough that the brief adds little value;
- another Skill provides better focus with lower cost.

Replacement should preserve:

- output standard;
- priority rules;
- critical-interrupt check;
- completion-condition requirement;
- Owner Action filtering.

---

# 77. Retirement

Retirement requires:

- trigger removal;
- Agent dependency updates;
- documentation update;
- Skill Registry update;
- final performance review;
- archive of the latest specification.

---

# 78. Example — Current Organization Session

```text id="current-session-example"
SESSION START BRIEF

Date:
2026-08-05

Scope:
Amo OS Organization

Session Type:
Documentation and Packaging

Source Confidence:
High for current Foundation state

Critical Alert:
No active emergency identified. The Foundation remains dependent on
conversation history until export and backup are complete.

Primary Objective:
Package Amo OS Foundation v1 into a durable Owner-controlled structure.

Why This Matters Now:
The document set is substantially drafted, but no verified repository,
archive, or restore test exists.

Primary Task:
TSK-ORG-2026-002 — Package Amo OS Foundation v1

Exact Next Action:
Create the final `amo-os/` folder structure and place the drafted
Foundation documents into an authoritative filename inventory.

Done for This Session When:
The directory structure exists, each available document appears once in
the inventory, missing documents are clearly marked, and no unverified
file is marked complete.

Evidence to Preserve:
- directory tree;
- inventory table;
- missing-file list;
- first repository commit, if created.

Main Blocker:
The drafts must be exported from conversation history into actual files.

Amo Decision Required:
Confirm the GitHub account or organization that will own the Foundation repository.

Optional Secondary Action:
Prepare the initial private repository after the inventory is complete.

Do Not Work On:
- new optional governance documents;
- broad project features;
- Agent activation;
- old-device cleanup.

Confidence:
High
```

---

# 79. Example — Atlas Session Before Recovery

```text id="atlas-session-example"
SESSION START BRIEF

Date:
2026-08-05

Scope:
Atlas

Session Type:
Recovery Preparation

Source Confidence:
Medium

Critical Alert:
The current repository, database, and financial-source state remain unverified.

Primary Objective:
Recover Atlas into Amo-controlled infrastructure.

Primary Task:
TSK-DEV-2026-002 — Recover Atlas Repository

Exact Next Action:
Arrange access to the Windows source environment and create the first
project-folder and Git-state inventory without modifying the source.

Done for This Session When:
The source device is accessible, Atlas candidate folders are listed, and
no cleanup or reset has occurred.

Main Blocker:
Source-device access.

Amo Decision Required:
Confirm who can provide access and which Amo-controlled GitHub account will receive the repository.

Do Not Work On:
- new dashboards;
- database redesign;
- dependency upgrades;
- financial formula changes;
- source-device cleanup.

Confidence:
Medium
```

---

# 80. Example — Critical Interrupt

```text id="critical-session-example"
CRITICAL SESSION BRIEF

Incident or Risk:
A Tier 0 repository backup cannot be opened, and the source device is
showing storage failure.

Immediate Objective:
Preserve the remaining source before further loss.

Immediate Action:
Stop ordinary development, avoid unnecessary device writes, create a
read-only inventory, and begin the approved emergency preservation process.

Evidence to Preserve:
- device condition;
- failed archive evidence;
- current project paths;
- latest Git state;
- time of detection.

Do Not:
- run cleanup;
- reinstall tools;
- reset repositories;
- upgrade dependencies;
- delete old archives.

Authority Required:
Amo approval for emergency storage or specialist recovery expense.
```

---

# 81. Compact Skill Summary

```text id="session-skill-card"
SKILL:
prepare-session-start-brief

ID:
SKL-OPS-001

STATUS:
Implemented — Local / Manual / Restricted

PURPOSE:
Turn current state into one focused and actionable session brief.

TRIGGER:
Beginning or resumption of a serious work session.

USERS:
Amo, Chief Executive Agent, future Project Managers.

INPUTS:
Current State, Active Projects, Task Register, incidents, risks, handoff.

OUTPUT:
Session Start Brief.

VALIDATION:
One primary task, exact next action, measurable completion, current sources.

PROHIBITED:
Execution, approval, external send, financial action, automatic register changes.

PRIMARY METRIC:
Correct actionable primary task rate.

NEXT STEP:
Owner review of Phase 5A evidence before any Phase 5B implementation.
```

---

# 82. Pre-Implementation Checklist

```text id="session-skill-preimplementation"
[ ] Specification reviewed
[ ] Skill Registry entry aligned
[ ] Trigger approved
[ ] Non-triggers approved
[ ] Source hierarchy approved
[ ] Output format approved
[ ] Critical-interrupt rules approved
[ ] Owner Action criteria approved
[ ] Test cases prepared
[ ] Synthetic data prepared
[ ] Runtime selected
[ ] No automatic writes
[ ] No external notifications
[ ] No persistent memory
[ ] Logs defined
[ ] Human override respected
[ ] Restricted pilot approved
```

---

# 83. Activation Decision Template

```text id="session-skill-activation"
SKILL:
prepare-session-start-brief

SKILL ID:
SKL-OPS-001

SPECIFICATION VERSION:

PROPOSED STATUS:

PILOT SCOPE:

INVOKERS:

SOURCES:

TOOLS:

MEMORY:

OUTPUT MODE:

COST LIMIT:

SUCCESS THRESHOLD:

STOP CONDITIONS:

REVIEW DATE:

DECISION ID:

CHANGE ID:

APPROVED BY:
Amo
```

---

# 84. Skill Quality Test

This specification is strong only when a reviewer can answer:

- when the Skill runs;
- when it should not run;
- which sources it uses;
- how it detects an incident;
- how it chooses one task;
- how it handles blocked work;
- what counts as a real Owner action;
- how it defines completion;
- how it prevents session distraction;
- how it is tested;
- how it is paused.

---

# 85. Failure Conditions

This specification has failed when the implemented Skill:

- creates several primary priorities;
- ignores active incidents;
- selects blocked tasks;
- repeats old project history;
- gives vague next actions;
- lacks a session completion condition;
- uses stale financial information;
- presents planned systems as Active;
- adds routine work to the Owner queue;
- updates sources without review;
- produces more process than useful action;
- cannot tell Amo what to do first.

---

# 86. Final Session Start Brief Rule

A Session Start Brief should create immediate clarity, not another layer of management.

The final principle is:

> Check for danger, confirm the current truth, choose one actionable priority, define the first move and the finish line, name what must be ignored, and let the session begin.
