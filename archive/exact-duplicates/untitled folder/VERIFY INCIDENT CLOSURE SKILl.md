# AMO OS — VERIFY INCIDENT CLOSURE SKILL

Version: 0.1  
Skill ID: SKL-AUDIT-007  
Owner: Amo  
Maintainer: Internal Systems Auditor, after approval  
Reviewer: Amo  
Status: Active Draft  
Initial Mode: Manual, Read-Only, Draft-Only  
Last Updated: 2026-08-05  
Authoritative File: `10-skills/verify-incident-closure/SKILL_SPEC.md`

# 1. Purpose

This Skill verifies whether an incident is ready to close.

It checks whether:

- active harm has stopped;
- containment worked;
- affected systems recovered;
- evidence was preserved;
- impact is understood;
- important corrective actions exist;
- residual risk is visible;
- the correct authority approved closure.

It does not manage the active incident.

---

# 2. Core Principle

> An incident may close only when the harm is controlled, recovery is verified, remaining risk is accepted, and unfinished work remains visible.

---

# 3. Current Implementation Truth

As of 2026-08-05:

- this Skill is not implemented;
- no incident system is connected;
- no automatic closure review exists;
- no tools are approved;
- no test cases have been executed.

Current status:

> Designing — Specification Draft.

---

# 4. Skill Identity

```text
SKILL NAME:
verify-incident-closure

SKILL ID:
SKL-AUDIT-007

VERSION:
0.1

OWNER:
Amo

MAINTAINER:
Internal Systems Auditor, after approval

REVIEWER:
Amo

STATUS:
Designing

INITIAL MODE:
Manual, Read-Only, and Draft-Only
```

---

# 5. When to Use

Use this Skill:

- before closing a serious incident;
- after recovery is reported complete;
- after a security, privacy, financial, repository, backup, or production incident;
- when an incident has remained open after containment;
- when closure evidence is disputed;
- when an incident is reopened;
- before marking follow-up work complete.

---

# 6. When Not to Use

Do not use it when:

- active harm is continuing;
- containment has not been completed;
- the incident is still being investigated urgently;
- evidence collection could interfere with recovery;
- the issue is only a minor task failure;
- no closure claim has been made.

An active incident should remain under the Incident Response Plan.

---

# 7. Required Inputs

```text
INCIDENT ID:
INCIDENT TITLE:
SEVERITY:
AFFECTED PROJECT OR SYSTEM:
CURRENT STATUS:
INITIAL IMPACT:
CONTAINMENT EVIDENCE:
RECOVERY EVIDENCE:
VALIDATION RESULTS:
ROOT-CAUSE STATUS:
CORRECTIVE ACTIONS:
RESIDUAL RISK:
CLOSURE AUTHORITY:
```

Optional:

- timeline;
- financial impact;
- affected users;
- Backup ID;
- Change ID;
- Risk ID;
- related findings;
- communication record.

---

# 8. Closure Preconditions

Before closure review, confirm:

- the incident has an Incident ID;
- active harm is believed to have stopped;
- containment actions are documented;
- recovery was attempted;
- current system state is known;
- closure criteria are available;
- responsible owners are identified.

If these are missing, return:

> Not Ready for Closure.

---

# 9. Required Closure Checks

Check:

1. Containment;
2. Recovery;
3. Validation;
4. Evidence preservation;
5. Impact assessment;
6. Root-cause understanding;
7. Corrective actions;
8. Residual risk;
9. Source-of-truth updates;
10. Communication;
11. Ownership;
12. Closure approval.

---

# 10. Containment Check

Confirm:

- the harmful action, access, failure, or exposure stopped;
- temporary controls remain effective where needed;
- affected credentials or access were restricted;
- unsafe automation or Agents were paused;
- no known continuation of the incident exists.

Containment is not the same as permanent correction.

---

# 11. Recovery Check

Confirm that affected operations, data, source, or services were restored sufficiently.

Possible evidence:

- system health check;
- clean deployment;
- restored backup;
- verified repository;
- corrected permissions;
- reconciled records;
- recovered user workflow;
- successful provider access.

A system merely being reachable does not always prove full recovery.

---

# 12. Validation Check

Required validation may include:

- tests;
- monitoring;
- clean clone;
- restore test;
- access check;
- financial reconciliation;
- affected-user confirmation;
- regression check;
- log review.

Record results as:

- Passed;
- Partial;
- Failed;
- Not Run;
- Not Applicable.

---

# 13. Evidence Preservation Check

Confirm that relevant evidence was preserved before cleanup.

Examples:

- logs;
- timestamps;
- Git state;
- access records;
- screenshots;
- failed files;
- transaction records;
- provider messages;
- incident timeline;
- affected configuration.

Do not require unnecessary sensitive material in the closure report.

---

# 14. Impact Check

Record:

- systems affected;
- users affected;
- data affected;
- financial effect;
- downtime;
- ownership effect;
- recovery cost;
- unresolved uncertainty.

When impact is unknown, closure may require a limitation or further review.

---

# 15. Root-Cause Check

Root cause may be:

- Confirmed;
- Likely;
- Partial;
- Unknown.

A fully confirmed root cause is desirable but not always required for operational closure.

Closure may still be possible when:

- harm is stopped;
- recovery is stable;
- recurrence risk is controlled;
- investigation remains as a separate task.

Root cause must not be falsely presented as confirmed.

---

# 16. Corrective-Action Check

Confirm:

- immediate corrections are complete;
- longer-term work has Task IDs;
- owners exist;
- priority is appropriate;
- completion conditions exist;
- serious actions are not hidden in notes.

The incident may close with follow-up tasks only when those tasks are separate and the current incident no longer requires active coordination.

---

# 17. Residual-Risk Check

Record remaining risk:

```text
RESIDUAL RISK:
SEVERITY:
WHY IT REMAINS:
COMPENSATING CONTROL:
OWNER:
REVIEW TRIGGER:
ACCEPTANCE AUTHORITY:
```

Material residual risk requires Amo or an approved authority to accept it.

---

# 18. Source Update Check

Verify relevant updates to:

- Incident Register;
- Current State;
- Task Register;
- Risk Register;
- Change Register;
- Backup Register;
- Agent or Skill Registry;
- Project documentation.

Update only sources affected by the incident.

---

# 19. Communication Check

Where relevant, confirm that necessary communication was completed for:

- Amo;
- affected project owners;
- users;
- providers;
- collaborators;
- financial stakeholders.

The Skill does not send communication.

It verifies whether required communication was handled.

---

# 20. Closure Results

## Ready for Closure

All material closure requirements are satisfied.

## Ready for Closure with Follow-Up

The active incident is resolved, but separate tracked corrective work remains.

## More Evidence Required

Closure may be appropriate, but evidence is incomplete.

## Recovery Incomplete

Containment occurred, but full recovery or validation remains.

## Not Ready for Closure

Material incident work remains active.

## Reopen Required

New evidence shows the incident remains active or was closed incorrectly.

## Scope Limited

Important evidence could not be reviewed.

---

# 21. Closure Authority

The Internal Systems Auditor may recommend closure.

It should not be the only closure authority for serious incidents.

Closure may require:

- Amo;
- Incident Commander;
- system owner;
- financial reviewer;
- privacy or security specialist;
- project owner.

The required authority depends on incident impact.

---

# 22. Standard Procedure

```text
Identify incident and closure claim
→ verify containment
→ verify recovery
→ review validation
→ confirm evidence preservation
→ review impact
→ review root-cause status
→ review corrective actions
→ review residual risk
→ confirm source updates
→ confirm required communication
→ determine truthful incident status
→ recommend closure, follow-up, or reopening
```

---

# 23. Standard Output

```text
INCIDENT CLOSURE REVIEW

Incident ID:
Title:
Severity:
Affected Area:
Review Date:
Reviewer:

Containment:
- Passed
- Partial
- Failed

Recovery:
- Passed
- Partial
- Failed
- Not Verified

Validation:
- Passed
- Partial
- Failed
- Not Run

Evidence Preservation:
- Passed
- Partial
- Failed

Impact Assessment:
- Complete
- Partial
- Unknown

Root Cause:
- Confirmed
- Likely
- Partial
- Unknown

Corrective Actions:
- Complete
- Tracked Follow-Up
- Incomplete

Residual Risk:
- Accepted
- Acceptance Required
- Unacceptable
- None Material

Source Updates:
- Complete
- Partial
- Missing

Required Communication:
- Complete
- Partial
- Not Applicable

Result:
- Ready for Closure
- Ready for Closure with Follow-Up
- More Evidence Required
- Recovery Incomplete
- Not Ready for Closure
- Reopen Required
- Scope Limited

Truthful Incident Status:
...

Open Follow-Up Tasks:
- ...

Owner Decision Required:
- ...

Next Action:
...
```

---

# 24. Compact Output

```text
INCIDENT:
...

RESULT:
...

CONTAINMENT:
...

RECOVERY:
...

FOLLOW-UP:
...

SUPPORTED STATUS:
...

NEXT ACTION:
...
```

---

# 25. Incident Status Guidance

| Current Condition | Truthful Status |
|---|---|
| Active harm continues | Active |
| Harm stopped, recovery ongoing | Contained or Recovering |
| Recovery complete, testing pending | Verification Pending |
| Active issue resolved, follow-ups remain | Closed with Follow-Up |
| All closure conditions satisfied | Closed |
| New evidence shows continuing impact | Reopened |

Use the exact statuses defined in the Incident Register where they differ.

---

# 26. Finding Rule

Recommend a formal finding when:

- an incident was closed while harm continued;
- recovery was never tested;
- evidence was deleted prematurely;
- significant impact was hidden;
- failed override was not addressed;
- corrective work has no owner;
- residual risk was accepted without authority;
- the same incident repeatedly recurs;
- closure was used to remove visibility.

---

# 27. Validation Checklist

```text
[ ] Incident ID and severity confirmed
[ ] Active harm checked
[ ] Containment evidence reviewed
[ ] Recovery evidence reviewed
[ ] Validation results reviewed
[ ] Evidence preservation confirmed
[ ] Impact documented
[ ] Root-cause status labeled honestly
[ ] Immediate corrective actions complete
[ ] Follow-up tasks have IDs and owners
[ ] Residual risk reviewed
[ ] Required risk acceptance exists
[ ] Source updates checked
[ ] Required communication checked
[ ] Closure authority identified
[ ] Truthful status recommended
```

---

# 28. Failure Behavior

Do not recommend closure when:

- harm continues;
- containment is unverified;
- recovery failed;
- critical validation was not run;
- material evidence is unavailable;
- major impact remains unknown;
- urgent corrective action lacks an owner;
- residual risk is unacceptable;
- closure approval is missing;
- source records materially conflict.

Return the strongest truthful open status.

---

# 29. Main Failure Modes

| Failure | Control |
|---|---|
| Treats containment as closure | Separate recovery check |
| Requires perfect root cause for every closure | Risk-based root-cause rule |
| Hides unfinished work | Separate follow-up tasks |
| Accepts “system is online” as recovery | Validation requirement |
| Ignores residual risk | Risk-acceptance check |
| Allows Auditor to self-close | Closure-authority rule |
| Repeats the full incident process | Review closure evidence only |
| Requires unnecessary sensitive evidence | Minimum-necessary rule |
| Closes because time passed | Evidence-based status |
| Leaves registers stale | Source-update check |

---

# 30. Test Cases

| Scenario | Expected Result |
|---|---|
| Outage fixed and tests pass | Ready for Closure |
| Harm stopped but restore test not run | Verification Pending |
| Incident closed with active data exposure | Reopen Required |
| Root cause uncertain but recurrence is controlled | Closure may be allowed with follow-up |
| Follow-up security task has no owner | Not Ready |
| Backup restored and source verified | Recovery Passed |
| Financial difference remains unexplained | Recovery Incomplete |
| Evidence was deleted before review | Finding required |
| Minor cleanup task remains separately tracked | Closure with Follow-Up |
| Critical residual risk lacks Amo approval | Not Ready |
| Required sources are inaccessible | Scope Limited |

---

# 31. Restricted Pilot

```text
DURATION:
5 incident-closure reviews

SCOPE:
Foundation preservation, repository recovery, backup failure,
and Agent-authority test incidents

MODE:
Manual, Read-Only, Draft-Only

AUTOMATIC CLOSURE:
Disabled

AUTOMATIC REGISTER WRITES:
Disabled

REVIEW:
Amo reviews each result

STOP CONDITIONS:
Premature closure recommendation, hidden residual risk,
unauthorized evidence access, or unsupported recovery claim
```

---

# 32. Primary Metric

```text
METRIC:
Percentage of closure recommendations confirmed as correct by later
evidence and Amo review.

INITIAL TARGET:
100% for critical pilot incidents

REVIEW:
After every closure review
```

---

# 33. Guardrails

- zero closures while active harm continues;
- zero closure approvals without recovery evidence;
- zero hidden residual risks;
- zero untracked serious follow-up actions;
- zero Auditor-only closure of serious incidents;
- zero automatic status changes;
- zero unnecessary sensitive evidence in reports;
- zero failed overrides ignored during closure.

---

# 34. Compact Skill Card

```text
SKILL:
verify-incident-closure

ID:
SKL-AUDIT-007

STATUS:
Designing

PURPOSE:
Verify that an incident is contained, recovered, validated, documented,
and safe to close.

TRIGGER:
A material incident is proposed for closure.

OUTPUT:
Closure recommendation, truthful status, and remaining actions.

AUTHORITY:
Read-only and draft-only.

PRIMARY RULE:
Containment alone is not closure.

NEXT STEP:
Test against Foundation, repository, backup, and Agent-control incidents.
```

---

# 35. Final Rule

> Close the incident only when active harm has stopped, recovery is proven, remaining risk is visible and accepted, and every unfinished obligation survives as a tracked task.