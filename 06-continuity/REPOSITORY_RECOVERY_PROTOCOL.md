# AMO OS — REPOSITORY RECOVERY PROTOCOL

Version: 0.1  
Owner: Amo  
Authority: Standard Source-Code Preservation, Migration, and Ownership Recovery Procedure  
Primary Language: English  
Status: Active Draft  
Last Updated: 2026-08-04

## 1. Purpose

This protocol defines how to safely recover, preserve, transfer, verify, and document project repositories.

It is designed especially for moving projects from:

- a reported source device or environment;
- a third-party device or account;
- local-only folders;
- incomplete Git repositories;
- old GitHub accounts;
- disconnected development environments;

into:

- Amo-controlled GitHub repositories;
- verified backups;
- a verified owner-controlled destination environment;
- documented, reproducible project structures.

It exists to answer:

- Where is every project source?
- Which folders are real Git repositories?
- Which work exists only locally?
- Are there uncommitted changes?
- Are all branches and tags preserved?
- Are databases, designs, files, and environment references included?
- Does Amo control the remote repository?
- Can the project be cloned independently?
- Can the project be built or inspected on the new device?
- What failed during recovery?
- Can the old device be safely retained, archived, or cleaned?

The purpose is to prevent:

- source-code loss;
- deletion of uncommitted work;
- incomplete GitHub transfers;
- hidden local databases;
- missing designs and assets;
- repository ownership remaining with another person;
- secrets being committed during migration;
- the old device being cleaned too early;
- false claims that a project has been recovered.

---

# 2. Core Recovery Principle

Repository recovery must prioritize preservation before cleanup, modernization, or improvement.

The final rule is:

> Do not redesign, upgrade, reset, delete, or simplify a project until the complete existing state has been preserved, transferred, independently verified, and recorded.

---

# 3. Relationship to Other Amo OS Documents

Every recovery operation should comply with:

- `08-templates/PROJECT_HANDOFF_TEMPLATE.md`;
- `08-templates/CODEX_TASK_TEMPLATE.md`;
- `06-continuity/BACKUP_AND_RECOVERY_POLICY.md`;
- `07-registers/BACKUP_REGISTER.md`;
- `07-registers/TASK_REGISTER.md`;
- `07-registers/CHANGE_REGISTER.md`;
- `05-operations/INCIDENT_RESPONSE_PLAN.md`;
- `02-governance/DATA_AUTHORITY_POLICY.md`;
- `02-governance/SOURCE_OF_TRUTH_POLICY.md`;
- `07-registers/TOOL_AND_SUBSCRIPTION_REGISTER.md`;
- `START_HERE_SIMPLE_GUIDE.md`;
- relevant Project Definition;
- repository `AGENTS.md` files.

A repository recovery should have:

- Task ID;
- Change ID where ownership or structure changes;
- Backup ID;
- Handoff ID where responsibility changes.

---

# 4. When to Use This Protocol

Use this protocol when:

- moving from Windows to Mac;
- transferring project ownership;
- recovering from an old or unreliable device;
- consolidating several local project copies;
- moving repositories to Amo-controlled GitHub;
- preparing a project for Codex;
- recovering after account loss;
- preserving source before a major refactor;
- taking control from a previous developer or collaborator;
- rebuilding a missing project inventory.

---

# 5. Recovery Statuses

Use one current status.

## Planned

Recovery is approved but not started.

## Source Access Pending

The source device or account is unavailable.

## Inventorying

Projects, repositories, and assets are being located.

## Preservation In Progress

Archives and copies are being created.

## Transfer In Progress

Repositories and assets are moving to Owner-controlled destinations.

## Verification Pending

The transfer exists but has not been fully checked.

## Build Validation

The recovered project is being opened, installed, built, or tested.

## Recovered with Warnings

Core source is safe, but documented noncritical gaps remain.

## Recovered

The project is preserved, Owner-controlled, independently cloned, and documented.

## Failed

Recovery did not preserve a usable source.

## Suspended

Recovery has temporarily stopped.

## Closed

Recovery evidence and follow-up tasks are complete.

---

# 6. Recovery Criticality

## Tier 0 — Irreplaceable or Organizationally Critical

Examples:

- Atlas source;
- production financial data;
- Amo OS Foundation;
- domain and deployment configuration;
- unique local databases;
- private customer assets.

## Tier 1 — Major Project Source

Loss would require substantial redevelopment.

## Tier 2 — Important Supporting Assets

Useful and costly to reproduce.

## Tier 3 — Replaceable Material

Generated output, caches, temporary files, or reproducible assets.

Tier 0 and Tier 1 assets require independent backup and restore verification.

---

# 7. Recovery Header

```text id="recovery-header"
RECOVERY ID:
PROJECT:
PROJECT ID:
RECOVERY TIER:
STATUS:
OWNER:
SOURCE DEVICE OWNER:
SOURCE DEVICE:
DESTINATION DEVICE:
RECOVERY LEAD:
TECHNICAL REVIEWER:
STARTED:
LAST UPDATED:
TARGET COMPLETION:
TASK ID:
CHANGE ID:
BACKUP ID:
HANDOFF ID:
```

Recommended Recovery ID:

```text id="recovery-id"
RCV-<PROJECT>-<YEAR>-<NUMBER>
```

---

# 8. Recovery Scope

Define what is included.

```text id="recovery-scope"
INCLUDED:

1. Source-code folders.
2. Git repositories.
3. Uncommitted changes.
4. Untracked files.
5. Branches and tags.
6. Local databases.
7. Uploaded assets.
8. Design source files.
9. Documentation.
10. Environment-variable names and secret references.
11. Provider and deployment configuration references.
12. Build and test instructions.

EXCLUDED:

1. Reproducible dependency folders unless required.
2. Caches.
3. Temporary build output.
4. Unnecessary operating-system files.
5. Secrets in ordinary archives.
```

Project-specific exclusions must be justified.

---

# 9. Recovery Roles

## Amo

Final authority and destination owner.

## Source Device Custodian

Provides access and avoids modifying the source during recovery.

## Recovery Lead

Coordinates inventory, preservation, transfer, and verification.

## Technical Reviewer

Checks completeness, Git integrity, build state, and risks.

## Backup Reviewer

Verifies archive and recovery copies.

## Project Reviewer

Confirms the recovered project matches expected project content.

One person may hold several roles for smaller recoveries, but review should remain independent where risk is high.

---

# 10. Pre-Recovery Freeze

Before recovery begins, apply a temporary preservation freeze.

During the freeze:

- do not delete project folders;
- do not clean the device;
- do not reset Git;
- do not upgrade dependencies;
- do not rewrite repository history;
- do not reorganize folders;
- do not migrate the database;
- do not remove accounts;
- do not uninstall critical tools;
- do not continue unrelated major development.

Small urgent operational changes should be recorded separately.

---

# 11. Source Device Preservation

Record:

```text id="source-device-record"
DEVICE:
OWNER:
OPERATING SYSTEM:
STORAGE HEALTH:
ENCRYPTION:
LOGIN ACCESS:
ADMIN ACCESS:
AVAILABLE SPACE:
NETWORK ACCESS:
LAST KNOWN USE:
KNOWN HARDWARE ISSUES:
```

If device failure is possible:

- prioritize full project archive;
- avoid unnecessary writes;
- consider disk imaging;
- preserve the device powered off when not needed;
- do not run broad cleanup utilities.

---

# 12. Source Account Inventory

Record all accounts that may contain project source or configuration.

| Provider | Account Owner | Purpose | Access State | Recovery State |
|---|---|---|---|---|

Examples:

- GitHub;
- GitLab;
- Bitbucket;
- Google Drive;
- Dropbox;
- Supabase;
- Vercel;
- Figma;
- domain registrar;
- email;
- cloud storage.

Do not change ownership before preserving current access evidence.

---

# 13. Project Discovery

Search for project folders using:

- known project names;
- repository folders;
- source-code file types;
- package files;
- Git metadata;
- editor recent-project lists;
- desktop and downloads;
- documents;
- external drives;
- cloud-sync folders.

Likely project markers include:

```text id="project-markers"
.git/
package.json
pnpm-lock.yaml
yarn.lock
requirements.txt
pyproject.toml
Cargo.toml
go.mod
composer.json
docker-compose.yml
README.md
.env
.env.local
supabase/
prisma/
migrations/
src/
app/
```

---

# 14. Master Project Inventory

Create one table.

| Inventory ID | Project or Folder | Path | Git Repo | Importance | Initial State |
|---|---|---|---:|---|---|

Possible initial states:

- Active Project;
- Old Copy;
- Unknown Copy;
- Export;
- Backup;
- Design Asset;
- Local Database;
- Temporary;
- Requires Review.

Do not delete duplicate-looking folders during inventory.

---

# 15. Repository Detection

For every possible repository:

1. open the folder;
2. confirm whether `.git` exists;
3. run Git status;
4. record branch;
5. record remote;
6. inspect recent commits;
7. identify untracked files;
8. identify nested repositories;
9. identify submodules;
10. identify Git LFS.

---

# 16. Mandatory Git Inspection

Run where available:

```bash id="git-inspection"
git status
git branch --show-current
git branch --all
git remote -v
git log --oneline --decorate -n 20
git tag
git diff
git diff --staged
```

Where relevant:

```bash id="git-extra-inspection"
git submodule status
git lfs status
git stash list
```

Record exact results.

---

# 17. Git State Record

```text id="git-state-record"
REPOSITORY:
PATH:
CURRENT BRANCH:
DEFAULT BRANCH:
REMOTE:
REMOTE OWNER:
LAST COMMIT:
UNCOMMITTED CHANGES:
STAGED CHANGES:
UNTRACKED FILES:
STASHES:
BRANCHES:
TAGS:
SUBMODULES:
GIT LFS:
KNOWN CONFLICTS:
```

---

# 18. Uncommitted Work Preservation

Uncommitted work is often the highest recovery risk.

Codex or the recovery operator must not:

- reset;
- checkout over changes;
- clean untracked files;
- discard;
- overwrite;
- auto-format unrelated files.

Preservation options include:

- full folder archive;
- copied working directory;
- patch files;
- dedicated preservation branch;
- commit after review;
- Git bundle;
- external archive.

Use more than one method for critical projects.

---

# 19. Untracked File Review

Classify untracked files as:

- important source;
- local configuration;
- generated output;
- customer asset;
- test file;
- database;
- temporary;
- unknown.

Unknown files should be preserved before exclusion decisions.

---

# 20. Stash Review

If Git stashes exist:

- list every stash;
- record message and date;
- inspect contents safely;
- preserve before migration;
- do not drop stashes;
- transfer through Git or patch/archive method.

Stashes may contain important unfinished work.

---

# 21. Branch Preservation

For each branch, record:

- name;
- latest commit;
- merged or unmerged;
- purpose;
- remote state;
- preservation status.

Do not transfer only the current branch.

All important branches should be pushed or included in a verified bundle.

---

# 22. Tag Preservation

Record and transfer tags.

Tags may identify:

- releases;
- known-good states;
- deployment versions;
- migration points;
- previous backups.

Do not recreate tags from memory.

---

# 23. Git Submodules

For each submodule, record:

- path;
- remote;
- commit;
- ownership;
- access;
- transfer requirement.

A repository is incomplete if required submodules cannot be accessed.

---

# 24. Git LFS

Verify whether large files depend on Git LFS.

Record:

- tracked patterns;
- LFS availability;
- missing objects;
- transfer result;
- clone verification.

A normal Git clone may appear successful while LFS assets remain absent.

---

# 25. Nested Repositories

Identify repositories inside other project folders.

For each:

- determine whether intentional;
- preserve separately;
- record parent relationship;
- avoid accidental omission from archives;
- avoid blindly adding nested `.git` folders into another repository.

---

# 26. Local Database Discovery

Search for:

- SQLite files;
- database dumps;
- Docker volumes;
- local PostgreSQL or MySQL data;
- Supabase local data;
- exported CSV or Excel ledgers;
- JSON data;
- application storage folders.

Possible file types:

```text id="database-file-types"
.db
.sqlite
.sqlite3
.sql
.dump
.backup
.csv
.xlsx
.json
```

---

# 27. Database Record

```text id="database-record"
DATABASE:
TYPE:
PATH OR PROVIDER:
OWNER:
ENVIRONMENT:
SCHEMA VERSION:
SIZE:
LAST MODIFIED:
BACKUP AVAILABLE:
RESTORE VERIFIED:
SENSITIVE DATA:
APPLICATION RELATIONSHIP:
```

---

# 28. Database Preservation

For critical databases:

1. stop unsafe writes where possible;
2. create provider-native backup;
3. create logical export;
4. preserve schema or migrations;
5. record record counts;
6. store encrypted where needed;
7. create independent copy;
8. verify restore.

Do not rely only on application code to reconstruct production data.

---

# 29. File and Upload Storage Discovery

Search for:

- local upload folders;
- image assets;
- generated media;
- receipts;
- reports;
- customer files;
- tattoo images;
- private documents;
- storage buckets.

Record source, ownership, sensitivity, and backup.

---

# 30. Design Asset Recovery

Preserve:

- Figma file references;
- exported frames;
- original images;
- editable graphics;
- video project files;
- animation source;
- logo and brand files;
- design tokens;
- approved screenshots;
- licenses.

Do not preserve only flattened exports when editable sources exist.

---

# 31. Documentation Recovery

Locate:

- README;
- setup notes;
- architecture documents;
- prompts;
- requirements;
- database notes;
- deployment notes;
- customer instructions;
- financial formulas;
- task lists;
- design references;
- handoff notes.

Classify each as:

- Authoritative;
- Supporting;
- Historical;
- Superseded;
- Unknown.

---

# 32. Environment File Discovery

Locate files such as:

```text id="environment-files"
.env
.env.local
.env.development
.env.production
.env.example
vercel.json
docker-compose.yml
```

Record:

- filenames;
- required variable names;
- environment;
- source;
- whether values are secrets.

Do not commit secret values to the destination repository.

---

# 33. Secret Handling During Recovery

Secrets must be:

- identified;
- excluded from ordinary Git commits;
- stored in an approved password manager;
- rotated when ownership is uncertain;
- referenced by name in documentation;
- reviewed for accidental history exposure.

Potential secrets include:

- API keys;
- database credentials;
- private keys;
- tokens;
- recovery codes;
- provider credentials;
- session cookies.

---

# 34. Secret Scan

Run an approved secret scan on:

- current files;
- Git history;
- archives before sharing;
- generated documentation.

Record:

```text id="secret-scan-record"
TOOL OR METHOD:
SCOPE:
DATE:
RESULT:
FINDINGS:
ROTATION REQUIRED:
REMEDIATION:
REVIEWER:
```

Do not publish detected secret values in reports.

---

# 35. Dependency Inventory

Record:

- language runtime;
- package manager;
- lockfiles;
- system dependencies;
- local binaries;
- Docker;
- external services;
- unsupported versions;
- private packages.

The recovery goal is reproduction, not immediate upgrade.

---

# 36. Development Tool Inventory

Possible tools:

- Visual Studio Code;
- Codex;
- Git;
- GitHub Desktop;
- Node.js;
- Python;
- Docker;
- database clients;
- provider CLIs;
- design tools;
- browser extensions.

Record versions where they materially affect reproducibility.

---

# 37. Deployment Discovery

Identify:

- deployment provider;
- project name;
- account owner;
- production URL;
- staging URL;
- deployment branch;
- build settings;
- environment variables;
- current release;
- logs;
- rollback.

Do not alter production during initial preservation.

---

# 38. Domain Discovery

Record:

- domain;
- registrar;
- account owner;
- DNS provider;
- renewal;
- current records;
- linked deployment;
- recovery method.

Domain control is separate from repository control.

---

# 39. Provider Ownership Review

For every provider, classify ownership:

- Amo-controlled;
- shared;
- collaborator-controlled;
- unknown;
- temporary;
- transfer required.

A project is not fully recovered while critical providers remain outside Amo’s control without a documented acceptable reason.

---

# 40. Initial Preservation Archive

Before major changes, create a full preservation archive.

Recommended name:

```text id="archive-name"
<project>-source-preservation-<YYYY-MM-DD>.zip
```

For Tier 0 projects, include:

- complete source folder;
- Git metadata;
- untracked files;
- local documentation;
- local databases where safe;
- inventory file.

Use encryption when sensitive data are included.

---

# 41. Archive Manifest

Each archive should include or link to:

```text id="archive-manifest"
ARCHIVE NAME:
PROJECT:
SOURCE PATH:
CREATED:
CREATED BY:
SIZE:
FILE COUNT:
INCLUDES GIT HISTORY:
INCLUDES UNCOMMITTED WORK:
INCLUDES DATABASE:
INCLUDES SECRETS:
ENCRYPTION:
CHECKSUM:
LOCATION:
VERIFICATION:
```

---

# 42. Archive Verification

Verify:

- archive exists;
- archive opens;
- expected root folder exists;
- important files exist;
- Git metadata exist where intended;
- local-only work is present;
- checksum is recorded where practical;
- independent copy exists.

---

# 43. Git Bundle

For critical Git repositories, consider creating a Git bundle.

Example:

```bash id="git-bundle-command"
git bundle create project-complete.bundle --all
```

A bundle may preserve:

- branches;
- tags;
- history.

It does not automatically include:

- untracked files;
- working-tree changes;
- external submodule contents;
- databases;
- local assets.

Use it as one layer, not the only backup.

---

# 44. Destination GitHub Ownership

The destination repository should be:

- created under Amo’s account or organization;
- private by default;
- recoverable by Amo;
- protected with MFA;
- correctly named;
- assigned appropriate collaborators;
- documented in the Tool Register.

Record:

```text id="destination-repository"
GITHUB OWNER:
REPOSITORY:
VISIBILITY:
DEFAULT BRANCH:
ADMINISTRATORS:
RECOVERY EMAIL:
MFA VERIFIED:
```

Do not place actual recovery secrets in the protocol.

---

# 45. Destination Repository Creation

Before pushing:

1. confirm repository owner;
2. choose name;
3. choose visibility;
4. avoid adding conflicting starter files where unnecessary;
5. record the destination;
6. review access;
7. verify Amo can manage settings.

---

# 46. Remote Configuration

Record current remotes before changing them.

Possible safe approach:

```bash id="add-owner-remote"
git remote add amo-origin <amo-controlled-repository-url>
```

This preserves the original remote while adding the new destination.

Do not overwrite the original remote until the transfer is verified and the change is intentional.

---

# 47. Push Preservation

Transfer:

- all required branches;
- tags;
- Git LFS objects;
- submodule references;
- current working branch after approved preservation.

Possible command patterns must be reviewed for the repository.

Do not use force-push unless explicitly approved and independently reviewed.

---

# 48. Uncommitted Work Transfer

Options:

## Preservation Commit

Create a clearly labeled commit after review.

Example message:

```text id="preservation-commit"
chore(recovery): preserve source-device working state
```

## Recovery Branch

Create:

```text id="recovery-branch"
recovery/source-device-<YYYY-MM-DD>
```

## Patch Files

Create patches for unstaged and staged work.

## Full Folder Archive

Preserve the exact working tree.

For important work, use at least two methods.

---

# 49. Original Remote Preservation

Record the original remote as historical evidence.

Possible actions:

- keep as secondary remote;
- rename to `original`;
- document and remove after transfer;
- preserve URL in handoff records.

Do not silently lose the original source relationship.

---

# 50. Destination Clone Verification

After pushing, use a clean folder or new device.

```bash id="clone-verification"
git clone <amo-controlled-repository-url>
cd <project-folder>
git branch --all
git tag
git log --oneline -n 20
```

Verify:

- clone succeeds;
- expected history exists;
- branches exist;
- tags exist;
- submodules can initialize;
- LFS files exist;
- no local source folder was needed.

---

# 51. Source-to-Destination Comparison

Compare:

- file count;
- key files;
- Git commit;
- branches;
- tags;
- local-only assets;
- database backups;
- documentation;
- design files.

For critical projects, use automated file hashes or structured comparison where practical.

---

# 52. Clean-Environment Validation

The recovered project should be tested in a clean environment.

Possible destination:

- new Mac;
- separate user account;
- clean virtual machine;
- clean project folder.

The test should not depend on hidden source-device configuration.

---

# 53. Setup Validation

Attempt:

1. read README and `AGENTS.md`;
2. install required runtime;
3. install dependencies;
4. configure environment-variable references;
5. connect safe database;
6. start application;
7. run type checks;
8. run lint;
9. run tests;
10. build.

Record exact results.

---

# 54. Validation Result States

Use:

- Passed;
- Passed with Warnings;
- Failed;
- Blocked;
- Not Applicable;
- Not Run.

Do not convert `Not Run` into `Passed`.

---

# 55. Build and Test Record

| Command or Check | Purpose | Result | Notes |
|---|---|---|---|

Include:

- install;
- local start;
- type check;
- lint;
- unit tests;
- integration tests;
- build;
- main workflow;
- mobile check where relevant.

---

# 56. Pre-Existing Failures

When tests or builds fail:

- determine whether the failure existed on the source device;
- preserve evidence;
- avoid broad repair during recovery;
- record it as a known gap;
- create a follow-up task;
- do not mark recovery failed if source preservation itself succeeded.

Recovery and modernization are separate objectives.

---

# 57. Main Workflow Verification

Where safe, verify the most important workflow.

Examples:

- Atlas opens and loads approved sample data;
- Carwash can create a test service record;
- Tarane interface opens without exposing private assets;
- Alireza Universe authentication flow loads.

Use test or local data unless production validation is specifically authorized.

---

# 58. Data Connection Verification

Confirm:

- correct environment;
- connection works;
- production is not used accidentally;
- required tables exist;
- permissions are understood;
- no unauthorized write occurs.

---

# 59. Documentation Creation

After recovery, create or update:

- `README.md`;
- `PROJECT_DEFINITION.md`;
- `CURRENT_STATE.md`;
- `START_HERE_SIMPLE_GUIDE.md`;
- `PROJECT_HANDOFF.md`;
- environment-variable reference;
- restore guide;
- known-issues record.

Documentation should reflect the recovered state, not the desired future state.

---

# 60. Repository Map

Create a simple map:

```text id="repository-map"
ROOT
├── app or src — main application
├── components — reusable interface parts
├── server or api — protected logic
├── database or migrations — schema changes
├── public or assets — static files
├── tests — automated tests
├── docs — documentation
└── configuration files
```

Use actual project structure.

---

# 61. Ownership Confirmation

Amo should verify that he can:

- sign in;
- access the repository;
- manage collaborators;
- change visibility;
- create branches;
- clone;
- download archive;
- recover account;
- manage MFA;
- export data where relevant.

A collaborator invitation alone is not full ownership.

---

# 62. Access Review

After transfer, classify old access:

- retain;
- reduce;
- temporary;
- revoke after acceptance;
- revoke immediately due to risk.

Do not revoke the only working access before receiver verification.

---

# 63. Credential Rotation

Rotate credentials when:

- ownership was shared;
- source device security is uncertain;
- secrets appeared in code;
- temporary users had access;
- account recovery is unclear;
- handoff is complete.

Record the rotation without recording secret values.

---

# 64. Recovery Evidence

Required evidence may include:

- source inventory;
- Git-state records;
- archive;
- checksum;
- Git bundle;
- Amo-controlled repository;
- branches and tags;
- clean clone;
- secret-scan result;
- build and test record;
- database backup;
- restore test;
- handoff acceptance.

---

# 65. Recovery Evidence Table

| Evidence | Location | Result | Reviewer |
|---|---|---|---|

---

# 66. Recovery Completion Conditions

A repository may be marked Recovered when:

1. Source location was inventoried.
2. Uncommitted and untracked work was preserved.
3. Important branches and tags were transferred.
4. Local databases and assets were preserved or explicitly excluded.
5. Secrets were handled safely.
6. Amo controls the destination repository.
7. Independent clone succeeds.
8. Source and destination were compared.
9. Setup, build, and tests were attempted and recorded.
10. Known gaps are visible.
11. Backup Register is updated.
12. Handoff or beginner documentation exists.
13. The old device has not been cleaned prematurely.

---

# 67. Recovered with Warnings

This status may be used when:

- complete source preservation is verified;
- Amo controls the repository;
- independent clone works;
- some build, dependency, documentation, or provider issues remain;
- every remaining issue has a task and owner.

Acceptable warnings:

- old dependency prevents build;
- test suite has pre-existing failure;
- project documentation is incomplete;
- provider transfer is pending;
- production data access is intentionally excluded.

Unacceptable gaps:

- missing Git history;
- missing major local source;
- unknown repository owner;
- no backup;
- unpreserved database;
- clone cannot access required private dependency;
- secrets exposed.

---

# 68. Recovery Failure Conditions

Recovery has failed when:

- important source was deleted;
- uncommitted work was lost;
- only the current branch was transferred accidentally;
- Git history disappeared;
- repository remains controlled by another person;
- local database was omitted;
- source cannot be independently cloned;
- secrets were exposed;
- archive is unreadable;
- destination cannot reproduce the source;
- old device was cleaned before verification.

A failed recovery should create or update an Incident Record when impact is material.

---

# 69. Recovery Report

Use:

```text id="recovery-report"
RECOVERY RESULT

Status:
Project:
Recovery ID:
Source:
Destination:
Owner:

What was found:
- ...

What was preserved:
- ...

Repositories:
- ...

Uncommitted work:
- ...

Branches and tags:
- ...

Databases and assets:
- ...

Secrets:
- ...

Destination ownership:
- ...

Clone verification:
- ...

Build and tests:
- ...

Known gaps:
- ...

Follow-up tasks:
- ...

Old-device recommendation:
- ...
```

---

# 70. Old Device Retention

After recovery, define:

- minimum retention period;
- whether device remains powered off;
- whether storage is encrypted;
- whether an image was created;
- whether old access remains;
- final cleanup authority.

For critical migrations, retain the old device until:

- repository verification passes;
- backups pass;
- project opens in the verified destination environment;
- databases and assets are verified;
- no critical missing item emerges during monitoring.

---

# 71. Old Device Cleanup

Cleanup requires explicit approval.

Before cleanup:

- verify all project inventory items;
- verify archives;
- verify remote repositories;
- verify local-only work;
- verify databases;
- verify designs;
- verify documents;
- verify account recovery;
- verify destination operation;
- close or accept handoff.

Potential cleanup actions:

- sign out;
- revoke tokens;
- securely remove project data;
- reset device;
- retain encrypted disk;
- transfer ownership.

Do not begin with deletion.

---

# 72. Monitoring Period

After recovery, define a monitoring period.

Monitor for:

- missing files;
- unavailable branches;
- broken provider access;
- hidden local dependency;
- missing environment value;
- build difference;
- lost design source;
- old-account activity;
- billing or ownership conflict.

---

# 73. Recovery Tasks

Recommended task groups:

## Discovery

- inventory folders;
- inspect repositories;
- locate databases;
- locate provider accounts.

## Preservation

- create archives;
- preserve uncommitted work;
- export databases;
- copy assets.

## Transfer

- create Amo-owned repositories;
- push branches and tags;
- transfer accounts.

## Verification

- clone;
- compare;
- build;
- test;
- restore.

## Closure

- document;
- update registers;
- handle old access;
- approve cleanup.

---

# 74. Recovery Notifications

## N0

- active source loss;
- destructive device failure;
- critical secret exposure;
- unauthorized deletion.

## N1

- Tier 0 project cannot be preserved;
- database backup fails;
- repository ownership blocked;
- uncommitted work appears lost.

## N2

- build or provider access blocked;
- branch transfer incomplete;
- major documentation gap.

## N3

- recovery ready for review;
- clean clone passed;
- handoff accepted.

---

# 75. Recovery Metrics

Useful metrics:

- projects discovered;
- repositories recovered;
- local-only folders found;
- uncommitted changes preserved;
- branches transferred;
- tags transferred;
- databases backed up;
- assets preserved;
- secret findings;
- clean clone pass rate;
- build pass rate;
- unresolved gaps;
- time to independent operation.

---

# 76. Audit Checks

The Internal Systems Auditor should verify:

- source inventory is complete;
- no cleanup preceded preservation;
- uncommitted work was retained;
- all important branches and tags exist;
- destination is Amo-controlled;
- backup is real;
- clone is independent;
- secret handling is safe;
- known gaps are visible;
- old access treatment is appropriate;
- recovery status matches evidence.

---

# 77. Optional Windows-to-Mac Recovery Sequence

Use this scenario only when the verified source is Windows and the verified destination is a Mac:

```text id="windows-to-mac-sequence"
1. Freeze changes on the Windows source.
2. Inventory all project folders.
3. Inspect every Git repository.
4. Preserve uncommitted and untracked work.
5. Locate databases, assets, and designs.
6. Create encrypted preservation archives.
7. Create Git bundles for critical repositories.
8. Create Amo-controlled GitHub repositories.
9. Push all approved branches and tags.
10. Transfer required provider access.
11. Install required tools on the Mac.
12. Clone repositories into clean folders.
13. restore safe development configuration.
14. Attempt build and tests.
15. Compare source and destination.
16. Create handoff and beginner guides.
17. Verify independent backups.
18. Monitor for missing items.
19. Approve old-device treatment.
```

---

# 78. Windows Source Checklist

```text id="windows-source-checklist"
[ ] Source device identified
[ ] Administrator access available
[ ] Project folders inventoried
[ ] Cloud-sync folders checked
[ ] External drives checked
[ ] Editor recent projects checked
[ ] Git repositories detected
[ ] Uncommitted work recorded
[ ] Stashes recorded
[ ] Branches recorded
[ ] Tags recorded
[ ] Local databases found
[ ] Environment files found
[ ] Design files found
[ ] Upload folders found
[ ] Provider accounts recorded
[ ] Archives created
[ ] Checksums recorded
[ ] Independent copy created
```

---

# 79. Mac Destination Checklist

```text id="mac-destination-checklist"
[ ] Password manager available
[ ] Git installed
[ ] GitHub access verified
[ ] MFA verified
[ ] Required runtimes installed
[ ] Code editor installed
[ ] Package managers installed
[ ] Provider CLIs installed where needed
[ ] Clean project folder created
[ ] Repository cloned
[ ] Branches verified
[ ] Tags verified
[ ] LFS verified
[ ] Environment references configured
[ ] Dependencies installed
[ ] Build attempted
[ ] Tests attempted
[ ] Main workflow checked
[ ] Documentation updated
[ ] Backup created
```

---

# 80. Codex Recovery Assignment

A Codex recovery task should instruct:

> Preservation is the priority. Begin in inspection-only mode. Do not reset, clean, force-push, upgrade, migrate, redesign, delete, or deploy. Inventory repositories, Git state, local-only work, databases, assets, secrets, tools, and providers. Prepare a preservation plan, then execute only approved reversible steps. Provide evidence for every recovered item.

Use `08-templates/CODEX_TASK_TEMPLATE.md` for the complete assignment.

---

# 81. Recovery Skill

The future Skill:

`recover-and-verify-repository`

should:

1. inspect repository state;
2. identify recovery risks;
3. preserve working state;
4. create backup evidence;
5. transfer branches and tags;
6. verify destination ownership;
7. create independent clone;
8. attempt build and tests;
9. document gaps;
10. update registers.

It should not automatically delete or rewrite the source.

---

# 82. Compact Recovery Record

```text id="compact-recovery-record"
PROJECT:
SOURCE:
DESTINATION:
OWNER:
STATUS:

REPOSITORY FOUND:
UNCOMMITTED WORK:
BRANCHES:
TAGS:
DATABASE:
ASSETS:
ARCHIVE:
GITHUB:
CLONE:
BUILD:
TESTS:
GAPS:
NEXT ACTION:
OLD DEVICE:
```

---

# 83. Full Recovery Record Template

```text id="full-recovery-template"
# [PROJECT] — REPOSITORY RECOVERY RECORD

Version:
Recovery ID:
Project ID:
Tier:
Status:
Owner:
Source Device:
Destination Device:
Recovery Lead:
Reviewer:
Task ID:
Change ID:
Backup ID:
Handoff ID:
Started:
Last Updated:

## Recovery Summary

## Scope

## Roles

## Preservation Freeze

## Source Device

## Source Accounts

## Project Inventory

## Repository Inventory

## Git State

## Uncommitted Work

## Untracked Files

## Stashes

## Branches

## Tags

## Submodules

## Git LFS

## Nested Repositories

## Local Databases

## File Storage

## Design Assets

## Documentation

## Environment Files

## Secrets

## Dependencies

## Development Tools

## Deployment

## Domains

## Provider Ownership

## Preservation Archive

## Archive Verification

## Git Bundle

## Destination Repository

## Remote Transfer

## Independent Clone

## Source Comparison

## Clean-Environment Setup

## Build and Tests

## Main Workflow

## Documentation Created

## Ownership Confirmation

## Access Review

## Credential Rotation

## Recovery Evidence

## Known Gaps

## Completion Decision

## Old Device Retention

## Old Device Cleanup

## Monitoring

## Follow-Up Tasks
```

---

# 84. Recovery Quality Test

A strong recovery allows Amo to answer:

- where the original source was;
- what was found;
- what existed only locally;
- what was uncommitted;
- which branches and tags existed;
- where data and designs lived;
- whether secrets were handled safely;
- whether Amo owns the destination;
- whether a clean clone works;
- whether build and tests were attempted;
- what remains broken;
- whether the old device may be cleaned.

If these answers depend on the source-device owner’s memory, recovery is incomplete.

---

# 85. Repository Recovery Failure Conditions

This protocol has failed when the process:

- begins with cleanup;
- assumes GitHub contains everything;
- ignores untracked files;
- ignores stashes;
- transfers only one branch;
- omits local databases or assets;
- commits secrets;
- changes architecture during preservation;
- marks recovery complete without a clean clone;
- removes old access too early;
- cleans the source device without explicit approval;
- leaves Amo dependent on another person’s account.

---

# 86. Final Recovery Rule

Repository recovery should convert uncertain local work into durable, Owner-controlled, independently usable project truth.

The final principle is:

> Freeze before changing, inventory before copying, preserve before cleaning, transfer every meaningful layer, verify from a clean environment, document every gap, and do not release the old source until Amo can continue without it.
