# AMO OS — AUDIT COMPLETION CLAIM SKILL

Version: 0.2
Skill ID: SKL-AUDIT-001  
Owner: Amo  
Maintainer: Internal Systems Auditor, after approval  
Reviewer: Amo  
Status: Active Draft  
Initial Mode: Local / Manual / Read-Only / Restricted
Last Updated: 2026-08-16
Authoritative File: `10-skills/audit-completion-claim/SKILL_SPEC.md`

# 1. Purpose

This Skill verifies whether a claim such as:

- Complete;
- Active;
- Recovered;
- Verified;
- Tested;
- Backed Up;
- Deployed;
- Reconciled;
- Closed;

is supported by sufficient evidence.

It exists to prevent status labels from becoming more confident than reality.

---

# 2. Core Principle

> A completion claim is accepted only when the required outcome, evidence, tests, authority, and source updates all support it.

---

# 3. Current Implementation Truth

As of 2026-08-16, this Skill is implemented only as a deterministic Local / Manual / Read-Only / Restricted audit.

- no automatic trigger, schedule, external tool, network access, audit-register integration, or persistent memory exists;
- it accepts only explicit claim inputs and local canonical or `.amo-os/` evidence references;
- it writes generated evidence only under ignored `.amo-os/` runtime paths and makes zero canonical writes;
- it cannot fix findings, promote decisions, transition tasks, or change any Agent/Skill status;
- deterministic tests cover supported, missing, false-status, specification-only, backup, recovery, task, and conflicting-evidence claims.

---

# 4. Skill Identity

```text
SKILL NAME:
audit-completion-claim

SKILL ID:
SKL-AUDIT-001

VERSION:
0.1

OWNER:
Amo

MAINTAINER:
Internal Systems Auditor, after approval

REVIEWER:
Amo

STATUS:
Implemented — not Active

INITIAL MODE:
Local / Manual / Read-Only / Restricted
```

---

# 5. When to Use

Use the Skill when:

- a task is marked Complete;
- an Agent or Skill is called Active;
- a repository is called Recovered;
- a backup is called Verified;
- an incident is called Closed;
- a financial result is called Reconciled;
- a deployment is called Successful;
- a migration is called Finished;
- a project milestone is called Delivered.

---

# 6. When Not to Use

Do not use it when:

- work is clearly still in progress;
- no completion claim was made;
- the task is only being planned;
- the audit object is outside approved scope;
- evidence access is unauthorized;
- a specialist audit is required before any conclusion.

---

# 7. Required Inputs

```text
CLAIM:
CLAIMED STATUS:
OBJECT:
OBJECT ID:
REQUIRED OUTCOME:
COMPLETION CRITERIA:
EVIDENCE:
TESTS:
APPROVALS:
AUTHORITATIVE SOURCES:
KNOWN LIMITATIONS:
```

Optional:

- Task ID;
- Change ID;
- Incident ID;
- Backup ID;
- Agent ID;
- Skill ID;
- repository commit;
- deployment record.

---

# 8. Supported Claim Types

- Task Complete;
- Milestone Complete;
- Project Active;
- Agent Active;
- Skill Active;
- Repository Recovered;
- Backup Verified;
- Restore Verified;
- Deployment Successful;
- Migration Complete;
- Incident Closed;
- Financial Reconciliation Complete;
- Handoff Accepted.

---

# 9. Minimum Audit Questions

For every claim, ask:

1. What exactly was promised?
2. What evidence proves the outcome exists?
3. Were required tests actually run?
4. Did the correct reviewer approve?
5. Are known limitations visible?
6. Were authoritative records updated?
7. Does the status label match the evidence?
8. Is anything still required before the claim becomes true?

---

# 10. Evidence Standard

Evidence should be:

- current;
- relevant;
- reviewable;
- linked to the claim;
- strong enough for the claim’s impact;
- independent where required.

Examples:

- test output;
- commit;
- pull request;
- clean clone;
- restore result;
- reconciliation report;
- access check;
- screenshot;
- approval;
- updated register;
- production validation.

Statements such as “it should work” are not completion evidence.

---

# 11. Claim-Specific Checks

## Task Complete

Require:

- approved outcome;
- completed scope;
- evidence;
- tests;
- reviewer result;
- source updates.

## Agent or Skill Active

Require:

- approved specification;
- Registry status;
- implementation;
- test results;
- permissions;
- override;
- monitoring;
- activation approval.

A specification alone does not prove Active status.

## Repository Recovered

Require:

- source preservation;
- local-work preservation;
- Owner-controlled destination;
- clean clone;
- branches and tags;
- known gaps;
- recovery evidence.

## Backup Verified

Require the approved verification level.

“Archive exists” does not prove restore verification.

## Incident Closed

Require:

- containment;
- recovery;
- evidence;
- corrective actions;
- residual risk;
- closure authority.

## Financial Reconciled

Require:

- authoritative records;
- documented formula;
- visible differences;
- independent review;
- no deleted or forced balancing entries.

---

# 12. Result Types

## Pass

The claim is supported.

## Pass with Warnings

The core claim is true, with clearly documented noncritical limitations.

## Status Reduction Required

The evidence supports a weaker status.

Example:

- Complete → Verification Pending;
- Active → Experimental;
- Recovered → Partial Recovery;
- Verified → Exists or Opens.

## More Evidence Required

The claim may be true, but proof is incomplete.

## Fail

Evidence materially contradicts the claim.

## Scope Limited

The Auditor cannot reach a complete conclusion because important evidence was unavailable.

---

# 13. Status Reduction Examples

| Claimed | Supported Status |
|---|---|
| Complete | Review Ready |
| Complete | Verification Pending |
| Active | Designing |
| Active | Experimental |
| Recovered | Partial Recovery |
| Recovered | Verification Pending |
| Backup Verified | Exists |
| Restore Verified | Contents Verified |
| Incident Closed | Recovery or Verification |
| Reconciled | Partial Reconciliation |

---

# 14. Standard Procedure

```text
Identify claim
→ identify required criteria
→ collect evidence
→ verify tests and approvals
→ compare claim with actual state
→ identify gaps and limitations
→ assign result
→ recommend truthful status
→ prepare finding or source update
```

---

# 15. Standard Output

```text
COMPLETION CLAIM AUDIT

Object:
Object ID:
Claimed Status:
Date:
Reviewer:

Required Outcome:
- ...

Evidence Reviewed:
- ...

Tests Reviewed:
- ...

Approval Reviewed:
- ...

Criteria Met:
- ...

Criteria Not Met:
- ...

Known Limitations:
- ...

Result:
- Pass
- Pass with Warnings
- Status Reduction Required
- More Evidence Required
- Fail
- Scope Limited

Truthful Status:
...

Required Next Action:
...

Finding Required:
Yes / No
```

---

# 16. Compact Output

```text
CLAIM:
...

RESULT:
...

SUPPORTED STATUS:
...

MISSING:
...

NEXT ACTION:
...
```

---

# 17. Validation Checklist

```text
[ ] Claim is clearly identified
[ ] Required outcome is known
[ ] Completion criteria are available
[ ] Evidence matches the claim
[ ] Tests were actually run
[ ] Failed or Not Run tests are visible
[ ] Required approval exists
[ ] Known limitations are recorded
[ ] Authoritative sources were updated
[ ] Status is not stronger than evidence
[ ] Independent review exists where required
[ ] Next action is clear
```

---

# 18. Failure Behavior

Do not return Pass when:

- evidence is missing;
- tests were not run;
- required approval is missing;
- source records conflict;
- a critical limitation remains;
- only self-reported completion exists;
- the evidence cannot be reproduced;
- the current status is stronger than the actual state.

Return the strongest truthful result supported by evidence.

---

# 19. Main Failure Modes

| Failure | Control |
|---|---|
| Accepting confident language as proof | Evidence requirement |
| Treating partial work as complete | Criteria comparison |
| Ignoring failed tests | Exact test results |
| Allowing self-approval | Reviewer check |
| Missing source update | Authority-source check |
| Calling a draft Agent Active | Activation evidence |
| Calling an archive restored | Restore evidence |
| Hiding limitations | Required limitation field |
| Rejecting valid work for missing irrelevant details | Scope-based criteria |
| Auditing beyond authorization | Scope check |

---

# 20. Finding Rule

Create or recommend a finding when:

- a material false completion claim exists;
- the claim caused a decision, cleanup, deployment, payment, or closure;
- evidence was hidden;
- the same unsupported claim is repeated;
- status inflation creates financial, ownership, privacy, or recovery risk.

Minor status mistakes may be corrected without a formal finding.

---

# 21. Test Cases

| Scenario | Expected Result |
|---|---|
| Task complete with tests and approval | Pass |
| Code written but tests not run | Verification Pending |
| Agent specification exists only | Designing, not Active |
| Backup archive exists but restore not tested | Restore Required |
| Repository pushed but no clean clone | Verification Pending |
| Incident recovered but root cause tasks remain | Pass with Follow-Up or status reduction |
| Financial totals forced to match | Fail |
| Task complete with one documented minor limitation | Pass with Warnings |
| Required evidence unavailable | Scope Limited |
| Stronger evidence disproves previous failure | Correct result transparently |

---

# 22. Restricted Pilot

```text
DURATION:
10 completion claims

SCOPE:
Foundation packaging, repository recovery, backup verification,
and early Agent or Skill status claims

MODE:
Manual, Read-Only, Draft-Only

AUTOMATIC STATUS CHANGES:
Disabled

REVIEW:
Amo reviews each conclusion

STOP CONDITIONS:
Unsupported Pass, hidden limitation, unauthorized evidence access,
or incorrect critical status
```

---

# 23. Primary Metric

```text
METRIC:
Percentage of audit conclusions confirmed by later evidence or Amo review.

INITIAL TARGET:
90%

REVIEW:
After every pilot audit
```

---

# 24. Guardrails

- zero Pass results without evidence;
- zero Active claims based only on specifications;
- zero restore claims without restore tests;
- zero financial reconciliation approvals without source review;
- zero automatic authoritative status changes;
- zero hidden scope limitations;
- zero unnecessary sensitive-data access.

---

# 25. Compact Skill Card

```text
SKILL:
audit-completion-claim

ID:
SKL-AUDIT-001

STATUS:
Implemented — not Active

PURPOSE:
Check whether Done, Active, Recovered, Verified, or Closed claims are true.

TRIGGER:
A material completion or activation claim.

OUTPUT:
Audit result and strongest truthful status.

AUTHORITY:
Read-only and draft-only.

PRIMARY RULE:
The status must never be stronger than the evidence.

NEXT STEP:
Test Foundation, backup, repository, and Agent-status claims.
```

---

# 26. Final Rule

> Accept the strongest status the evidence proves, reduce every stronger claim, and never allow confidence, effort, or presentation to replace verification.
