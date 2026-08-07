# AMO OS — BACKUP REGISTER

Version: 0.1  
Owner: Amo  
Authority: Central Backup and Recovery Record  
Primary Language: English  
Status: Active Draft  
Last Updated: 2026-08-04

## 1. Purpose

This register records every important backup created for Amo OS, its projects, repositories, databases, documents, configurations, credentials references, media, and operational records.

It exists to answer:

- What has been backed up?
- Which version or date was captured?
- Where is the backup stored?
- Who controls the backup?
- Is it encrypted?
- Has the backup been verified?
- Has restoration been tested?
- What is missing?
- When must the backup be refreshed?
- How quickly could the system be recovered?
- What should happen if the backup fails?

The purpose is to prevent:

- false confidence from untested copies;
- projects existing only on one device;
- backups missing databases or configuration;
- inaccessible archives;
- expired download links;
- unclear backup ownership;
- recovery failure during an emergency.

---

# 2. Relationship to the Backup Policy

`06-continuity/BACKUP_AND_RECOVERY_POLICY.md` defines:

- what should be backed up;
- criticality tiers;
- required copies;
- encryption;
- restoration expectations;
- retention;
- recovery principles.

`07-registers/BACKUP_REGISTER.md` records:

- the actual backup;
- its source;
- location;
- owner;
- status;
- verification;
- restore test;
- next required action.

The final rule is:

> The policy defines the standard. The register provides the evidence.

---

# 3. Core Backup Principle

A backup should not be treated as reliable merely because files were copied or synchronized.

A reliable backup must be:

- complete enough for its purpose;
- stored in an approved location;
- controlled by the Owner;
- protected appropriately;
- readable;
- verified;
- restorable;
- current enough to be useful.

The final principle is:

> A backup does not truly exist until the Owner can locate it, open it, verify it, and restore from it.

---

# 4. Scope

This register applies to:

- source-code repositories;
- Git history;
- databases;
- database schemas;
- file storage;
- project documents;
- Amo OS foundation documents;
- Agent specifications;
- Skill definitions;
- task records;
- decision logs;
- assumption logs;
- risk registers;
- financial ledgers;
- business rules;
- design-source files;
- media source files;
- deployment configuration;
- environment-variable references;
- provider configuration exports;
- domain and account records;
- recovery guides.

It should not contain real passwords, API keys, private keys, or recovery codes.

---

# 5. Backup Criticality Tiers

## Tier 0 — Critical Recovery Asset

Loss may threaten:

- ownership;
- financial integrity;
- production;
- access;
- project continuity;
- critical organizational knowledge.

Examples:

- production database;
- Git repositories;
- password-manager vault;
- domain ownership records;
- Amo OS authoritative repository;
- Atlas financial ledger.

## Tier 1 — Essential Project Asset

Loss would cause major delay or rework.

Examples:

- design-source files;
- project documentation;
- deployment configuration;
- customer records;
- business-rule files.

## Tier 2 — Important Working Asset

Useful and costly to recreate, but not immediately critical.

Examples:

- research;
- working exports;
- approved marketing assets;
- test datasets.

## Tier 3 — Replaceable Asset

May be recreated with limited cost.

Examples:

- temporary renders;
- caches;
- build outputs;
- downloaded dependencies.

---

# 6. Backup Types

## Full Backup

Captures the complete approved source.

## Incremental Backup

Captures changes since the previous backup.

## Differential Backup

Captures changes since the last full backup.

## Snapshot

Captures a system or database state at a particular point.

## Repository Mirror

Copies repository history, branches, and tags.

## Database Export

Logical or physical database backup.

## File Archive

Compressed or structured file package.

## Configuration Export

Captures provider, deployment, system, or application configuration.

## Offline Backup

Stored separately from internet-connected systems.

## Cloud Backup

Stored in an approved cloud provider.

## Local Working Copy

Convenient local copy, but not sufficient as the only backup.

## Recovery Package

Combines code, data, documentation, configuration references, and restoration instructions.

---

# 7. Backup Statuses

Every backup record should use one status.

## Planned

Required but not yet created.

## In Progress

Backup creation is underway.

## Created

Backup exists but has not been verified.

## Verification Pending

Basic integrity check remains incomplete.

## Verified

Backup opens and required contents were inspected.

## Restore Test Pending

Backup is verified but restoration has not been tested.

## Restore Tested

Successful restoration has been demonstrated.

## Partially Verified

Some contents passed, but gaps remain.

## Failed

Creation, verification, or restoration failed.

## Stale

Backup is too old for its required recovery purpose.

## Superseded

A newer verified backup replaced it.

## Retained for History

No longer current but intentionally preserved.

## Scheduled for Deletion

Retention period has ended and deletion is approved.

## Deleted

Backup was intentionally removed according to policy.

---

# 8. Backup IDs

Every material backup should receive a unique ID.

Recommended format:

```text
BKP-<PROJECT>-<YEAR>-<NUMBER>
```

Examples:

```text
BKP-AMOOS-2026-001
BKP-ATLAS-2026-003
BKP-CARWASH-2026-002
BKP-ORG-2026-004
```

For database-specific backups:

```text
BKP-ATLAS-DB-2026-001
```

Backup IDs must not be reused.

---

# 9. Mandatory Backup Fields

Every significant backup record should include:

## Backup ID

Unique identifier.

## Backup Name

Clear human-readable name.

## Project or System

Owning project or organizational system.

## Criticality

Tier 0–3.

## Backup Type

Full, snapshot, repository mirror, database export, and so on.

## Source

Original system, folder, repository, database, or provider.

## Source Version

Commit, tag, release, database timestamp, document version, or date.

## Created Date

When the backup was created.

## Created By

Human, Agent, automation, or provider.

## Primary Storage Location

Where the backup is stored.

## Secondary Storage Location

Independent additional location where required.

## Account Owner

Who controls the storage account.

## Encryption Status

Encrypted, provider-encrypted, unencrypted, or unknown.

## Access Classification

Public, Internal, Confidential, Highly Confidential, or Restricted.

## Status

Current backup status.

## Verification Method

How integrity was checked.

## Verification Result

Pass, partial, fail, or pending.

## Restore-Test Status

Not Required, Pending, Passed, Partial, or Failed.

## Restore-Test Date

When the restoration test occurred.

## Restore-Test Environment

Where the backup was tested.

## Retention Rule

How long it should be retained.

## Expiry or Review Date

When it should be refreshed, reviewed, or removed.

## Backup Owner

Who is responsible for keeping it valid.

## Next Required Action

Exact next step.

---

# 10. Optional Backup Fields

A record may also contain:

- size;
- file count;
- checksum;
- archive format;
- compression type;
- database format;
- storage region;
- version-control branch list;
- excluded files;
- known limitations;
- recovery time objective;
- recovery point objective;
- restoration duration;
- tool used;
- related incident;
- related task;
- related change;
- deletion approval;
- chain-of-custody notes.

---

# 11. Storage Location Standard

Storage locations should be recorded clearly enough to find the backup.

Strong example:

```text
Primary:
Owner-controlled Google Drive
/Amo OS Backups/Atlas/2026/08/BKP-ATLAS-2026-003
```

Weak example:

```text
In the cloud.
```

For local storage, record:

- device;
- volume;
- folder;
- encryption;
- owner.

Do not record secret credentials in the location field.

---

# 12. Independent Copy Rule

Tier 0 assets should normally have:

- one authoritative working source;
- one owner-controlled cloud or remote backup;
- one separate encrypted backup.

The separate backup should not depend entirely on the same:

- device;
- provider;
- account;
- synchronization system;
- person.

Example:

```text
Working source: GitHub
Cloud archive: Google Drive
Offline copy: Encrypted external SSD
```

---

# 13. Synchronization Versus Backup

Synchronization keeps locations similar.

Backup preserves recoverable history or copies.

A synchronized folder may copy:

- accidental deletion;
- corruption;
- ransomware;
- unwanted changes.

Therefore:

> Cloud synchronization alone must not automatically be classified as a verified backup.

The register should state whether version history and independent recovery exist.

---

# 14. Verification Levels

## V0 — Existence Only

The file or archive appears to exist.

Not sufficient for important backups.

## V1 — Readability Check

The archive opens and files can be listed.

## V2 — Content Verification

Required files, folders, branches, tables, or records are inspected.

## V3 — Functional Restoration Test

The system, repository, or data is restored in a safe environment and used successfully.

## V4 — Full Recovery Exercise

A complete recovery procedure is tested, including access, deployment, data, and documentation.

Tier 0 assets should eventually reach V3 or V4.

---

# 15. Backup Verification Checklist

A verification should inspect where applicable:

1. Does the file exist?
2. Can it be opened?
3. Is the archive corrupted?
4. Are expected folders included?
5. Is Git history included?
6. Are all branches and tags present?
7. Is the database export readable?
8. Are file-storage assets included?
9. Are configuration references included?
10. Is documentation included?
11. Are secrets excluded or secured?
12. Is the backup version identified?
13. Can the Owner access it?
14. Can it be restored?
15. Is the register updated?

---

# 16. Repository Backup Requirements

A repository backup should preserve:

- committed source code;
- full Git history;
- branches;
- tags;
- submodules;
- important Git LFS assets;
- issue or release exports where needed;
- setup documentation;
- dependency files;
- database migration files;
- deployment configuration references.

Verification may include:

```text
git clone
git status
git branch --all
git tag
dependency installation
build
test
```

Uncommitted local work requires separate handling before migration.

---

# 17. Database Backup Requirements

A database backup should identify:

- provider;
- project;
- environment;
- database name;
- schema version;
- backup time;
- export type;
- included schemas;
- storage objects;
- authentication configuration references;
- restoration procedure;
- verification query.

Verification should confirm:

- export opens;
- required tables exist;
- approximate record counts match;
- relationships remain intact;
- a test restoration succeeds;
- critical financial totals reconcile where applicable.

---

# 18. File Storage Backup Requirements

File-storage backups should identify:

- source bucket or folder;
- object count;
- total size;
- permissions;
- excluded content;
- checksum or inventory where practical;
- restoration mapping.

This is especially important for:

- customer uploads;
- tattoo-reference photos;
- generated designs;
- receipts;
- exports;
- project media.

---

# 19. Amo OS Foundation Backup Requirements

The Amo OS foundation backup should include:

- all approved policy documents;
- all operating protocols;
- all registers;
- all Agent specifications;
- all Skill definitions;
- document inventory;
- version manifest;
- change history;
- current state;
- active projects;
- project context packs;
- README;
- restoration and continuation guide.

A conversation export may support recovery but should not be the only backup.

---

# 20. Financial Backup Requirements

Financial backups should preserve:

- authoritative ledger;
- source transactions;
- reconciliations;
- formulas;
- adjustments;
- reports;
- currency information;
- date ranges;
- audit history;
- supporting documents.

Original records should remain distinguishable from corrected or adjusted records.

Financial backups should not rely only on formatted exports.

---

# 21. Design Backup Requirements

Design backups should preserve:

- editable-source files;
- components;
- assets;
- fonts references;
- linked media;
- exports;
- version notes;
- licenses where relevant.

A final PNG, JPG, PDF, or video is not a sufficient backup of an editable design project.

---

# 22. Video and Media Backup Requirements

Important media projects should include:

- original source images or footage;
- music or audio references;
- project file;
- editable timeline;
- graphics;
- fonts references;
- final exports;
- platform-specific exports;
- usage-rights information.

Temporary download links should not be treated as durable storage.

---

# 23. Configuration Backup Requirements

Configuration backups may include:

- environment-variable names;
- provider settings;
- deployment configuration;
- DNS records;
- domain settings;
- database policies;
- authentication rules;
- webhook mappings;
- scheduled jobs;
- build configuration.

Real secret values should remain in an approved secret or password manager.

The backup may record where they are stored.

---

# 24. Account and Ownership Recovery Records

For critical accounts, preserve:

- provider name;
- account owner;
- recovery email;
- MFA status;
- administrator list;
- billing owner;
- export method;
- support process;
- credential location reference.

Do not store passwords or recovery codes directly in this register.

---

# 25. Encryption Requirements

Backups containing Confidential, Highly Confidential, or Restricted data should use suitable protection.

Record:

- encryption type;
- provider encryption;
- device encryption;
- archive encryption;
- key ownership;
- key-recovery method.

Do not place the encryption key in the same unprotected location as the backup.

---

# 26. Checksum

Where useful, record a checksum such as:

- SHA-256.

A checksum helps detect corruption or unexpected modification.

Checksums are especially useful for:

- offline archives;
- transfer packages;
- release backups;
- database exports;
- evidence archives.

The checksum does not prove that the backup contains the correct files.

---

# 27. Recovery Point Objective

Recovery Point Objective, or RPO, describes how much recent work may be lost.

Examples:

- 24 hours;
- one week;
- before every production change;
- after every financial cycle;
- after every major document session.

Tier 0 systems should have stricter RPOs than replaceable working files.

---

# 28. Recovery Time Objective

Recovery Time Objective, or RTO, describes the target time to restore usable operation.

Examples:

- within four hours;
- within one day;
- before the next operational cycle;
- within three business days.

RTO should be realistic and tested.

---

# 29. Backup Frequency

Recommended starting guidance:

## Tier 0

- after every major change;
- daily where operational data changes frequently;
- before migration or deployment;
- monthly restore verification.

## Tier 1

- weekly;
- after meaningful changes;
- before handoff or release.

## Tier 2

- monthly or at project milestones.

## Tier 3

- optional or recreated when needed.

Project-specific policies may require stronger frequency.

---

# 30. Pre-Change Backup

A backup should be created before:

- production deployment;
- database migration;
- repository-history repair;
- large data import;
- permission restructuring;
- provider migration;
- destructive cleanup;
- account transfer;
- major financial correction.

The change record should link to the Backup ID.

---

# 31. Post-Change Backup

A new backup should be created after:

- verified production release;
- completed migration;
- major project milestone;
- corrected financial reconciliation;
- finalized Amo OS foundation package;
- completed repository recovery.

This captures the new known-good state.

---

# 32. Restore Testing

Restore testing should occur in a safe environment.

Possible environments:

- temporary local folder;
- clean development device;
- staging database;
- test Supabase project;
- isolated cloud project;
- temporary virtual machine.

Restore tests must not overwrite current production accidentally.

---

# 33. Restore-Test Evidence

Evidence may include:

- command output;
- screenshots;
- restored file list;
- build result;
- test result;
- record counts;
- reconciliation report;
- restored application URL;
- reviewer confirmation.

A successful archive extraction alone may not prove full system recovery.

---

# 34. Partial Backup

A backup should be marked Partially Verified when:

- source code is included but database is missing;
- database exists but storage assets are missing;
- files open but restoration is untested;
- one repository branch is absent;
- environment references are incomplete;
- documentation is outdated.

The register should state the exact gap.

---

# 35. Failed Backup

A failed backup should record:

- failure point;
- error;
- affected source;
- last known good backup;
- current exposure;
- retry plan;
- escalation level;
- next action.

Critical backup failure may create:

- N1 notification;
- P1 task;
- active risk;
- formal incident.

---

# 36. Stale Backup

A backup becomes stale when:

- required RPO has been exceeded;
- major changes occurred after creation;
- credentials or configuration changed;
- the project moved phases;
- a newer data model exists;
- restore instructions no longer match.

Stale backups may remain useful historically, but should not be presented as current recovery assets.

---

# 37. Backup Retention

Retention may use:

- latest copy;
- daily copies;
- weekly copies;
- monthly copies;
- milestone copies;
- annual archive;
- legal or financial retention period.

A simple starting model may be:

```text
Recent daily: 7 copies
Weekly: 4 copies
Monthly: 12 copies
Major milestone: retained until superseded and reviewed
```

Actual retention should match cost, risk, and legal needs.

---

# 38. Backup Deletion

Before deleting an important backup:

1. verify retention requirements;
2. confirm a newer valid backup exists;
3. verify the newer backup;
4. check legal, financial, and incident holds;
5. receive required approval;
6. record deletion;
7. securely erase where appropriate.

Critical backups should not be deleted merely to reduce storage without review.

---

# 39. Incident and Evidence Holds

Backups or evidence related to:

- active incident;
- dispute;
- financial discrepancy;
- security investigation;
- customer complaint;
- legal matter;
- audit;

should not be deleted until the hold is lifted by authorized authority.

---

# 40. Backup Ownership

Every backup must have one Backup Owner.

The Backup Owner is responsible for:

- ensuring creation;
- verifying status;
- scheduling restore tests;
- maintaining access;
- updating the register;
- escalating failure;
- approving refresh or replacement actions within authority.

For Tier 0 backups, Amo should retain final access.

---

# 41. Backup Access

Access should follow least privilege.

Possible access levels:

- Owner only;
- Owner and Backup Agent;
- project administrators;
- finance-restricted;
- security-restricted;
- incident-response-only.

Shared links should be avoided for critical archives unless tightly controlled and temporary.

---

# 42. Backup Transfer

When transferring backups:

- use approved encrypted channels;
- verify destination;
- verify file size;
- compare checksum where used;
- confirm recipient authority;
- remove temporary transfer copies;
- record completion.

Do not send critical backups through casual public links.

---

# 43. Device Migration Backup Set

Before migrating from the Windows environment to the Mac, create:

## Set A — Source Preservation

A complete archive of source project folders before modification.

## Set B — Git Recovery

Every repository with branches, tags, remotes, and uncommitted-change report.

## Set C — Databases

Exports and provider ownership records.

## Set D — Configuration References

Environment-variable names, provider settings, dependencies, and setup notes.

## Set E — Owner-Controlled Remote Copy

Repositories pushed to owner-controlled GitHub and archives stored in owner-controlled cloud storage.

## Set F — Independent Offline Copy

Encrypted copy stored separately.

Each set should receive one or more Backup IDs.

---

# 44. Recovery Package Standard

A complete project recovery package should contain:

```text
PROJECT_RECOVERY_PACKAGE/
├── SOURCE/
├── DATABASE/
├── STORAGE_ASSETS/
├── CONFIG_REFERENCE/
├── DOCUMENTATION/
├── DESIGNS/
├── BACKUP_MANIFEST.md
├── RESTORE_GUIDE.md
├── KNOWN_GAPS.md
└── CHECKSUMS.txt
```

The exact structure may vary by project.

---

# 45. Backup Manifest

Each major archive should contain a manifest.

Recommended fields:

```text
Backup ID:
Project:
Created:
Source version:
Contents:
Excluded:
Known gaps:
Encryption:
Checksum:
Restore instructions:
Required tools:
Credential references:
Owner:
```

The manifest should exist inside the backup and in the central register where practical.

---

# 46. Central Register Summary

Recommended table:

| Backup ID | Project/System | Type | Tier | Source Version | Primary Location | Secondary Location | Status | Restore Test | Owner | Next Review |
|---|---|---|---|---|---|---|---|---|---|---|

---

# 47. Full Backup Record Template

```text
Backup ID:
Backup name:
Project or system:
Criticality:
Backup type:
Status:

Source:
Source environment:
Source version:
Source owner:
Created:
Created by:

Primary location:
Primary account owner:
Secondary location:
Secondary account owner:
Offline location:

Data classification:
Encryption:
Credential or key reference:
Archive format:
Size:
File or record count:
Checksum:

Included:
Excluded:
Known gaps:

Verification level:
Verification method:
Verification date:
Verified by:
Verification result:

Restore-test status:
Restore-test date:
Restore-test environment:
Restore duration:
Restore evidence:
Restored by:
Review result:

RPO:
RTO:
Retention:
Expiry or refresh date:
Backup owner:

Related task:
Related change:
Related risk:
Related incident:

Next required action:
Last updated:
Notes:
```

---

# 48. Compact Backup Record

For a lower-risk backup:

```text
Backup ID:
Source:
Location:
Created:
Owner:
Status:
Verified:
Restore tested:
Refresh by:
Known gap:
Next action:
```

Tier 0 backups should normally use the full record.

---

# 49. Initial Backup Register

The following records represent known backup requirements.

They should not be marked as created until real files exist and have been verified.

---

## BKP-AMOOS-2026-001 — Amo OS Foundation v1 Package

### Project or System

Amo OS.

### Criticality

Tier 0.

### Backup Type

Full document archive and repository snapshot.

### Status

Planned.

### Source

Current Amo OS foundation documents created in conversation.

### Required Contents

- Constitution;
- global instructions;
- user profile;
- goals and vision;
- current state;
- approval and decision policies;
- economic policy;
- organizational standards;
- project and Agent governance;
- operating protocols;
- central registers;
- future templates;
- document inventory;
- README;
- version manifest.

### Primary Location

Owner-controlled GitHub repository or secure document repository.

### Secondary Location

Owner-controlled cloud storage.

### Offline Location

Encrypted external storage after verified destination setup.

### Verification Requirement

- every approved document present;
- filenames consistent;
- index complete;
- documents readable;
- repository clone succeeds;
- archive opens.

### Restore-Test Requirement

Reconstruct the foundation in a clean folder and verify document links and inventory.

### Backup Owner

Amo.

### Next Required Action

Complete the planned foundation inventory, export all documents, and package Foundation v1.

---

## BKP-ATLAS-2026-001 — Atlas Source Repository Preservation

### Project or System

Atlas.

### Criticality

Tier 0.

### Backup Type

Source archive and Git repository mirror.

### Status

Planned.

### Source

Current Windows development environment and any existing remote repository.

### Required Contents

- complete project folder;
- `.git` directory;
- branch list;
- tags;
- remote list;
- uncommitted-change report;
- dependency files;
- setup documents;
- migrations;
- nonsecret configuration references.

### Primary Location

Owner-controlled GitHub.

### Secondary Location

Encrypted project archive in owner-controlled cloud storage.

### Offline Location

Encrypted external storage.

### Verification Requirement

- repository clones;
- branches and history exist;
- source builds or known failure is documented;
- local-only changes are preserved.

### Backup Owner

Amo; later Backup and Recovery Agent.

### Next Required Action

Perform source-machine inventory before changing or deleting anything.

---

## BKP-ATLAS-DB-2026-001 — Atlas Database Export

### Project or System

Atlas.

### Criticality

Tier 0.

### Backup Type

Database export and schema snapshot.

### Status

Planned.

### Source

Current Atlas database provider, to be verified.

### Required Contents

- schema;
- tables;
- migrations;
- functions;
- access policies;
- relevant storage references;
- record counts;
- export timestamp.

### Verification Requirement

- export opens;
- core tables exist;
- sample records are readable;
- financial totals can be compared;
- test restoration succeeds.

### Known Risk

Current database ownership, provider, and condition are unverified.

### Next Required Action

Identify provider account and create an export before schema or migration work.

---

## BKP-UNIVERSE-2026-001 — Alireza Universe Recovery Package

### Project or System

Alireza Universe.

### Criticality

Tier 1.

### Status

Planned.

### Required Contents

- repository;
- database;
- designs;
- project definition;
- role and permission rules;
- deployment settings;
- current known gaps.

### Next Required Action

Verify whether a repository and database currently exist.

---

## BKP-CARWASH-2026-001 — Morteza Carwash Recovery Package

### Project or System

Morteza Carwash.

### Criticality

Tier 1.

### Status

Planned.

### Required Contents

- repository;
- database;
- customer and operational records;
- export logic;
- receipt templates;
- designs;
- deployment configuration;
- owner guide.

### Next Required Action

Inventory existing project files and data sources.

---

## BKP-TARANE-2026-001 — Tarane Recovery Package

### Project or System

Tarane.

### Criticality

Tier 1.

### Status

Planned.

### Required Contents

- repository;
- database;
- design files;
- question flows;
- marketplace rules;
- generation prompts;
- private-image handling rules;
- deployment configuration;
- current project state.

### Privacy Requirement

Customer and reference images must be access-controlled and separated from general backups.

### Next Required Action

Verify what implementation and data currently exist.

---

## BKP-ORG-2026-001 — Critical Account Inventory

### Project or System

Amo OS Organization.

### Criticality

Tier 0.

### Backup Type

Ownership and recovery record.

### Status

Planned.

### Required Contents

- GitHub account ownership;
- email accounts;
- database providers;
- deployment providers;
- domains;
- cloud storage;
- billing accounts;
- administrator list;
- MFA status;
- credential-location references.

### Restriction

No real passwords, keys, or recovery codes inside the register.

### Next Required Action

Create the account inventory during post-environment-verification setup.

---

## BKP-ORG-2026-002 — Encrypted Offline Master Backup

### Project or System

Amo OS Organization.

### Criticality

Tier 0.

### Backup Type

Offline encrypted full recovery archive.

### Status

Planned.

### Required Contents

- Amo OS Foundation;
- repository mirrors;
- database exports;
- account inventory;
- critical documentation;
- recovery guides;
- financial backups;
- project manifests.

### Storage

Encrypted external SSD or equivalent independent storage.

### Verification Requirement

- archive opens;
- checksums pass where used;
- sample project restoration succeeds;
- Owner can access encryption credentials through approved recovery process.

### Next Required Action

Prepare after verified development-environment setup and first repository recovery.

---

# 50. Backup Review Workflow

```text
Collect all required backup sources
→ classify criticality
→ create backup
→ register storage locations
→ verify integrity
→ test restoration where required
→ record gaps
→ assign next refresh
→ monitor failure and staleness
→ supersede or retain according to policy
```

---

# 51. Backup Dashboard Views

## Owner View

Show:

- Tier 0 backups;
- failed or stale backups;
- backups without restore tests;
- current recovery gaps;
- decisions requiring approval.

## Project View

Show:

- project repositories;
- database backups;
- storage assets;
- last known good version;
- next refresh;
- known gaps.

## Auditor View

Show:

- claimed backups without evidence;
- single-location backups;
- missing encryption;
- overdue restore tests;
- stale recovery guides;
- deletion without approval.

## Incident View

Show:

- last known good backup;
- recovery time;
- verification result;
- restoration instructions;
- incident hold.

---

# 52. Backup Notifications

Notification levels should follow `05-operations/NOTIFICATION_POLICY.md`.

Examples:

## N0 or N1

- last viable Tier 0 backup is corrupted;
- production data is being lost without backup;
- Owner access to all recovery copies is lost.

## N2

- restore test failed;
- critical backup is stale;
- backup ownership requires correction.

## N3

- backup created and verified;
- routine restore test passed.

## N4

- normal automated backup succeeded and no action is required.

---

# 53. Backup Metrics

Useful metrics include:

- Tier 0 coverage;
- verified backup percentage;
- restore-tested percentage;
- stale backups;
- failed backups;
- average backup age;
- restoration duration;
- backups stored in one location only;
- projects without recovery packages;
- recovery-point compliance;
- recovery-time compliance.

The number of backup files alone is not a useful success metric.

---

# 54. Backup and Recovery Agent

The future Backup and Recovery Agent may:

- maintain this register;
- detect stale backups;
- prepare backup tasks;
- verify archives;
- coordinate restore tests;
- identify missing Tier 0 coverage;
- prepare recovery summaries.

It may not:

- delete critical backups;
- overwrite the only valid copy;
- expose encryption material;
- remove historical backups under incident hold;
- claim restoration success without evidence.

---

# 55. Backup Verification Skill

The shared Skill:

`verify-backup-package`

should:

1. identify backup purpose;
2. compare contents against requirements;
3. check readability;
4. inspect source version;
5. confirm owner access;
6. verify encryption and location;
7. test restoration where required;
8. record evidence;
9. identify gaps;
10. update this register.

---

# 56. Pre-environment-verification Backup Status

Before source systems and verified backup destinations are accessible:

- backup requirements may be recorded;
- migration checklists may be prepared;
- storage architecture may be designed;
- records must remain Planned;
- actual files must not be claimed as backed up;
- restore status must not be marked Passed.

The most important current backup risk is that the Amo OS foundation and some project work may still exist primarily in conversation or another person’s environment.

---

# 57. Immediate Foundation Action

The first real backup action for Amo OS should be:

1. create the complete Foundation v1 file inventory;
2. export every approved document;
3. use consistent filenames;
4. create a README and manifest;
5. store it in owner-controlled cloud storage;
6. place it under version control;
7. create an archive;
8. verify that the archive opens;
9. create an independent copy;
10. update `BKP-AMOOS-2026-001`.

---

# 58. Backup Register Review

The register should be reviewed:

- weekly for active Tier 0 gaps;
- monthly for restore status;
- before major migration;
- before deployment;
- after major project changes;
- after incidents;
- during project handoff;
- before cancelling storage providers.

---

# 59. Backup Register Failure Conditions

This register has failed when:

- backup status is claimed without evidence;
- Tier 0 assets have no registered backup;
- backups exist in only one location;
- the Owner cannot access them;
- restoration has never been tested;
- stale backups are presented as current;
- database or configuration is missing;
- temporary links are treated as durable storage;
- backup deletion is unrecorded;
- an incident occurs and no last known good version can be identified.

---

# 60. Final Backup Rule

Amo OS should never discover during an emergency that its backups were incomplete, inaccessible, or imaginary.

The final principle is:

> Back up the complete system, store it independently, verify it before trusting it, test recovery before needing it, and always know the last safe state.
