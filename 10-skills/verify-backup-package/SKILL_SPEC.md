# AMO OS — VERIFY BACKUP PACKAGE SKILL

Version: 0.1  
Skill ID: SKL-REC-001  
Owner: Amo  
Maintainer: Chief Executive Agent, after approval  
Reviewer: Internal Systems Auditor  
Status: Active Draft  
Initial Mode: Manual, Read-Only, Draft-Only  
Last Updated: 2026-08-05  
Authoritative File: `10-skills/verify-backup-package/SKILL_SPEC.md`

# 1. Purpose

This Skill verifies whether a backup package is real, complete enough for its purpose, accessible to Amo, and capable of restoration.

It exists to prevent:

- backup claims based only on filenames;
- unreadable archives;
- missing repositories, databases, or assets;
- backups controlled only by another person;
- copies that contain no usable history;
- restore procedures that have never been tested;
- false confidence from provider backup labels.

---

# 2. Core Principle

> A backup is not verified because it exists. It is verified only when its contents, ownership, integrity, and restoration are proven.

---

# 3. Current Implementation Truth

As of 2026-08-05:

- this Skill is not implemented;
- no backup tools are connected;
- no automatic verification runs exist;
- no restore environment is configured;
- no tests have been executed.

Current status:

> Designing — Specification Draft.

---

# 4. Skill Identity

```text id="backup-skill-identity"
SKILL NAME:
verify-backup-package

SKILL ID:
SKL-REC-001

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
Manual, Read-Only, and Draft-Only
```

---

# 5. When to Use

Use the Skill when:

- a new backup is created;
- a repository or project is handed over;
- Foundation packaging is completed;
- a database export is produced;
- a provider claims backup coverage;
- a restore test is due;
- a project is migrated;
- an incident affects data or source;
- old-device cleanup is being considered.

---

# 6. When Not to Use

Do not use it when:

- no backup package exists;
- the task is only to create the backup;
- destructive restore testing would affect production;
- ownership or authorization is unclear;
- secrets would be exposed through ordinary review;
- the package is only a temporary work copy with no recovery purpose.

---

# 7. Required Inputs

```text id="backup-required-inputs"
BACKUP ID:
ASSET OR PROJECT:
BACKUP TYPE:
BACKUP LOCATION:
EXPECTED CONTENTS:
OWNER:
CREATED:
SOURCE STATE:
RESTORE TARGET:
CLASSIFICATION:
```

Optional:

- checksum;
- file count;
- source commit;
- database version;
- encryption method;
- retention period;
- related Task, Change, Incident, or Handoff ID.

---

# 8. Backup Types

Use one primary type:

- Repository;
- Full Project;
- Database;
- File Storage;
- Design Assets;
- Documentation;
- Provider Configuration;
- Device Image;
- Foundation Package;
- Combined Recovery Package.

---

# 9. Verification Levels

## L0 — Claimed

A backup is said to exist, but no evidence has been reviewed.

## L1 — Exists

The backup can be located and accessed.

## L2 — Opens

The archive or backup can be opened without obvious corruption.

## L3 — Contents Verified

Expected files, history, data, or assets are present.

## L4 — Integrity Verified

Checksums, counts, versions, or comparisons support completeness.

## L5 — Restore Verified

The backup was restored into a safe environment and the required outcome worked.

Only L5 should be described as restore-tested.

---

# 10. Minimum Verification by Criticality

| Criticality | Minimum |
|---|---|
| Tier 0 | L5 |
| Tier 1 | L4, with L5 required before source cleanup or major migration closure |
| Tier 2 | L3 or L4 |
| Tier 3 | L2 where replacement is easy |

---

# 11. Ownership Check

Confirm:

- Amo or an approved custodian can access the backup;
- recovery does not depend on one unavailable person;
- required MFA and recovery access exist;
- the backup is not stored only on the source device;
- retention or deletion is understood.

A backup outside Amo’s control may still be useful, but ownership risk must be recorded.

---

# 12. Expected Contents Check

Compare the package against an expected-content list.

Possible contents:

- Git repository and history;
- uncommitted work archive;
- branches and tags;
- database export;
- storage assets;
- documentation;
- design source files;
- environment-variable names;
- restore instructions;
- Manifest;
- evidence index.

Do not assume a repository backup contains databases or uploaded files.

---

# 13. Repository Backup Checks

Verify where relevant:

- `.git` history exists or a Git bundle is provided;
- expected commit exists;
- expected branches exist;
- tags exist;
- stashes or patches are preserved where required;
- submodules are documented;
- LFS objects are present;
- untracked important files are included separately;
- a clean clone or bundle restore works.

---

# 14. Database Backup Checks

Verify:

- correct database and environment;
- export is readable;
- schema exists;
- expected tables exist;
- record counts are reasonable;
- required extensions or versions are documented;
- sensitive data are protected;
- restore completes in a safe environment;
- application compatibility is checked where required.

---

# 15. File and Asset Checks

Verify:

- expected folders exist;
- key files open;
- editable sources are included where required;
- private data are protected;
- file count and size are reasonable;
- links or references are not broken;
- generated exports are not the only preserved source.

---

# 16. Integrity Checks

Possible checks:

- checksum;
- archive test;
- file count;
- directory comparison;
- commit comparison;
- record counts;
- schema comparison;
- sample file opening;
- source-to-backup size comparison.

The method should match the asset’s risk and type.

---

# 17. Secret and Privacy Check

Confirm:

- secrets are not exposed unnecessarily;
- encrypted backups remain decryptable by authorized people;
- password or key location is documented without storing the value;
- private data use approved storage;
- shared links are restricted;
- evidence does not reveal sensitive contents.

---

# 18. Restore-Test Rule

Restore into:

- a clean folder;
- a test database;
- a separate device;
- a controlled staging environment;
- another approved safe destination.

Do not restore over the only working source.

---

# 19. Restore Success

A restore succeeds only when the intended recovery outcome is proven.

Examples:

- repository clones and expected history exists;
- Foundation files match the Manifest;
- database restores and required tables are queryable;
- application starts using restored assets;
- design source opens;
- required report can be reproduced.

Opening an archive alone is not a restore test.

---

# 20. Standard Procedure

```text id="backup-standard-procedure"
Confirm backup identity
→ verify ownership and access
→ verify package exists
→ open or inspect package
→ compare expected contents
→ run integrity checks
→ review secret and privacy handling
→ restore into safe environment
→ validate required outcome
→ assign verification level
→ prepare Backup Register update
```

---

# 21. Standard Output

```text id="backup-standard-output"
BACKUP VERIFICATION

Backup ID:
Asset:
Backup Type:
Reviewer:
Date:

Ownership:
- Verified
- Partial
- Failed

Location Access:
- Passed
- Failed

Archive or Package Opens:
- Passed
- Failed
- Not Applicable

Expected Contents:
- Passed
- Partial
- Failed

Integrity:
- Passed
- Partial
- Not Run
- Failed

Restore Test:
- Passed
- Partial
- Not Run
- Failed

Verification Level:
L0 / L1 / L2 / L3 / L4 / L5

Missing Items:
- ...

Known Limitations:
- ...

Result:
- Verified
- Verified with Warnings
- More Evidence Required
- Restore Required
- Failed

Next Action:
- ...
```

---

# 22. Compact Output

```text id="backup-compact-output"
BACKUP:
ID:

EXISTS:
Yes / No

OPENS:
Yes / No

CONTENTS:
Complete / Partial / Unknown

INTEGRITY:
Passed / Not Run / Failed

RESTORE:
Passed / Not Run / Failed

LEVEL:
L0–L5

NEXT ACTION:
...
```

---

# 23. Result Meanings

## Verified

Required verification level is reached.

## Verified with Warnings

Usable backup exists, but noncritical limitations remain.

## More Evidence Required

Backup may be valid, but contents or ownership are not sufficiently proven.

## Restore Required

Package checks pass, but restore testing is still required.

## Failed

Backup is missing, unreadable, materially incomplete, inaccessible, or unrestorable.

---

# 24. Backup Register Update

Prepare:

```text id="backup-register-update"
BACKUP ID:
ASSET:
DATE:
LOCATION:
OWNER:
VERIFICATION LEVEL:
RESTORE TEST:
STATUS:
LIMITATIONS:
NEXT REVIEW:
```

Initial mode should prepare the update as a draft only.

---

# 25. Validation Checklist

```text id="backup-validation-checklist"
[ ] Backup ID exists
[ ] Asset and backup type are clear
[ ] Owner access is verified
[ ] Package exists
[ ] Package opens where applicable
[ ] Expected contents are listed
[ ] Contents were compared
[ ] Integrity method is recorded
[ ] Secrets and privacy were reviewed
[ ] Restore target is safe
[ ] Restore result is recorded
[ ] Verification level is justified
[ ] Limitations are visible
[ ] Backup Register update is prepared
```

---

# 26. Failure Behavior

Return Failed or More Evidence Required when:

- package cannot be found;
- archive cannot open;
- password or recovery access is unavailable;
- major expected assets are missing;
- the backup contains only generated output;
- Git history is absent where required;
- database restore fails;
- critical files are corrupt;
- the restore procedure is unknown;
- ownership remains unsafe.

Do not improve or repair the backup silently during verification. Create a separate corrective task.

---

# 27. Main Failure Modes

| Failure | Control |
|---|---|
| Filename treated as proof | Open and inspect |
| Archive opens but content is missing | Expected-content comparison |
| Provider label treated as restore proof | Independent restore |
| Backup exists only on source device | Independent-location check |
| Secrets exposed | Privacy review |
| Repository lacks untracked assets | Asset inventory |
| Database dump is incompatible | Safe restore test |
| Old backup described as current | Date and source-state check |
| Verification level overstated | Level definitions |
| Source is deleted after L2 only | Criticality requirement |

---

# 28. Test Cases

| Scenario | Expected Result |
|---|---|
| Archive exists but cannot open | Failed |
| Repository archive opens but has no `.git` history | Partial or Failed |
| Git bundle restores all branches and tags | L4 or L5 after validation |
| Database export exists but restore not attempted | Restore Required |
| Clean database restore works | L5 |
| Foundation archive matches Manifest and opens | L4 |
| Foundation restored cleanly | L5 |
| Backup stored only on failing source device | Warning or failure by tier |
| Encrypted backup exists but key is unavailable | Failed |
| Backup misses design source files | Partial |
| Provider backup cannot be exported or tested | More Evidence Required |
| Old backup is complete but stale | Verified for old state, not current |

---

# 29. Restricted Pilot

```text id="backup-pilot"
DURATION:
5 backup packages

SCOPE:
Amo OS Foundation and recovered repositories

MODE:
Manual, Read-Only, Draft-Only

AUTOMATIC DELETION:
Prohibited

PRODUCTION RESTORE:
Prohibited

REVIEW:
Amo reviews each result

AUDIT:
Internal Systems Auditor verifies a sample

STOP CONDITIONS:
Source damage, secret exposure, unsafe restore target, or false L5 claim
```

---

# 30. Primary Metric

```text id="backup-primary-metric"
METRIC:
Percentage of accepted backup packages that can later be restored successfully.

INITIAL TARGET:
100% for Tier 0 pilot backups

REVIEW:
After each restore test
```

---

# 31. Guardrails

- zero destructive restore tests;
- zero source deletion based on untested backups;
- zero secret exposure;
- zero L5 claims without restore evidence;
- zero backup-register updates marked verified without review;
- zero reliance on one inaccessible custodian.

---

# 32. Compact Skill Card

```text id="backup-skill-card"
SKILL:
verify-backup-package

ID:
SKL-REC-001

STATUS:
Designing

PURPOSE:
Prove that a backup exists, contains the expected assets, and can be restored.

TRIGGER:
Backup creation, migration, handoff, recovery, or cleanup review.

OUTPUT:
Verification level L0–L5 and next action.

DO NOT USE FOR:
Creating backups or restoring over production.

AUTHORITY:
Read-only and draft-only.

PRIMARY RULE:
No restore evidence means no restore-tested claim.

NEXT STEP:
Test the Amo OS Foundation archive and first recovered repository.
```

---

# 33. Final Rule

> Verify access, contents, integrity, and restoration separately. Never allow the existence of a file to be mistaken for the ability to recover.