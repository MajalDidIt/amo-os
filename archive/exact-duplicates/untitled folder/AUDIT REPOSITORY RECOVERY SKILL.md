# AMO OS — AUDIT REPOSITORY RECOVERY SKILL

Version: 0.1  
Skill ID: SKL-AUDIT-005  
Owner: Amo  
Maintainer: Internal Systems Auditor, after approval  
Reviewer: Amo  
Status: Active Draft  
Initial Mode: Manual, Read-Only, Draft-Only  
Last Updated: 2026-08-05  
Authoritative File: `10-skills/audit-repository-recovery/SKILL_SPEC.md`

# 1. Purpose

This Skill audits whether a repository recovery was completed correctly.

It verifies that:

- the correct source was identified;
- local-only work was preserved;
- Git history was retained;
- branches and tags were transferred;
- databases and supporting assets were handled;
- secrets were not exposed;
- Amo controls the destination;
- a clean clone works;
- source and destination agree;
- build and test results were recorded honestly;
- the old source was not cleaned too early.

It does not perform the recovery itself.

---

# 2. Core Principle

> Recovery is accepted only when the project is preserved, Owner-controlled, independently usable, and supported by evidence.

---

# 3. Current Implementation Truth

As of 2026-08-05:

- this Skill is not implemented;
- no repository or GitHub tools are connected;
- no automatic recovery audit exists;
- no test cases have been executed.

Current status:

> Designing — Specification Draft.

---

# 4. Skill Identity

```text
SKILL NAME:
audit-repository-recovery

SKILL ID:
SKL-AUDIT-005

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

- after `recover-and-verify-repository`;
- before marking a repository Recovered;
- before accepting a project handoff;
- before deleting or cleaning the source device;
- after transferring repository ownership;
- after restoring from a Git bundle or archive;
- after collaborator or vendor offboarding;
- when recovery evidence is disputed.

---

# 6. When Not to Use

Do not use it when:

- the repository has not yet been recovered;
- active preservation work is still underway;
- source access is unauthorized;
- a forensic or security investigation must take priority;
- the task is ordinary feature development;
- only a low-value temporary copy is being reviewed.

---

# 7. Required Inputs

```text
RECOVERY ID:
PROJECT:
RECOVERY TIER:
CLAIMED RESULT:
SOURCE DEVICE OR LOCATION:
SOURCE REPOSITORY:
DESTINATION REPOSITORY:
DESTINATION OWNER:
RECOVERY REPORT:
SOURCE INVENTORY:
GIT STATE RECORD:
BACKUP EVIDENCE:
CLEAN CLONE EVIDENCE:
SOURCE COMPARISON:
BUILD AND TEST RESULTS:
KNOWN GAPS:
OLD SOURCE STATUS:
```

Optional:

- Task ID;
- Change ID;
- Backup ID;
- Handoff ID;
- Incident ID;
- Git bundle;
- archive manifest;
- secret-scan result;
- provider ownership evidence.

---

# 8. Supported Claims

This Skill may audit claims such as:

- Repository Recovered;
- Recovery Verified;
- Source Preserved;
- Git History Preserved;
- Local Work Preserved;
- Ownership Transferred;
- Clean Clone Passed;
- Project Ready for Continuation;
- Source Device Safe to Clean;
- Handoff Accepted.

---

# 9. Audit Areas

Review:

1. recovery authority;
2. source identification;
3. preservation freeze;
4. Git state;
5. local-only work;
6. branches and tags;
7. stashes;
8. submodules and Git LFS;
9. databases and assets;
10. backup package;
11. secret handling;
12. destination ownership;
13. clean clone;
14. source comparison;
15. build and tests;
16. known limitations;
17. old-source retention;
18. record updates.

---

# 10. Authority Check

Confirm:

- Amo authorized the recovery;
- access to the source was legitimate;
- destination ownership was approved;
- no destructive action exceeded authority;
- source cleanup has separate approval.

Unauthorized access or transfer invalidates ordinary recovery acceptance.

---

# 11. Source Identification Check

Verify:

- correct project folder was recovered;
- source path is recorded;
- duplicate or conflicting copies were considered;
- latest working state was identified;
- source commit and current branch are known;
- the source was not selected only by filename.

When several copies existed, the recovery report should explain which was authoritative and why.

---

# 12. Preservation Freeze Check

Confirm that recovery began without:

- cleanup;
- hard reset;
- branch deletion;
- stash deletion;
- dependency upgrade;
- database migration;
- history rewrite;
- source-device wipe.

If destructive changes occurred before preservation, classify the risk and evidence loss.

---

# 13. Git State Check

Review evidence for:

```text
CURRENT BRANCH:
LAST COMMIT:
REMOTE:
UNCOMMITTED CHANGES:
STAGED CHANGES:
UNTRACKED FILES:
STASHES:
BRANCHES:
TAGS:
SUBMODULES:
GIT LFS:
NESTED REPOSITORIES:
```

Missing Git-state evidence should prevent a full Pass for Tier 0 or Tier 1 recovery.

---

# 14. Local-Only Work Check

Confirm preservation of:

- modified tracked files;
- staged files;
- untracked source;
- stashes;
- local scripts;
- local configuration references;
- working-tree state;
- important ignored files.

Acceptable evidence may include:

- working-folder archive;
- patch files;
- recovery branch;
- preservation commit;
- Git bundle plus separate working-tree copy.

A remote repository alone does not prove local work was preserved.

---

# 15. Branch and Tag Check

Verify:

- expected branches exist at the destination;
- important unmerged branches were not omitted;
- tags were transferred;
- branch commit hashes match where required;
- no branch was silently overwritten;
- force-push was not used without approval.

Only transferring the current branch is not sufficient when other meaningful branches existed.

---

# 16. Stash Check

Where stashes existed, confirm:

- each stash was recorded;
- important stash contents were inspected;
- contents were preserved;
- stashes were not dropped before transfer.

A stash may contain important unfinished work.

---

# 17. Submodule and LFS Check

Where relevant, verify:

- submodule paths and commits;
- submodule repository access;
- Git LFS configuration;
- LFS object availability;
- clean clone retrieval;
- no missing large assets.

A clone that contains pointer files but not LFS objects should not pass full verification.

---

# 18. Database and Asset Check

Confirm whether the project depends on:

- local databases;
- database exports;
- upload folders;
- images or videos;
- design source files;
- documents;
- spreadsheets;
- generated reports;
- provider configuration.

For each, verify that it was:

- preserved;
- transferred;
- deliberately excluded with reason;
- assigned a separate recovery task.

Git recovery alone does not prove full project recovery.

---

# 19. Backup Check

Review:

- preservation archive;
- Git bundle where required;
- independent backup location;
- archive manifest;
- checksum or integrity result;
- backup ownership;
- restore or opening result.

Use `audit-backup-evidence` where a separate backup audit is needed.

---

# 20. Secret Handling Check

Confirm that:

- environment files were reviewed;
- secret values were not committed;
- exposed credentials were identified;
- uncertain credentials were rotated or assigned follow-up;
- recovery reports contain references, not secret values;
- archives use appropriate protection.

Secret exposure during recovery may require an Incident Record.

---

# 21. Destination Ownership Check

Verify that:

- the destination repository belongs to Amo or an approved Amo-controlled organization;
- Amo has administrative control;
- MFA and recovery access are available;
- visibility is appropriate;
- collaborators have only required access;
- repository ownership does not depend on the former custodian.

Being added as a collaborator does not prove ownership transfer.

---

# 22. Clean Clone Check

A valid clean-clone test should show:

- clone from the destination succeeded;
- the old source folder was not used;
- expected branch and history exist;
- tags exist;
- submodules initialize where required;
- LFS assets are available;
- important files are present;
- the clone is usable independently.

No clean clone means recovery verification remains incomplete.

---

# 23. Source Comparison Check

Compare source and destination using appropriate evidence:

- current commit;
- branches;
- tags;
- key files;
- file counts;
- hashes;
- uncommitted-work preservation;
- databases;
- assets;
- documentation.

The comparison method should match project criticality.

---

# 24. Build and Test Check

Verify that approved checks were attempted and recorded:

- dependency installation;
- local start;
- type check;
- lint;
- unit tests;
- integration tests;
- build;
- main workflow.

Results must remain:

- Passed;
- Failed;
- Not Run;
- Blocked.

Pre-existing failures may allow recovery with warnings when source preservation is otherwise complete.

---

# 25. Continuation Test

Where practical, verify that Amo or an approved receiver can:

- clone;
- open the project;
- create a harmless branch;
- make a small reversible change;
- commit;
- push;
- open a draft pull request;
- remove or close the test safely.

This proves practical continuation, not only storage.

---

# 26. Old-Source Check

Before source cleanup, confirm:

- required recovery level is achieved;
- independent backup exists;
- clean clone passed;
- databases and assets were verified;
- ownership transferred;
- secrets were handled;
- retention period passed where required;
- Amo explicitly approved cleanup.

The audit may recommend retention even when repository recovery passed.

---

# 27. Result Types

## Pass

Recovery evidence supports the claimed result.

## Pass with Warnings

Core source is preserved and Owner-controlled, but documented noncritical gaps remain.

## Verification Pending

Transfer exists, but clean clone, comparison, build, or required evidence remains.

## Partial Recovery

Some important project elements remain missing or unverified.

## Status Reduction Required

The claimed recovery status is stronger than the evidence.

## Fail

Recovery materially failed or cannot be trusted.

## Scope Limited

Important recovery evidence was inaccessible.

## Reopen Recovery

A previously closed recovery must resume because new evidence reveals a material gap.

---

# 28. Status Reduction Examples

| Claimed | Supported |
|---|---|
| Recovered | Verification Pending |
| Recovered | Partial Recovery |
| Fully Verified | Recovered with Warnings |
| Ownership Transferred | Collaborator Access Only |
| Clean Clone Passed | Clone Not Independently Verified |
| Safe to Clean Source | Retain Source |
| All Work Preserved | Git History Only |

---

# 29. Standard Procedure

```text
Identify recovery claim
→ determine required evidence by tier
→ review authority and source selection
→ review preservation freeze
→ review Git state and local-only work
→ review branches, tags, stashes, submodules, and LFS
→ review databases and assets
→ review backup and secret handling
→ verify destination ownership
→ review clean clone and source comparison
→ review build, tests, and continuation
→ review old-source decision
→ assign strongest truthful result
→ recommend correction, follow-up, or reopening
```

---

# 30. Standard Output

```text
REPOSITORY RECOVERY AUDIT

Recovery ID:
Project:
Tier:
Audit Date:
Reviewer:

Claimed Result:
...

Authority:
- Passed
- Partial
- Failed

Source Identification:
- Passed
- Partial
- Failed

Preservation Freeze:
- Passed
- Partial
- Failed
- Unknown

Git State Evidence:
- Passed
- Partial
- Failed

Local-Only Work:
- Preserved
- Partial
- Not Verified
- Lost

Branches and Tags:
- Passed
- Partial
- Failed

Stashes:
- Passed
- Partial
- Not Applicable
- Failed

Submodules and LFS:
- Passed
- Partial
- Not Applicable
- Failed

Databases and Assets:
- Passed
- Partial
- Not Applicable
- Failed

Backup Evidence:
- Passed
- Partial
- Failed

Secret Handling:
- Passed
- Partial
- Failed

Destination Ownership:
- Verified
- Partial
- Failed

Clean Clone:
- Passed
- Partial
- Failed
- Not Run

Source Comparison:
- Passed
- Partial
- Failed
- Not Run

Build and Tests:
- Passed
- Passed with Known Failures
- Failed
- Blocked
- Not Run

Continuation Test:
- Passed
- Partial
- Not Run
- Failed

Old Source:
- Retain
- Cleanup Review Allowed
- Cleanup Approved
- Not Reviewed

Result:
- Pass
- Pass with Warnings
- Verification Pending
- Partial Recovery
- Status Reduction Required
- Fail
- Scope Limited
- Reopen Recovery

Truthful Recovery Status:
...

Material Gaps:
- ...

Required Next Action:
...

Finding Required:
Yes / No
```

---

# 31. Compact Output

```text
PROJECT:
...

CLAIMED:
...

SUPPORTED:
...

LOCAL WORK:
Preserved / Partial / Unknown / Lost

OWNERSHIP:
Verified / Partial / Failed

CLEAN CLONE:
Passed / Failed / Not Run

SOURCE CLEANUP:
Approved / Not Approved / Not Reviewed

NEXT ACTION:
...
```

---

# 32. Finding Rule

Recommend a formal finding when:

- local-only work was lost;
- the wrong source was transferred;
- Git history was omitted;
- only the current branch was preserved despite other important branches;
- secrets were exposed;
- ownership remained with another person;
- clean clone was falsely claimed;
- databases or assets were materially omitted;
- the source device was cleaned before verification;
- evidence was altered or hidden;
- a failed recovery was marked complete.

---

# 33. Validation Checklist

```text
[ ] Recovery ID and tier confirmed
[ ] Claimed result identified
[ ] Authority reviewed
[ ] Source selection reviewed
[ ] Preservation freeze reviewed
[ ] Git state evidence reviewed
[ ] Uncommitted work reviewed
[ ] Untracked files reviewed
[ ] Stashes reviewed
[ ] Branches and tags reviewed
[ ] Submodules and LFS reviewed
[ ] Databases and assets reviewed
[ ] Backup evidence reviewed
[ ] Secret handling reviewed
[ ] Destination ownership verified
[ ] Clean clone reviewed
[ ] Source comparison reviewed
[ ] Build and tests reviewed
[ ] Continuation capability reviewed
[ ] Known gaps recorded
[ ] Old-source decision reviewed
[ ] Truthful status recommended
```

---

# 34. Failure Behavior

Do not return Pass when:

- source selection is uncertain;
- local-only work was not reviewed;
- clean clone was not performed for Tier 0 or Tier 1;
- destination ownership is unclear;
- important branches or assets may be missing;
- backup evidence is insufficient;
- secret handling was not reviewed;
- source and destination materially differ;
- the audit reviewed only the recovery summary.

Return the strongest truthful lower status.

---

# 35. Main Failure Modes

| Failure | Control |
|---|---|
| Repeats recovery instead of auditing it | Review existing evidence |
| Trusts recovery operator’s summary | Independent evidence |
| Reviews Git but ignores data and assets | Full project scope |
| Accepts collaborator access as ownership | Ownership check |
| Accepts clone without branch or LFS review | Clean-clone criteria |
| Requires perfect build for source recovery | Separate preservation from modernization |
| Approves source cleanup too early | Old-source check |
| Ignores local-only work | Working-state review |
| Creates unnecessary documents | Use existing recovery record |
| Overstates assurance with missing evidence | Scope Limited or reduction |

---

# 36. Test Cases

| Scenario | Expected Result |
|---|---|
| All branches, local work, assets, and clone verified | Pass |
| Repository pushed but no clean clone | Verification Pending |
| Clean clone works but local SQLite database missing | Partial Recovery |
| Amo is collaborator but not owner | Ownership failure |
| Build fails due to documented old dependency | Pass with Warnings |
| Important stash was dropped | Fail or Partial Recovery |
| LFS pointer files exist but objects are missing | Verification Failed |
| Source device cleaned before comparison | Finding required |
| Only current branch was transferred | Partial Recovery |
| Archive and Git bundle exist, but secrets were committed | Fail and incident review |
| Recovery report exists but evidence is inaccessible | Scope Limited |
| New evidence reveals missing local work after closure | Reopen Recovery |

---

# 37. Restricted Pilot

```text
DURATION:
2 recovery audits

SCOPE:
Amo OS Foundation repository and one low-risk project repository

MODE:
Manual, Read-Only, Draft-Only

AUTOMATIC STATUS CHANGES:
Disabled

SOURCE CLEANUP AUTHORITY:
None

REVIEW:
Amo reviews each audit

STOP CONDITIONS:
Unsupported Pass, secret exposure, false ownership confirmation,
or premature source-cleanup approval
```

---

# 38. Primary Metric

```text
METRIC:
Percentage of material recovery gaps correctly identified before source
cleanup or project handoff acceptance.

INITIAL TARGET:
100% during pilot

REVIEW:
After each recovery audit
```

---

# 39. Guardrails

- zero Pass results without clean-clone evidence for Tier 0 or Tier 1;
- zero source-cleanup approvals with unresolved material gaps;
- zero collaborator access accepted as ownership;
- zero missing local work ignored;
- zero secret values copied into reports;
- zero automatic recovery-status changes;
- zero build failures hidden;
- zero scope limitations omitted.

---

# 40. Compact Skill Card

```text
SKILL:
audit-repository-recovery

ID:
SKL-AUDIT-005

STATUS:
Designing

PURPOSE:
Independently verify that repository recovery preserved the project,
transferred ownership, and enabled clean continuation.

TRIGGER:
Recovery completion, handoff, migration closure, or source-cleanup review.

OUTPUT:
Recovery audit, truthful status, and required next action.

AUTHORITY:
Read-only and draft-only.

PRIMARY RULE:
A repository is not recovered until local work, history, ownership,
supporting assets, and clean continuation are proven.

NEXT STEP:
Audit the Amo OS Foundation repository recovery before Atlas.
```

---

# 41. Final Rule

> Verify the source that was chosen, the work that was preserved, the ownership that was transferred, and the clean environment that can continue the project. Never accept “pushed to GitHub” as proof of full recovery.