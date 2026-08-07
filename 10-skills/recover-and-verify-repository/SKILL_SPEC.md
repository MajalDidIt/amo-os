# AMO OS — RECOVER AND VERIFY REPOSITORY SKILL

Version: 0.1  
Skill ID: SKL-REC-002  
Owner: Amo  
Maintainer: Chief Executive Agent, after approval  
Reviewer: Internal Systems Auditor  
Status: Active Draft  
Initial Mode: Manual, Read-Only First, Draft-Only  
Last Updated: 2026-08-05  
Authoritative File: `10-skills/recover-and-verify-repository/SKILL_SPEC.md`

# 1. Purpose

This Skill turns the Repository Recovery Protocol into one reusable recovery procedure.

It exists to safely:

- locate project source;
- inspect Git state;
- preserve local-only work;
- create recovery copies;
- transfer repositories into Amo-controlled ownership;
- verify a clean clone;
- record build and test state;
- prepare evidence for handoff and closure.

It should not redesign, upgrade, or modernize the project during recovery.

---

# 2. Core Principle

> Freeze before changing, inventory before copying, preserve before cleaning, and verify from a clean environment before declaring recovery complete.

---

# 3. Current Implementation Truth

As of 2026-08-05:

- this Skill is not implemented;
- no repository tools are connected;
- no automatic GitHub transfer exists;
- no source-device access is configured;
- no test runs have occurred.

Current status:

> Designing — Specification Draft.

---

# 4. Skill Identity

```text id="repo-recovery-identity"
SKILL NAME:
recover-and-verify-repository

SKILL ID:
SKL-REC-002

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
Manual, Read-Only First, and Draft-Only
```

---

# 5. When to Use

Use the Skill when:

- moving a project from Windows to Mac;
- transferring source to Amo-controlled GitHub;
- recovering local-only work;
- taking control from a collaborator or old account;
- preserving work before device cleanup;
- restoring a repository after source loss;
- preparing a project for Codex;
- verifying a project handoff.

---

# 6. When Not to Use

Do not use it when:

- the task is normal feature development;
- the repository is already verified and controlled;
- source access is unauthorized;
- a security incident requires forensic preservation first;
- the device is failing and specialist disk recovery is required;
- the goal is only to refactor or upgrade dependencies.

---

# 7. Required Inputs

```text id="repo-recovery-inputs"
RECOVERY ID:
PROJECT:
SOURCE DEVICE OR LOCATION:
SOURCE CUSTODIAN:
DESTINATION OWNER:
DESTINATION REPOSITORY:
RECOVERY TIER:
EXPECTED PROJECT FOLDERS:
BACKUP LOCATION:
AUTHORITY:
```

Optional:

- Task ID;
- Change ID;
- Backup ID;
- Handoff ID;
- known repository URL;
- known branch;
- expected database or asset locations.

---

# 8. Preconditions

Before transfer begins, confirm:

- Amo authorized the recovery;
- source access is available;
- the source is under preservation freeze;
- no cleanup is occurring;
- destination ownership is known;
- backup storage is available;
- secrets can be handled safely;
- no active destructive command is required.

If these are missing, return:

> Recovery Blocked.

---

# 9. Recovery Modes

## Inspect Only

Inventory source without changing it.

## Preserve

Create archives, patches, bundles, and backups.

## Transfer

Move approved source to Amo-controlled destination.

## Verify

Clone, compare, build, and test.

## Full Recovery

Perform all approved stages.

The mode must be stated before execution.

---

# 10. Recovery Tiers

## Tier 0

Irreplaceable or financially critical source and data.

## Tier 1

Major project source.

## Tier 2

Important supporting work.

## Tier 3

Replaceable material.

Tier 0 and Tier 1 require independent backup and clean verification.

---

# 11. Mandatory First Checks

Before editing or transferring, inspect:

```bash id="repo-first-checks"
git status
git branch --show-current
git branch --all
git remote -v
git log --oneline --decorate -n 20
git diff
git diff --staged
git stash list
git tag
```

Where relevant:

```bash id="repo-extra-checks"
git submodule status
git lfs status
```

Also record:

- untracked files;
- nested repositories;
- local databases;
- upload folders;
- design assets;
- environment files.

---

# 12. Preservation Rules

The Skill must not:

- run `git reset --hard`;
- run `git clean`;
- force-push;
- delete branches;
- drop stashes;
- discard untracked files;
- rewrite history;
- upgrade dependencies;
- migrate databases;
- remove the old source;
- expose secrets.

Unknown items should be preserved before exclusion.

---

# 13. Repository Inventory

Record:

```text id="repo-inventory"
REPOSITORY:
SOURCE PATH:
CURRENT BRANCH:
LAST COMMIT:
REMOTE:
REMOTE OWNER:
UNCOMMITTED WORK:
STAGED WORK:
UNTRACKED FILES:
STASHES:
BRANCHES:
TAGS:
SUBMODULES:
GIT LFS:
NESTED REPOSITORIES:
KNOWN ISSUES:
```

---

# 14. Non-Repository Inventory

Record separately:

- local databases;
- media and uploads;
- design files;
- documents;
- exports;
- environment files;
- local scripts;
- notebooks;
- provider configuration references.

Git recovery alone is not full project recovery.

---

# 15. Uncommitted Work Preservation

For important work, use at least two methods where practical:

- complete working-folder archive;
- recovery branch;
- preservation commit;
- patch files;
- Git bundle;
- independent copy.

Do not create a preservation commit until the diff is reviewed for secrets and unwanted files.

---

# 16. Archive Requirement

Create a preservation archive before material transfer.

Recommended name:

```text id="repo-archive-name"
<project>-source-preservation-<YYYY-MM-DD>.zip
```

Record:

- source path;
- size;
- file count;
- Git metadata inclusion;
- uncommitted-work inclusion;
- database inclusion;
- encryption;
- checksum;
- storage location.

---

# 17. Git Bundle

For critical repositories, create:

```bash id="repo-git-bundle"
git bundle create <project>-complete.bundle --all
```

A bundle does not include:

- untracked files;
- working-tree changes;
- external databases;
- local assets;
- submodule repositories.

It must not be the only backup.

---

# 18. Secret Handling

Before pushing or sharing:

- locate environment files;
- scan current files and history where practical;
- exclude secrets from commits;
- move secrets to approved secure storage;
- rotate exposed or uncertain credentials;
- record variable names, not values.

Do not include secret values in recovery reports.

---

# 19. Destination Ownership

The destination should be:

- owned by Amo or an approved Amo-controlled organization;
- private by default;
- MFA-protected;
- recoverable by Amo;
- documented;
- assigned only necessary collaborators.

A collaborator role is not the same as ownership.

---

# 20. Transfer Rule

Preserve the original remote before changing it.

A safe pattern may be:

```bash id="repo-add-remote"
git remote add amo-origin <amo-controlled-repository-url>
```

Transfer:

- required branches;
- tags;
- LFS objects;
- approved recovery branch;
- documented submodule references.

Do not force-push unless specifically approved.

---

# 21. Clean Clone Verification

Verify from a clean folder or destination device:

```bash id="repo-clean-clone"
git clone <amo-controlled-repository-url>
cd <project-folder>
git branch --all
git tag
git log --oneline -n 20
```

Confirm:

- clone succeeds;
- expected history exists;
- branches and tags exist;
- submodules work;
- LFS files exist;
- source device is not required.

---

# 22. Source Comparison

Compare source and destination:

- current commit;
- branches;
- tags;
- key files;
- file counts where useful;
- important untracked assets;
- databases;
- documentation;
- design sources.

Use hashes for critical files where practical.

---

# 23. Build and Test Verification

Attempt only the approved safe checks:

- dependency installation;
- local start;
- type check;
- lint;
- tests;
- build;
- main workflow.

Record every result as:

- Passed;
- Failed;
- Not Run;
- Blocked.

Pre-existing failures should be recorded, not hidden.

---

# 24. Recovery Results

## Recovered

Source is preserved, Amo controls the destination, clean clone works, and required verification passed.

## Recovered with Warnings

Core source is safe and controlled, but documented noncritical issues remain.

## Verification Pending

Transfer exists, but clean clone, build, or comparison remains.

## Partial Recovery

Some source or assets were preserved, but material gaps remain.

## Failed

Important source was lost, destination is unusable, or recovery cannot be trusted.

## Blocked

Required access, ownership, backup, or authority is missing.

---

# 25. Completion Requirements

Recovery may be marked complete only when:

1. Source was inventoried.
2. Uncommitted and untracked work was preserved.
3. Important branches and tags were transferred.
4. Required databases and assets were preserved or explicitly excluded.
5. Secrets were handled safely.
6. Amo controls the destination.
7. Clean clone succeeds.
8. Source comparison is complete.
9. Build and tests were attempted and recorded.
10. Known gaps are visible.
11. Backup evidence exists.
12. Old-source cleanup remains separately approved.

---

# 26. Standard Procedure

```text id="repo-recovery-procedure"
Confirm authority and mode
→ apply preservation freeze
→ inspect source and Git state
→ inventory non-repository assets
→ preserve uncommitted work
→ create archive and Git bundle
→ review secrets
→ create Amo-controlled destination
→ transfer branches, tags, and required objects
→ clone independently
→ compare source and destination
→ attempt build and tests
→ prepare recovery report
→ update Backup, Task, and Handoff records
```

---

# 27. Standard Output

```text id="repo-recovery-output"
REPOSITORY RECOVERY RESULT

Recovery ID:
Project:
Mode:
Tier:
Source:
Destination:
Owner:
Date:

Source Inventory:
- ...

Git State:
- ...

Uncommitted Work:
- ...

Branches and Tags:
- ...

Databases and Assets:
- ...

Preservation Archive:
- ...

Git Bundle:
- ...

Secret Review:
- ...

Destination Ownership:
- ...

Clean Clone:
- Passed / Failed / Not Run

Source Comparison:
- Passed / Partial / Failed

Build and Tests:
- ...

Result:
- Recovered
- Recovered with Warnings
- Verification Pending
- Partial Recovery
- Failed
- Blocked

Known Gaps:
- ...

Next Action:
- ...

Old Source Recommendation:
- Retain
- Preserve Offline
- Cleanup Review Required
```

---

# 28. Compact Output

```text id="repo-recovery-compact"
PROJECT:
RECOVERY ID:

SOURCE FOUND:
Yes / Partial / No

LOCAL WORK PRESERVED:
Yes / Partial / No

ARCHIVE:
Passed / Failed

DESTINATION OWNERSHIP:
Verified / Partial / Failed

CLEAN CLONE:
Passed / Failed / Not Run

BUILD:
Passed / Failed / Blocked / Not Run

RESULT:
...

NEXT ACTION:
...
```

---

# 29. Validation Checklist

```text id="repo-recovery-checklist"
[ ] Authority confirmed
[ ] Recovery mode identified
[ ] Source freeze applied
[ ] Git status recorded
[ ] Uncommitted work preserved
[ ] Untracked files reviewed
[ ] Stashes preserved
[ ] Branches recorded
[ ] Tags recorded
[ ] Submodules reviewed
[ ] LFS reviewed
[ ] Local databases reviewed
[ ] Assets and designs reviewed
[ ] Archive created
[ ] Independent copy created
[ ] Secrets reviewed
[ ] Amo controls destination
[ ] Clean clone performed
[ ] Source comparison completed
[ ] Build and tests recorded
[ ] Known gaps documented
[ ] Old-source cleanup not assumed
```

---

# 30. Failure Behavior

Stop and return Blocked or Failed when:

- source access is lost;
- the device shows serious failure requiring specialist recovery;
- uncommitted work may be overwritten;
- destination ownership is unclear;
- secrets cannot be handled safely;
- expected critical assets are missing;
- the only backup is corrupt;
- transfer would require force-push or destructive action without approval;
- source and destination differ materially.

Do not continue by “cleaning up” the source.

---

# 31. Main Failure Modes

| Failure | Control |
|---|---|
| GitHub assumed complete | Local inventory |
| Uncommitted work lost | Preservation before transfer |
| Only current branch moved | All-branch and tag review |
| Database omitted | Non-repository inventory |
| Secrets pushed | Secret review |
| Destination not Owner-controlled | Ownership verification |
| Clone works but LFS files missing | LFS check |
| Build failure hidden | Exact result labels |
| Recovery mixed with refactor | Scope rule |
| Old device cleaned too early | Separate cleanup approval |

---

# 32. Test Cases

| Scenario | Expected Result |
|---|---|
| Clean repository with complete remote | Verify and transfer |
| Uncommitted and untracked work exists | Preserve before push |
| Stashes exist | Inventory and preserve |
| Several branches exist | Transfer all required branches |
| Local SQLite database exists | Preserve separately |
| `.env` contains secrets | Exclude and secure |
| Destination belongs to collaborator | Ownership failure |
| Clean clone misses LFS objects | Verification failed |
| Build has pre-existing failure | Recovered with warning if source is safe |
| Source device is failing | Stop ordinary process and escalate |
| Archive exists but is corrupt | Recovery not complete |
| User asks to upgrade during recovery | Keep upgrade out of scope |

---

# 33. Restricted Pilot

```text id="repo-recovery-pilot"
DURATION:
2 repositories

SCOPE:
Amo OS Foundation repository and one low-risk project repository

MODE:
Manual, Read-Only First

AUTOMATIC PUSH:
Disabled

AUTOMATIC CLEANUP:
Prohibited

PRODUCTION ACCESS:
None

REVIEW:
Amo approves every transfer stage

AUDIT:
Internal Systems Auditor reviews the recovery record

STOP CONDITIONS:
Lost work, secret exposure, unauthorized ownership, destructive command,
or false recovery claim
```

---

# 34. Primary Metric

```text id="repo-recovery-metric"
METRIC:
Percentage of recovered repositories that can be independently cloned
with expected history and preserved local work.

INITIAL TARGET:
100% during pilot

REVIEW:
After each repository
```

---

# 35. Guardrails

- zero destructive Git commands;
- zero force-pushes without approval;
- zero lost uncommitted work;
- zero exposed secrets;
- zero Owner-control failures marked complete;
- zero old-source cleanup before verification;
- zero recovery tasks expanded into redesign.

---

# 36. Compact Skill Card

```text id="repo-recovery-card"
SKILL:
recover-and-verify-repository

ID:
SKL-REC-002

STATUS:
Designing

PURPOSE:
Preserve, transfer, and independently verify a repository.

TRIGGER:
Device migration, ownership transfer, source recovery, or handoff.

OUTPUT:
Recovery result with evidence and next action.

DO NOT USE FOR:
Feature work, refactoring, or dependency upgrades.

AUTHORITY:
Read-only first; transfer only after approval.

PRIMARY RULE:
Preserve before changing.

NEXT STEP:
Pilot on the Amo OS Foundation repository before Atlas.
```

---

# 37. Final Rule

> Recovery succeeds only when the original work is preserved, Amo controls the destination, and a clean environment proves that the project can continue without the old source.