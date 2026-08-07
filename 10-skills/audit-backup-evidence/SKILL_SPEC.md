# AMO OS — AUDIT BACKUP EVIDENCE SKILL

Version: 0.1  
Skill ID: SKL-AUDIT-004  
Owner: Amo  
Maintainer: Internal Systems Auditor, after approval  
Reviewer: Amo  
Status: Active Draft  
Initial Mode: Manual, Read-Only, Draft-Only  
Last Updated: 2026-08-05  
Authoritative File: `10-skills/audit-backup-evidence/SKILL_SPEC.md`

# 1. Purpose

This Skill checks whether a backup claim is supported by sufficient evidence.

It verifies claims such as:

- backup exists;
- backup is complete;
- backup is independent;
- backup integrity passed;
- restore test passed;
- backup is safe for migration closure;
- source device may be cleaned.

It does not create or restore the backup itself.

---

# 2. Core Principle

> Accept only the backup status proven by the available evidence.

---

# 3. Current Implementation Truth

As of 2026-08-05:

- this Skill is not implemented;
- no storage or backup tools are connected;
- no automatic audit trigger exists;
- no tests have been executed.

Current status:

> Designing — Specification Draft.

---

# 4. Skill Identity

```text
SKILL NAME:
audit-backup-evidence

SKILL ID:
SKL-AUDIT-004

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

- after `verify-backup-package`;
- before a backup is marked Verified;
- before migration closure;
- before source-device cleanup;
- before repository-recovery closure;
- after a backup failure;
- during Foundation packaging;
- during periodic Tier 0 or Tier 1 backup review.

---

# 6. When Not to Use

Do not use it when:

- no backup claim exists;
- the backup still needs to be created;
- the full restore procedure must be performed;
- evidence access is unauthorized;
- a security incident requires forensic handling first;
- only a low-value temporary copy is being reviewed.

---

# 7. Required Inputs

```text
BACKUP ID:
ASSET:
CRITICALITY:
CLAIMED STATUS:
CLAIMED VERIFICATION LEVEL:
BACKUP LOCATION:
OWNER:
EXPECTED CONTENTS:
VERIFICATION REPORT:
INTEGRITY EVIDENCE:
RESTORE EVIDENCE:
BACKUP REGISTER ENTRY:
KNOWN LIMITATIONS:
```

Optional:

- checksum;
- file inventory;
- source commit;
- database counts;
- Task ID;
- Recovery ID;
- Handoff ID;
- Incident ID.

---

# 8. Supported Claims

- Backup Exists;
- Backup Opens;
- Contents Verified;
- Integrity Verified;
- Restore Verified;
- Independent Copy Exists;
- Owner Access Verified;
- Migration Backup Complete;
- Recovery Backup Complete;
- Safe to Clean Source.

---

# 9. Evidence Hierarchy

Use the strongest available evidence:

1. successful restore result;
2. reproducible integrity verification;
3. verified content comparison;
4. archive inspection;
5. access and existence evidence;
6. provider or operator statement.

A statement alone should not support a high verification level.

---

# 10. Verification-Level Audit

Review whether the claimed level is justified:

| Level | Required Evidence |
|---|---|
| L0 — Claimed | Statement only |
| L1 — Exists | Package located and accessible |
| L2 — Opens | Package opens without obvious corruption |
| L3 — Contents Verified | Expected contents confirmed |
| L4 — Integrity Verified | Checksums, comparisons, counts, or equivalent pass |
| L5 — Restore Verified | Successful safe restore and required outcome validated |

Do not allow L5 without restore evidence.

---

# 11. Criticality Requirement

## Tier 0

Require L5 before:

- declaring full verification;
- deleting the source;
- closing a critical migration.

## Tier 1

Require at least L4, with L5 before source cleanup or final migration closure.

## Tier 2

L3 or L4 may be sufficient.

## Tier 3

L2 may be sufficient when replacement is easy.

---

# 12. Audit Checks

Check:

1. Backup ID exists.
2. Asset is correctly identified.
3. Owner access is proven.
4. Location is independent where required.
5. Expected contents are defined.
6. Verification report matches the package.
7. Integrity method is recorded.
8. Restore evidence is genuine.
9. Limitations are visible.
10. Register status matches evidence.
11. Backup date matches the claimed source state.
12. Source cleanup is not approved too early.

---

# 13. Ownership Evidence

Acceptable evidence may include:

- Amo can access the storage;
- recovery access is controlled;
- MFA and account recovery are available;
- another approved custodian exists where appropriate;
- storage does not depend only on the source device.

A backup may be technically valid but still carry ownership risk.

---

# 14. Content Evidence

Review whether the backup contains the assets it claims to protect.

Examples:

- Git history;
- branches and tags;
- uncommitted-work archive;
- database export;
- uploaded files;
- design sources;
- documentation;
- recovery instructions;
- Manifest.

Missing material content should reduce the supported status.

---

# 15. Integrity Evidence

Possible acceptable evidence:

- checksum match;
- archive test;
- clean Git bundle verification;
- source-to-backup comparison;
- file-count comparison;
- database record counts;
- schema comparison;
- successful sample file opening.

The evidence method must be appropriate for the asset.

---

# 16. Restore Evidence

Restore evidence should show:

- safe destination;
- restore date;
- procedure used;
- result;
- validation performed;
- expected outcome achieved;
- limitations.

Examples:

- repository cloned with expected history;
- Foundation restored and matched the Manifest;
- database restored and queried;
- application opened with restored data.

---

# 17. Independence Check

A backup is not independently protected when:

- it exists only on the source device;
- it exists only in the same failing storage;
- both copies depend on one inaccessible account;
- the archive and source can be lost in the same incident.

Record independence separately from integrity.

---

# 18. Date and Source-State Check

Confirm that the backup protects the state being claimed.

Example:

- an older verified backup may be valid for a previous commit;
- it must not be described as a backup of the latest working state.

Record:

```text
SOURCE STATE:
BACKUP STATE:
MATCH:
Yes / Partial / No
```

---

# 19. Result Types

## Pass

The claimed status and verification level are fully supported.

## Pass with Warnings

The core claim is supported, with noncritical limitations.

## Status Reduction Required

The backup exists, but the claimed verification level is too high.

## More Evidence Required

The claim may be true, but proof is incomplete.

## Fail

Evidence contradicts the backup claim or the backup is unusable.

## Scope Limited

Important evidence was inaccessible.

---

# 20. Status-Reduction Examples

| Claimed | Supported |
|---|---|
| Restore Verified | Integrity Verified |
| Integrity Verified | Contents Verified |
| Contents Verified | Opens |
| Verified Backup | Exists |
| Independent Backup | Same-device Copy |
| Current Backup | Verified Historical Backup |
| Safe to Delete Source | Retain Source |

---

# 21. Standard Procedure

```text
Identify backup claim
→ determine required level by criticality
→ review verification report
→ review ownership and location
→ review expected contents
→ review integrity evidence
→ review restore evidence
→ compare backup date with source state
→ compare Register status with evidence
→ assign strongest truthful status
→ recommend correction or follow-up
```

---

# 22. Standard Output

```text
BACKUP EVIDENCE AUDIT

Backup ID:
Asset:
Criticality:
Audit Date:
Reviewer:

Claimed Status:
Claimed Verification Level:

Evidence Reviewed:
- ...

Ownership:
- Passed
- Partial
- Failed

Independent Location:
- Passed
- Partial
- Failed
- Not Required

Contents Evidence:
- Passed
- Partial
- Failed

Integrity Evidence:
- Passed
- Partial
- Not Run
- Failed

Restore Evidence:
- Passed
- Partial
- Not Run
- Failed

Source-State Match:
- Yes
- Partial
- No

Result:
- Pass
- Pass with Warnings
- Status Reduction Required
- More Evidence Required
- Fail
- Scope Limited

Supported Verification Level:
L0 / L1 / L2 / L3 / L4 / L5

Truthful Backup Status:
...

Required Next Action:
...

Source Cleanup Approved:
Yes / No / Not Reviewed

Finding Required:
Yes / No
```

---

# 23. Compact Output

```text
BACKUP:
...

CLAIMED:
...

SUPPORTED:
...

MISSING EVIDENCE:
...

SOURCE CLEANUP:
Approved / Not Approved / Not Reviewed

NEXT ACTION:
...
```

---

# 24. Finding Rule

Recommend a formal finding when:

- a false backup claim supports source deletion;
- a Tier 0 asset lacks required restore evidence;
- backup ownership is falsely represented;
- evidence was hidden or altered;
- the same invalid backup claim is repeated;
- a migration closed without sufficient protection;
- a critical backup is corrupt or inaccessible.

Minor record mismatches may be corrected without a formal finding.

---

# 25. Validation Checklist

```text
[ ] Backup ID and asset identified
[ ] Criticality confirmed
[ ] Claimed level identified
[ ] Required level determined
[ ] Verification report reviewed
[ ] Ownership evidence reviewed
[ ] Independent location reviewed
[ ] Expected contents reviewed
[ ] Integrity evidence reviewed
[ ] Restore evidence reviewed
[ ] Backup date compared with source state
[ ] Register status checked
[ ] Limitations recorded
[ ] Supported level is not overstated
[ ] Source cleanup decision is explicit
```

---

# 26. Failure Behavior

Do not return Pass when:

- only a filename or screenshot exists;
- the package cannot be accessed;
- expected contents are undefined;
- restore evidence is missing for an L5 claim;
- integrity evidence is incomplete;
- the backup covers an older source state;
- the package is controlled only by an unavailable person;
- source cleanup depends on an unverified backup.

Return the strongest truthful lower status.

---

# 27. Main Failure Modes

| Failure | Control |
|---|---|
| Repeats the full restore process unnecessarily | Reuse verification report |
| Trusts provider label | Require evidence |
| Accepts L5 without restore | Level audit |
| Ignores backup age | Source-state check |
| Ignores ownership | Ownership review |
| Treats same-device copy as independent | Independence check |
| Approves cleanup too early | Criticality rule |
| Reviews summary but not evidence | Evidence hierarchy |
| Hides missing content | Content comparison |
| Overstates assurance with limited access | Scope Limited result |

---

# 28. Test Cases

| Scenario | Expected Result |
|---|---|
| Foundation restore passed and matches Manifest | Pass at L5 |
| Archive exists but no content inventory | L2 or More Evidence Required |
| Database dump opens but restore not run | Status Reduction |
| Backup is stored only on source laptop | Independence warning |
| Repository bundle restores all history | L5 if validation passes |
| Latest changes are missing from backup | Historical backup only |
| Tier 0 source scheduled for deletion with L3 backup | Reject cleanup |
| Backup Register says L5 without restore report | Correction Required |
| Encrypted archive exists but access key is unavailable | Fail |
| Evidence cannot be inspected | Scope Limited |

---

# 29. Restricted Pilot

```text
DURATION:
5 backup evidence audits

SCOPE:
Amo OS Foundation and first recovered repositories

MODE:
Manual, Read-Only, Draft-Only

AUTOMATIC REGISTER CHANGES:
Disabled

SOURCE CLEANUP AUTHORITY:
None

REVIEW:
Amo reviews every conclusion

STOP CONDITIONS:
Unsupported Pass, false L5 status, secret exposure,
or premature cleanup approval
```

---

# 30. Primary Metric

```text
METRIC:
Percentage of backup verification levels correctly classified against
later restore results and Amo review.

INITIAL TARGET:
100% for Tier 0 pilot backups

REVIEW:
After every audit
```

---

# 31. Guardrails

- zero L5 conclusions without restore evidence;
- zero source-cleanup approvals below required level;
- zero secret values included in reports;
- zero automatic Backup Register changes;
- zero same-device copies accepted as independent;
- zero historical backups described as current;
- zero hidden scope limitations.

---

# 32. Compact Skill Card

```text
SKILL:
audit-backup-evidence

ID:
SKL-AUDIT-004

STATUS:
Designing

PURPOSE:
Check whether a backup claim and verification level are supported.

TRIGGER:
Backup verification, migration closure, recovery closure, or cleanup review.

OUTPUT:
Audit result, supported level, and cleanup recommendation.

AUTHORITY:
Read-only and draft-only.

PRIMARY RULE:
No evidence means no higher verification status.

NEXT STEP:
Audit the first Foundation backup verification report.
```

---

# 33. Final Rule

> Reuse the existing verification evidence, test whether it supports the claimed level, reduce every overstated status, and never approve source cleanup unless the required recovery proof exists.