# AMO OS — BACKUP AND RECOVERY POLICY

Version: 0.1  
Owner: Amo  
Authority: Foundational Continuity and Security Policy  
Primary Language: English

## 1. Purpose

This policy defines how Amo OS protects, backs up, restores, verifies, and transfers critical information and systems.

It applies to:

- source code;
- project documents;
- databases;
- customer records;
- financial records;
- designs;
- media assets;
- Agent definitions;
- Skills;
- decisions;
- credentials;
- deployment settings;
- cloud accounts;
- local devices;
- connected services;
- operational history.

The purpose is to ensure that no critical project, account, or organizational capability is lost because of:

- device failure;
- theft;
- hacking;
- accidental deletion;
- software corruption;
- account suspension;
- provider shutdown;
- forgotten credentials;
- human error;
- Agent error;
- failed deployment;
- damaged database;
- loss of one team member;
- loss of access to another person’s computer.

---

# 2. Core Continuity Principle

No critical system may depend on:

- one device;
- one account;
- one cloud provider;
- one person;
- one AI platform;
- one repository;
- one untested backup;
- one undocumented process.

Every critical source of truth must have:

1. A live operational source;
2. A secure cloud backup;
3. An owner-controlled offline backup;
4. A documented restoration method;
5. A verified recovery test;
6. A responsible owner;
7. A backup status record.

A backup that has never been tested is not considered reliable.

---

# 3. Backup Classification

Every asset must be classified by importance.

## Tier 0 — Critical Survival Assets

Loss could destroy or seriously damage the organization.

Examples:

- source-code repositories;
- production databases;
- financial ledgers;
- account-recovery information;
- password-manager recovery data;
- Agent and Skill specifications;
- legal ownership records;
- deployment configuration;
- critical business rules;
- customer transaction records;
- encryption keys;
- domain ownership access.

Required protection:

- frequent cloud backup;
- encrypted offline backup;
- integrity verification;
- tested restoration;
- restricted access;
- documented emergency procedure.

## Tier 1 — Essential Operational Assets

Loss would significantly delay projects or operations.

Examples:

- project documents;
- design systems;
- Figma files;
- media assets;
- current specifications;
- task records;
- research;
- customer-support documentation;
- deployment guides;
- test data;
- analytics configuration.

Required protection:

- versioned cloud backup;
- periodic offline backup;
- restoration instructions;
- ownership record.

## Tier 2 — Reproducible Working Assets

Useful, but replaceable with reasonable effort.

Examples:

- generated previews;
- temporary exports;
- draft content;
- intermediate design files;
- development caches;
- test builds;
- temporary reports.

Required protection:

- cloud or project backup when useful;
- limited retention;
- no unnecessary long-term storage.

## Tier 3 — Disposable Assets

Can be safely recreated.

Examples:

- cache folders;
- dependency folders;
- build artifacts;
- temporary downloads;
- duplicate exports;
- nonessential generated files.

These should normally be excluded from backup.

---

# 4. The 3-2-1-1 Backup Principle

Critical assets should follow an expanded backup model:

- **3 copies** of important data;
- stored on at least **2 different types of storage**;
- with at least **1 copy stored separately from the main device**;
- and **1 encrypted offline or immutable copy**.

Example:

```text
1. Live project on MacBook
2. Private GitHub and secure cloud storage
3. Encrypted external drive stored separately
4. Optional immutable or version-locked cloud snapshot
```

The organization should avoid storing every backup under the same account or provider.

---

# 5. Required Backup Locations

## Live Operational Source

The current active source used by the project.

Examples:

- GitHub repository;
- production Supabase database;
- Figma project;
- approved accounting system;
- Google Drive project folder.

## Owner-Controlled Cloud Backup

Recommended services may include:

- GitHub;
- Google Drive;
- Dropbox;
- encrypted cloud storage;
- database-provider backups;
- deployment-provider exports.

Cloud backups must remain under owner-controlled accounts wherever possible.

## Owner-Controlled Offline Backup

An encrypted external drive, encrypted storage device, or protected offline archive.

The offline copy should not remain permanently connected to the main computer.

## Optional Independent Provider Backup

High-value assets may also be backed up to a second cloud provider to reduce provider dependency.

---

# 6. Owner-Controlled Backup Structure

The recommended archive structure is:

```text
Amo-OS-Backup/
├── 00-governance/
│   ├── constitution/
│   ├── policies/
│   └── decision-logs/
├── 01-projects/
│   ├── atlas/
│   ├── alireza-universe/
│   ├── morteza-carwash/
│   └── tarane-tattoo/
├── 02-agents/
├── 03-skills/
├── 04-financial/
├── 05-databases/
├── 06-design-and-media/
├── 07-deployments/
├── 08-access-and-recovery/
├── 09-incident-records/
└── 10-restoration-guides/
```

Each project backup should include:

```text
project-name/
├── repository/
├── database/
├── project-documents/
├── environment-guide/
├── design-assets/
├── deployment-record/
├── agent-and-skill-versions/
├── test-results/
├── known-limitations/
└── recovery-guide/
```

---

# 7. Source-Code Backup

GitHub or another owner-controlled Git repository is the primary code source.

## Required Code Protections

- private repository where appropriate;
- two-factor authentication;
- protected main branch;
- version history;
- regular commits;
- tagged releases;
- documented remote origin;
- offline repository export;
- recovery instructions;
- no secrets committed.

## Backup Frequency

Source code should be pushed after:

- meaningful feature completion;
- major fixes;
- database migration changes;
- release preparation;
- important documentation changes;
- Agent or Skill updates.

Critical uncommitted work should not remain on one computer for extended periods.

## Repository Export

Periodically create a full repository backup using:

```bash
git clone --mirror <repository-url>
```

or an equivalent owner-controlled export.

The export should include:

- branches;
- tags;
- commit history;
- repository configuration notes.

---

# 8. Database Backup

Every production or important development database must have:

- schema backup;
- data backup;
- migration history;
- storage-file backup where relevant;
- permission-policy backup;
- restoration instructions.

## Database Backup Types

### Structural Backup

Includes:

- schema;
- migrations;
- indexes;
- functions;
- triggers;
- policies;
- roles;
- extensions.

### Operational Data Backup

Includes:

- user records;
- transactions;
- content;
- application state;
- project records.

### Storage Backup

Includes:

- uploaded files;
- images;
- videos;
- generated documents;
- attachments.

## Database Backup Frequency

The required frequency depends on activity:

### High-Activity or Financial Systems

- daily automated backup;
- additional backup before major migrations;
- backup before financial-period closure;
- backup before major releases.

### Medium-Activity Systems

- daily or several times per week.

### Low-Activity Systems

- weekly;
- immediately after important updates.

## Migration Safety

Before a destructive or structural migration:

1. create a verified backup;
2. document expected changes;
3. test on nonproduction data;
4. confirm rollback path;
5. record migration version;
6. verify data after migration.

---

# 9. Financial Backup

Financial records must receive the highest backup protection.

Required financial backups include:

- approved ledger;
- transaction history;
- debt register;
- project budgets;
- income records;
- expense records;
- account balances;
- reconciliation reports;
- adjustment history;
- financial decisions.

## Financial Backup Rules

- use encrypted storage;
- preserve historical versions;
- do not overwrite prior periods silently;
- maintain audit trails;
- separate exports by date;
- verify totals after export;
- retain recovery documentation.

## Financial Backup Naming

Example:

```text
financial-ledger_2026-08-03_verified.xlsx
```

or:

```text
financial-ledger_2026-08-03_verified.csv
```

The authoritative ledger should remain clearly identified.

---

# 10. Design and Media Backup

Design and media assets may contain significant intellectual property.

Protect:

- Figma source files;
- Photoshop files;
- 3D project files;
- raw photos;
- edited photos;
- raw footage;
- final videos;
- brand assets;
- fonts licensed for use;
- design systems;
- exported UI assets;
- marketing campaigns.

## Design Backup Rules

- preserve editable source files;
- preserve final exports;
- preserve usage rights or licenses;
- record software versions when compatibility matters;
- store references separately from original work;
- include design-system documentation;
- avoid depending only on one cloud design provider.

---

# 11. Agent and Skill Backup

Every Agent and Skill must be exportable.

Back up:

- Agent specification;
- mission;
- tools;
- memory rules;
- metrics;
- evaluation history;
- prompts;
- configuration;
- Skill folders;
- tests;
- examples;
- adapters;
- changelogs;
- registry entries.

## AI-Provider Independence

Agent and Skill definitions should be stored in ordinary files and repositories, not only inside:

- one GPT configuration;
- one ChatGPT Project;
- one Codex environment;
- one provider dashboard.

The organization should be able to recreate them elsewhere.

---

# 12. Credential and Recovery Backup

Passwords, seed phrases, recovery codes, API keys, and private tokens require separate treatment.

## Approved Storage

Use:

- trusted password manager;
- encrypted offline recovery archive;
- secure hardware storage where appropriate;
- provider secret managers;
- secure deployment environment variables.

## Prohibited Storage

Do not store real secrets in:

- GitHub;
- markdown files;
- chats;
- screenshots;
- ordinary notes;
- unencrypted Drive files;
- public task managers;
- Agent memory;
- Skill files.

## Recovery Package

The owner should maintain an encrypted emergency access package containing:

- password-manager recovery information;
- two-factor recovery codes;
- critical account list;
- domain registrar information;
- GitHub recovery details;
- cloud-provider recovery details;
- deployment-provider access;
- database-provider access;
- device recovery instructions.

The package should not contain unencrypted secrets.

---

# 13. Backup Frequency Standard

## Continuous or Event-Based

Perform after:

- code commits;
- database updates;
- major document approvals;
- financial changes;
- Agent or Skill version changes;
- important design revisions.

## Daily

Recommended for:

- active commercial projects;
- financial ledgers;
- active production databases;
- project status;
- operational logs.

## Weekly

Recommended for:

- full project archives;
- Agent and Skill registries;
- governance files;
- design archives;
- deployment records;
- connected-tool exports.

## Monthly

Recommended for:

- full encrypted offline archive;
- complete restoration snapshot;
- subscription and access inventory;
- account-ownership verification;
- recovery-guide review.

## Before High-Risk Changes

Mandatory before:

- production deployment;
- destructive migration;
- security changes;
- permission restructuring;
- major architecture change;
- device migration;
- account transfer;
- bulk data import;
- bulk deletion.

---

# 14. Backup Status Labels

Every backup should use one of these statuses:

- Created;
- Verified;
- Verification Failed;
- Restoration Tested;
- Outdated;
- Corrupted;
- Superseded;
- Archived;
- Expired.

A backup is not trusted until it is at least marked:

**Verified**

Critical backups should periodically reach:

**Restoration Tested**

---

# 15. Integrity Verification

A backup must be checked for:

- file completeness;
- readable format;
- correct archive size;
- encryption status;
- database-export success;
- repository history;
- required documentation;
- corrupted files;
- missing assets.

Where practical, use:

- checksums;
- database validation;
- test extraction;
- repository cloning;
- sample-file opening;
- automated verification scripts.

## Verification Record

Each verification should record:

- backup ID;
- source;
- date;
- verifier;
- result;
- missing items;
- next action.

---

# 16. Recovery Testing

Critical systems must receive periodic restoration tests.

A recovery test should prove that:

- the backup can be opened;
- the repository can be cloned;
- dependencies can be installed;
- the database can be restored;
- environment variables can be configured;
- essential assets exist;
- the application can start;
- important workflows still function.

## Recovery Test Environment

Restoration tests should occur in:

- a separate folder;
- a clean machine;
- a temporary environment;
- a staging database;
- an isolated test environment.

Do not test restoration by damaging the live system.

---

# 17. Recovery Time Objectives

Each system should define a target recovery time.

## Critical Systems

Examples:

- finance;
- production databases;
- Atlas;
- access systems.

Suggested target:

- recovery plan available immediately;
- essential operation restored within hours where practical.

## Important Projects

Suggested target:

- restoration within one working day.

## Noncritical Systems

Suggested target:

- restoration within several days.

The exact target should be recorded per project.

---

# 18. Recovery Point Objectives

Each project should define how much recent data loss is acceptable.

Examples:

## Financial-Critical Systems

Maximum acceptable loss:

- near zero;
- last confirmed transaction at minimum.

## Active Commercial Systems

Maximum acceptable loss:

- several hours to one day, depending on usage.

## Low-Activity Projects

Maximum acceptable loss:

- several days may be acceptable.

Backup frequency must match the acceptable loss window.

---

# 19. Recovery Authority

## Owner

May authorize:

- emergency restoration;
- provider transfer;
- use of offline credentials;
- restoration of financial systems;
- major rollback;
- replacement of compromised infrastructure.

## Chief Agent

May:

- detect incidents;
- recommend restoration;
- prepare recovery;
- pause workflows;
- isolate affected systems;
- create copies;
- preserve evidence;
- execute reversible recovery steps within authority.

## Project Manager

May:

- restore development environments;
- restore nonproduction systems;
- coordinate repository recovery;
- request database restoration.

## Restricted Recovery

Restoration involving:

- production finance;
- customer data;
- identity data;
- major public systems;
- access credentials;

must follow owner approval rules.

---

# 20. Incident Recovery Sequence

When loss or corruption is detected:

```text
Detect
→ Contain
→ Preserve evidence
→ Identify affected systems
→ Stop unsafe automation
→ Select verified backup
→ Prepare isolated restoration
→ Validate restored system
→ Approve production recovery
→ Restore
→ Monitor
→ Document incident
→ Update policies and Skills
```

The organization must not rush directly into restoration without confirming the cause.

A compromised backup could reintroduce the same problem.

---

# 21. Hacking or Account Compromise

When compromise is suspected:

1. isolate affected systems;
2. revoke suspicious sessions;
3. rotate exposed credentials;
4. preserve logs;
5. stop affected Agents or automation;
6. verify backups;
7. identify data exposure;
8. notify the owner;
9. restore only from trusted sources;
10. document the incident;
11. improve security controls.

Do not delete evidence before investigation.

---

# 22. Device Loss or Theft

When a device is lost or stolen:

1. revoke active sessions;
2. remotely lock or erase when available;
3. rotate important credentials;
4. inspect account activity;
5. restore on a clean device;
6. confirm backups;
7. verify no secret was stored unencrypted;
8. document the incident.

Critical files should not remain accessible on an unlocked device.

---

# 23. Provider Failure

A provider may:

- suspend access;
- change pricing;
- remove a feature;
- close;
- lose data;
- become unreliable.

Every critical provider should have an exit plan.

The plan should include:

- data export;
- alternative provider;
- migration steps;
- compatibility information;
- ownership confirmation;
- expected migration cost;
- estimated recovery time.

No critical capability should remain impossible to move.

---

# 24. AI Platform Loss

If ChatGPT, Codex, Claude, or another AI platform becomes unavailable, Amo OS must retain:

- governance documents;
- User Profile;
- Goals and Vision;
- project files;
- Agent specifications;
- Skills;
- prompts;
- registries;
- decision logs;
- code;
- documentation;
- recovery instructions.

The organization should be reproducible with another compatible model or platform.

---

# 25. Backup Before Device Migration

Before moving to a new Mac, computer, or server:

1. inventory all projects;
2. confirm Git status;
3. push all important code;
4. export databases;
5. export project documents;
6. export design files;
7. save environment-variable names;
8. back up credentials securely;
9. create an offline archive;
10. verify the archive;
11. prepare installation instructions;
12. test at least one restored project.

Only then should the old device be wiped or abandoned.

---

# 26. Retention Policy

Backups should not be kept forever without structure.

Recommended retention:

## Daily Backups

Keep:

- latest 7–14 daily versions.

## Weekly Backups

Keep:

- latest 8–12 weekly versions.

## Monthly Backups

Keep:

- latest 12 monthly versions.

## Major Releases

Keep permanently or long term:

- production launches;
- major financial periods;
- important migrations;
- major Agent or Skill versions;
- project closure archives.

Retention may vary based on legal, financial, and operational needs.

---

# 27. Backup Encryption

Sensitive backups must be encrypted.

This includes:

- financial data;
- customer data;
- credentials;
- private business strategy;
- identity data;
- private communications;
- production databases.

Encryption keys must be recoverable by the owner but not stored beside the encrypted backup in plain text.

---

# 28. Access Control

Backup access should follow least privilege.

## Owner

Access to all required emergency backups.

## Chief Agent

Access only through approved tools and policies.

## Project Managers

Access only to relevant project backups.

## Team Members

Access only to the minimum required project materials.

## External Contributors

No access to full organizational archives unless explicitly approved.

Backup downloads and restorations should be logged when possible.

---

# 29. Backup Register

A central file named:

```text
BACKUP_REGISTER.md
```

should record every important backup.

Recommended fields:

| Backup ID | System | Tier | Date | Location | Encrypted | Verified | Restore Tested | Owner | Next Review |
|---|---|---|---|---|---|---|---|---|---|

Example:

| Backup ID | System | Tier | Date | Location | Encrypted | Verified | Restore Tested | Owner | Next Review |
|---|---|---|---|---|---|---|---|---|---|
| BK-ATLAS-001 | Atlas repository | Tier 0 | 2026-08-03 | GitHub + offline drive | Yes | Yes | No | Amo | 2026-08-10 |

---

# 30. Recovery Guide Requirement

Every critical project must include:

```text
RECOVERY_GUIDE.md
```

It should explain:

- what the project is;
- where backups exist;
- required accounts;
- how to restore source code;
- how to restore database;
- how to restore uploaded assets;
- how to configure secrets;
- how to deploy;
- how to verify the restored system;
- what to do if restoration fails;
- who may approve final recovery.

It should be understandable to a competent person who did not originally build the project.

---

# 31. Beginner Recovery Guide

Every completed project should also include:

```text
START_HERE_RECOVERY_GUIDE.md
```

This should explain in simple language:

- what was backed up;
- where it is;
- what not to delete;
- what accounts are needed;
- which buttons or commands to use;
- how to know the restoration worked;
- when to stop and ask for help.

The guide should avoid assuming advanced technical knowledge.

---

# 32. Recovery Priority Order

During a major organizational failure, restore in this order:

1. Owner access and credentials;
2. Governance and recovery instructions;
3. Financial records;
4. Source-code repositories;
5. Production databases;
6. Security and permissions;
7. Active commercial projects;
8. Customer-facing systems;
9. Agents and Skills;
10. Design, media, and lower-priority archives.

The exact order may change according to incident severity.

---

# 33. Backup Failure Policy

When a backup fails:

- report the failure immediately;
- identify what was not protected;
- estimate exposure;
- retry using an approved method;
- use an alternate provider where necessary;
- do not claim backup completion;
- update the Backup Register;
- create an incident record for repeated failures.

Repeated backup failure is a serious organizational risk.

---

# 34. Automation Requirements

Backup automation should be used where practical.

Automation may include:

- scheduled database exports;
- repository mirroring;
- cloud synchronization;
- encrypted archive creation;
- checksum verification;
- backup-failure notifications;
- retention cleanup;
- periodic restore tests.

Automation must include:

- logs;
- alerts;
- owner visibility;
- error handling;
- controlled access;
- manual fallback.

---

# 35. Backup Cost Policy

Backup protection should be proportional to value and risk.

Use:

- free provider backups;
- GitHub;
- cloud storage already owned;
- open-source backup tools;
- low-cost encrypted storage;
- internal automation.

Paid backup tools may be justified when they provide:

- reliable automation;
- stronger security;
- faster restoration;
- immutable backups;
- compliance support;
- lower operational risk.

The organization should not save money by leaving critical systems unprotected.

---

# 36. Project Closure Backup

Before closing or pausing a project:

- export code;
- export database;
- export designs;
- preserve decisions;
- preserve Agent and Skill versions;
- record financial state;
- remove unnecessary access;
- create final recovery guide;
- create final archive;
- verify the archive.

A closed project should remain recoverable if future opportunity appears.

---

# 37. Backup and Recovery Audit

Internal Audit should periodically ask:

- Are all Tier 0 systems backed up?
- Are backups encrypted?
- Are backups verified?
- Have restorations been tested?
- Does the owner control access?
- Are recovery guides current?
- Are there single points of failure?
- Are any files still only on another person’s computer?
- Are any credentials undocumented?
- Are any providers impossible to leave?
- Are any Agents or Skills stored only inside one platform?

The audit should produce:

- findings;
- severity;
- affected systems;
- correction;
- owner;
- deadline;
- verification result.

---

# 38. Final Continuity Rule

Amo OS should assume that devices fail, providers change, accounts are lost, people become unavailable, and software eventually breaks.

Continuity must therefore be designed, not hoped for.

The final principle is:

> Nothing critical is truly owned until it is backed up, documented, recoverable, and controlled by the owner.