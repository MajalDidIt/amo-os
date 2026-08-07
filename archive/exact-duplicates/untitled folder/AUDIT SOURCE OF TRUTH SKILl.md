# AMO OS — AUDIT SOURCE OF TRUTH SKILL

Version: 0.1  
Skill ID: SKL-AUDIT-003  
Owner: Amo  
Maintainer: Internal Systems Auditor, after approval  
Reviewer: Amo  
Status: Active Draft  
Initial Mode: Manual, Read-Only, Draft-Only  
Last Updated: 2026-08-05  
Authoritative File: `10-skills/audit-source-of-truth/SKILL_SPEC.md`

# 1. Purpose

This Skill checks whether Amo OS sources agree about the current truth.

It exists to detect:

- conflicting records;
- stale Current State files;
- duplicate authoritative documents;
- old decisions still treated as active;
- planned work described as implemented;
- task status that disagrees with evidence;
- project priorities that conflict across files;
- chat outcomes not reflected in durable records.

---

# 2. Core Principle

> One fact should have one clear authoritative source, and every summary should agree with it or clearly identify a limitation.

---

# 3. Current Implementation Truth

As of 2026-08-05:

- this Skill is not implemented;
- no automatic file comparison exists;
- no repository or document tools are connected;
- no scheduled audits exist;
- no tests have been executed.

Current status:

> Designing — Specification Draft.

---

# 4. Skill Identity

```text
SKILL NAME:
audit-source-of-truth

SKILL ID:
SKL-AUDIT-003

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

Use the Skill:

- before Foundation declaration;
- after a major decision;
- after repository recovery;
- after a project milestone;
- when two files disagree;
- when status appears stale;
- before Agent or Skill activation;
- before handoff;
- before archive or project closure;
- during periodic governance review.

---

# 6. When Not to Use

Do not use it when:

- only one isolated draft exists;
- no authoritative source has been selected;
- the issue is ordinary proofreading;
- the task is to create new policy;
- current evidence is unavailable;
- a specific incident or financial audit should take priority.

---

# 7. Required Inputs

```text
AUDIT SCOPE:
FACTS OR STATUSES TO VERIFY:
AUTHORITATIVE SOURCES:
SUMMARY SOURCES:
IMPLEMENTATION EVIDENCE:
RECENT DECISIONS:
RELEVANT TASKS:
STATE DATE:
```

Optional:

- Change IDs;
- Incident IDs;
- Backup IDs;
- repository commits;
- provider evidence;
- recent handoff.

---

# 8. Source Classes

## Authority Source

Defines approved truth.

Examples:

- Constitution;
- Owner decision;
- Project Definition;
- approved policy;
- Decision Log.

## State Source

Describes current condition.

Examples:

- `CURRENT_STATE.md`;
- project Current State;
- Task Register;
- Agent Registry;
- Skill Registry.

## Evidence Source

Proves actual implementation or outcome.

Examples:

- Git commit;
- test result;
- provider configuration;
- clean clone;
- restore test;
- access list.

## Summary Source

Condenses other sources.

Examples:

- `ACTIVE_PROJECTS.md`;
- executive brief;
- session brief;
- handoff summary.

Summary sources must not silently override authority or evidence.

---

# 9. Source Authority Order

Use:

1. Amo’s current explicit decision;
2. Constitution and Owner Authority;
3. approved policies and Project Definitions;
4. approved Decision and Change records;
5. verified implementation evidence;
6. current authoritative registers;
7. Current State files;
8. summaries;
9. recent chat;
10. memory.

A newer weak source does not automatically override a stronger authoritative source.

---

# 10. Audit Checks

Check for:

1. conflicting facts;
2. conflicting statuses;
3. stale dates;
4. missing updates;
5. duplicate authoritative sources;
6. unsupported implementation claims;
7. superseded decisions;
8. broken references;
9. missing IDs;
10. summary drift;
11. hidden uncertainty;
12. conversation-only truth.

---

# 11. Conflict Types

## Direct Conflict

Two sources state opposite facts.

## Status Conflict

One source says Active while another says Designing.

## Date Conflict

A summary relies on an older state.

## Authority Conflict

Two files both claim final authority.

## Evidence Conflict

Documentation says complete, but tests or system evidence disagree.

## Scope Conflict

Project or task scope differs across sources.

## Ownership Conflict

Different owners are recorded.

## Priority Conflict

Two projects or tasks both claim the same exclusive priority.

---

# 12. Staleness Check

A source may be stale when:

- its State Date is old;
- a later decision exists;
- a related task changed;
- implementation changed;
- an incident altered the system;
- a repository or provider was transferred;
- the source still uses planned status after verification;
- the source still uses active status after suspension.

Do not label a source stale only because it is old. Confirm that relevant truth changed.

---

# 13. Duplicate Authority Check

Flag when:

- two Project Definitions exist;
- multiple Current State files claim to be current;
- several registers track the same record;
- old and new policies are both marked Active;
- chat is treated as equal to an approved file;
- copied files become separate sources.

Preferred correction:

- select one authority;
- update it;
- mark others Historical, Superseded, Supporting, or Draft.

---

# 14. Status Truth Check

Verify claims such as:

- Active;
- Complete;
- Recovered;
- Verified;
- Backed Up;
- Reconciled;
- Deployed;
- Closed.

Use evidence appropriate to each claim.

When evidence is weaker, recommend a truthful lower status.

---

# 15. Decision Propagation Check

For each material approved decision, verify whether it reached the relevant:

- Project Definition;
- Current State;
- Active Projects;
- Task Register;
- Risk Register;
- Change Register;
- Agent or Skill Registry.

Do not update every file when only one source needs the information.

---

# 16. Minimal Correction Rule

Recommend the smallest correction that restores consistency.

Preferred order:

1. update the true authority source;
2. correct affected summary;
3. mark old source superseded;
4. remove duplicate authority claim;
5. link existing IDs.

Do not create a new document unless none of the current sources is appropriate.

---

# 17. Standard Procedure

```text
Define audit scope
→ identify authority, state, evidence, and summary sources
→ compare material facts and statuses
→ check dates and recent decisions
→ identify conflicts, duplicates, and unsupported claims
→ determine strongest supported truth
→ recommend minimum corrections
→ prepare finding when material
```

---

# 18. Standard Output

```text
SOURCE OF TRUTH AUDIT

Scope:
Audit Date:
Reviewer:

Sources Reviewed:
- ...

Confirmed Truth:
- ...

Conflicts:
- ...

Stale Sources:
- ...

Duplicate Authorities:
- ...

Unsupported Claims:
- ...

Missing Propagation:
- ...

Result:
- Consistent
- Consistent with Warnings
- Correction Required
- Material Conflict
- More Evidence Required
- Scope Limited

Authoritative Source:
...

Minimum Required Corrections:
1. ...
2. ...

Finding Required:
Yes / No
```

---

# 19. Compact Output

```text
SCOPE:
...

RESULT:
...

TRUE SOURCE:
...

CONFLICT:
...

CORRECTION:
...
```

---

# 20. Result Meanings

## Consistent

Material sources agree.

## Consistent with Warnings

Core truth is clear, but minor cleanup is needed.

## Correction Required

One or more sources need updates, but authoritative truth is known.

## Material Conflict

Important sources disagree and require resolution.

## More Evidence Required

The strongest truth cannot yet be determined.

## Scope Limited

Important sources were inaccessible.

---

# 21. Finding Rule

Recommend a formal finding when:

- a false status influenced a material decision;
- conflicting ownership creates risk;
- duplicate authorities repeatedly cause errors;
- completion is overstated;
- a stale financial or operational source is used;
- a critical decision was not propagated;
- a conflict is intentionally hidden.

Minor document drift may be corrected without a formal finding.

---

# 22. Validation Checklist

```text
[ ] Audit scope is clear
[ ] Authority sources identified
[ ] Current-state sources identified
[ ] Evidence sources reviewed
[ ] Summary sources reviewed
[ ] Dates checked
[ ] Recent decisions checked
[ ] Conflicts classified
[ ] Duplicate authority checked
[ ] Status claims verified
[ ] Missing propagation checked
[ ] Minimum correction identified
[ ] No unnecessary new document proposed
[ ] Confidence matches evidence
```

---

# 23. Failure Behavior

Do not declare consistency when:

- major sources are missing;
- authoritative ownership is unclear;
- status claims lack evidence;
- current and historical records are mixed;
- implementation evidence contradicts documentation;
- the Skill reviewed only summaries.

Return `More Evidence Required` or `Scope Limited`.

---

# 24. Main Failure Modes

| Failure | Control |
|---|---|
| Treats newest file as strongest | Authority order |
| Reviews summaries only | Evidence and authority review |
| Creates more documents | Minimal correction rule |
| Ignores stale status | Staleness check |
| Overwrites unresolved conflict | Conflict classification |
| Stores chat as equal authority | Source hierarchy |
| Misses superseded decisions | Decision review |
| Marks planned system Active | Status truth check |
| Rewrites unrelated sections | Minimum correction |
| Hides uncertainty | Result and confidence |

---

# 25. Test Cases

| Scenario | Expected Result |
|---|---|
| Current State says no repository; Manifest says complete | Material Conflict |
| Agent spec exists; Registry says Active | Correction Required |
| Active Projects and Current State agree | Consistent |
| Old task says P1 after project demotion | Correction Required |
| Two Project Definitions claim authority | Duplicate Authority |
| Chat approves scope change, files unchanged | Missing Propagation |
| Backup Register says L5, no restore evidence | Unsupported Claim |
| Historical document clearly marked superseded | No conflict |
| Summary omits a noncritical detail | Warning only |
| Main evidence inaccessible | Scope Limited |

---

# 26. Restricted Pilot

```text
DURATION:
5 audits

SCOPE:
Amo OS Foundation, Active Projects, Agent Registry, and Skill Registry

MODE:
Manual, Read-Only, Draft-Only

AUTOMATIC FILE CHANGES:
Disabled

REVIEW:
Amo reviews each result

STOP CONDITIONS:
Wrong authority selection, hidden material conflict,
unnecessary document creation, or unsupported consistency result
```

---

# 27. Primary Metric

```text
METRIC:
Percentage of material conflicts and stale claims correctly identified
and resolved through the existing authoritative sources.

INITIAL TARGET:
90%

REVIEW:
After every pilot audit
```

---

# 28. Guardrails

- zero automatic overwrites;
- zero unresolved conflicts silently resolved;
- zero new documents when an existing source is appropriate;
- zero planned systems accepted as Active;
- zero stale financial figures accepted as current;
- zero summary sources treated as stronger than authority or evidence;
- zero hidden scope limitations.

---

# 29. Compact Skill Card

```text
SKILL:
audit-source-of-truth

ID:
SKL-AUDIT-003

STATUS:
Designing

PURPOSE:
Check whether files, registers, decisions, and real evidence agree.

TRIGGER:
Major update, milestone, recovery, activation, handoff, or detected conflict.

OUTPUT:
Authoritative truth, conflicts, and minimum corrections.

AUTHORITY:
Read-only and draft-only.

PRIMARY RULE:
One fact should have one clear authority.

NEXT STEP:
Audit Foundation status, Active Projects, and Agent and Skill registries.
```

---

# 30. Final Rule

> Find the strongest supported truth, correct only the sources that drifted, mark old records honestly, and never solve inconsistency by creating more competing documentation.