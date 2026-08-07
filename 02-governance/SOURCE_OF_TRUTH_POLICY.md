# AMO OS — SOURCE OF TRUTH POLICY

Version: 0.1  
Owner: Amo  
Authority: Foundational Knowledge Governance Policy  
Primary Language: English

## 1. Purpose

This policy defines where important information must live, which source has authority when information conflicts, and how Amo OS should preserve reliable organizational memory.

It applies to:

- projects;
- code;
- business rules;
- financial records;
- decisions;
- Agents;
- Skills;
- designs;
- customer data;
- credentials;
- backups;
- plans;
- reports;
- conversations;
- temporary working notes.

The purpose is to prevent:

- memory loss;
- duplicate documents;
- outdated instructions;
- conflicting project rules;
- forgotten decisions;
- reliance on one chat;
- reliance on one device;
- reliance on one provider;
- accidental use of incorrect information.

---

# 2. Core Principle

Every important type of information must have one clearly defined authoritative location.

That location is the **Source of Truth**.

Other copies may exist for:

- backup;
- reference;
- reporting;
- convenience;
- export;
- recovery.

However, those copies must not silently become competing authorities.

When two sources conflict, Amo OS must:

1. identify the conflict;
2. determine the official source;
3. verify which information is newer and approved;
4. correct or archive the weaker source;
5. record important changes.

---

# 3. Source-of-Truth Hierarchy

The general authority order is:

```text
Owner-approved governance
→ Approved project documents
→ Controlled operational systems
→ Version-controlled implementation
→ Verified reports and exports
→ Working notes
→ Conversations and temporary memory
```

This hierarchy may vary by information type.

For example:

- GitHub is authoritative for code;
- the approved financial ledger is authoritative for money;
- the Decision Log is authoritative for approved decisions;
- the Project Definition is authoritative for project scope;
- a chat message is not automatically authoritative when it conflicts with an approved file.

---

# 4. Foundational Governance Sources

The following files form the highest organizational policy layer:

```text
AMO_OS_CONSTITUTION.md
GLOBAL_ASSISTANT_INSTRUCTIONS.md
APPROVAL_MATRIX.md
DECISION_POLICY.md
PROJECT_LIFECYCLE.md
PROJECT_CLASSIFICATION.md
AGENT_CREATION_STANDARD.md
SKILL_CREATION_STANDARD.md
SOURCE_OF_TRUTH_POLICY.md
```

## Governance Authority Rule

Lower-level Agents, Skills, project files, prompts, and workflows must not contradict foundational governance.

When a conflict appears:

1. foundational policy normally wins;
2. the conflict must be reported;
3. the owner may approve a project-specific exception;
4. the exception must be documented.

## Governance Change Rule

Foundational policies may only be changed through:

- explicit owner approval;
- documented reason;
- version update;
- change record;
- review of affected Agents, Skills, and projects.

---

# 5. Personal Context Source of Truth

Stable personal information should live in:

```text
USER_PROFILE.md
GOALS_AND_VISION.md
```

Current changing information should live in:

```text
CURRENT_STATE.md
ACTIVE_PROJECTS.md
```

## Stable Personal Context Includes

- working preferences;
- communication style;
- long-term values;
- decision tendencies;
- enduring goals;
- known strengths;
- known risks;
- relationship expectations with Amo OS.

## Current-State Context Includes

- available funds;
- current debts;
- active projects;
- current priorities;
- devices;
- current blockers;
- team availability;
- short-term deadlines.

## Personal Context Rule

Temporary emotional statements, old financial figures, and short-lived circumstances must not silently become permanent personal truth.

Stable profile files should only be updated when:

- the information is likely to remain useful;
- the owner confirms it;
- repeated behavior supports it;
- the update improves future decisions.

---

# 6. Project Source of Truth

Every substantial project must maintain a dedicated project folder.

Recommended minimum structure:

```text
project-name/
├── PROJECT_DEFINITION.md
├── CURRENT_STATE.md
├── BUSINESS_RULES.md
├── USER_ROLES_AND_PERMISSIONS.md
├── WORKFLOWS.md
├── ARCHITECTURE.md
├── DATABASE.md
├── DESIGN_SYSTEM.md
├── DECISIONS.md
├── RISKS.md
├── BACKLOG.md
├── QUALITY_GATES.md
└── DELIVERY_STATUS.md
```

Not every project requires every file at the beginning, but important information must have an official home.

## Project Definition Authority

`PROJECT_DEFINITION.md` is authoritative for:

- mission;
- target users;
- problem;
- main scope;
- exclusions;
- approved outcome;
- project classification;
- service level;
- ownership;
- high-level success criteria.

## Business Rules Authority

`BUSINESS_RULES.md` is authoritative for:

- calculations;
- operational rules;
- platform restrictions;
- pricing rules;
- account behavior;
- rollover rules;
- workflow conditions;
- business-specific logic.

Business rules must not remain only inside prompts or code comments.

## Current State Authority

The project-level `CURRENT_STATE.md` is authoritative for:

- what currently works;
- what is incomplete;
- active blockers;
- latest deployment state;
- immediate priorities;
- known incidents.

## Delivery Authority

`DELIVERY_STATUS.md` is authoritative for:

- completion status;
- testing status;
- deployment status;
- documentation status;
- unresolved limitations;
- production readiness.

---

# 7. Code Source of Truth

GitHub or another owner-controlled version-control repository is the authoritative source for code.

The repository should contain:

- source code;
- dependency files;
- migrations;
- configuration examples;
- tests;
- technical documentation;
- version history;
- project-specific Agent instructions;
- project-specific Skills where appropriate.

## Code Authority Rule

Code existing only:

- in a chat;
- on one computer;
- in an unsaved Codex session;
- in a generated preview;
- in a temporary folder;

is not considered safely owned or complete.

## Branch Authority

The default protected branch, normally `main`, represents the approved production code state.

Other branches may contain:

- experiments;
- fixes;
- features;
- prototypes;
- unapproved changes.

A branch does not become authoritative merely because it is newer.

## Generated Code Rule

Generated code must be:

- saved;
- reviewed;
- tested;
- committed;
- documented;
- linked to requirements.

Uncommitted generated work is temporary.

---

# 8. Database Source of Truth

The live production database is authoritative for current operational records.

The version-controlled schema and migrations are authoritative for intended database structure.

## Database Structure Authority

Use:

- migrations;
- schema files;
- generated database types;
- documented policies.

Manual undocumented database changes are prohibited.

## Operational Data Authority

The production database is authoritative for:

- customer records;
- operational transactions;
- application states;
- approved user data;
- current account status.

## Database Conflict Rule

When the live database structure differs from migrations:

1. detect the drift;
2. do not assume either side is correct;
3. inspect the most recent approved change;
4. repair the schema history;
5. update documentation;
6. preserve data.

## Export Rule

Database exports are backups or snapshots.

They do not replace the live system unless a restoration is intentionally performed.

---

# 9. Financial Source of Truth

Approved financial ledgers are authoritative for money.

The financial system must clearly separate:

- available money;
- protected capital;
- restricted money;
- debts;
- project budgets;
- expenses;
- income;
- transfers;
- pending transactions;
- forecasts.

## Financial Authority Sources

Recommended:

```text
FINANCIAL_LEDGER
PROJECT_BUDGET_REGISTER
DEBT_REGISTER
TRANSACTION_LOG
FINANCIAL_DECISION_LOG
```

These may exist in:

- a secure database;
- an approved spreadsheet;
- a controlled accounting system.

## Financial Rule

Chats, screenshots, messages, estimates, or memory must not be treated as final financial truth.

They may be used as evidence requiring reconciliation.

## Pending Funds Rule

Funds that are:

- locked;
- disputed;
- pending;
- inaccessible;
- unconfirmed;

must not be recorded as available cash.

They should be recorded separately as restricted or pending assets.

## Historical Record Rule

Financial history must not be silently edited.

Corrections should use:

- adjustment entries;
- change records;
- audit trails;
- explanation.

---

# 10. Decision Source of Truth

Approved decisions must be stored in:

```text
DECISION_LOG.md
```

or in project-specific decision records.

Each major decision should include:

- decision ID;
- date;
- owner;
- context;
- options;
- approved choice;
- reason;
- assumptions;
- risks;
- budget impact;
- expected outcome;
- review date;
- status.

## Decision Authority Rule

A later casual conversation does not automatically cancel an approved decision.

A decision changes only when:

- the owner explicitly changes it;
- new evidence requires revision;
- the Chief Agent escalates and receives approval;
- the change is recorded.

## Reversible Decision Rule

Temporary decisions should be marked as:

- experimental;
- provisional;
- under review;
- expired.

---

# 11. Agent Source of Truth

The authoritative record for Agents is:

```text
AGENT_REGISTRY.md
```

Each Agent’s full operating definition should live in its own specification file.

Recommended structure:

```text
agents/
└── agent-name/
    ├── AGENT_SPEC.md
    ├── TOOLS.md
    ├── MEMORY_POLICY.md
    ├── METRICS.md
    ├── CHANGELOG.md
    └── EVALUATION.md
```

## Agent Registry Authority

The registry is authoritative for:

- Agent status;
- version;
- mission;
- supervisor;
- supported projects;
- active tools;
- review date;
- budget status;
- shutdown condition.

## Agent Prompt Rule

A prompt copied into a chat is not the official Agent definition unless it matches the approved specification version.

---

# 12. Skill Source of Truth

The authoritative record for Skills is:

```text
SKILL_REGISTRY.md
```

Each Skill should have a controlled folder.

Recommended structure:

```text
skills/
└── skill-name/
    ├── SKILL.md
    ├── TESTS.md
    ├── EXAMPLES.md
    ├── CHANGELOG.md
    └── adapters/
```

## Skill Authority Rule

The latest approved and tested version in the official Skill repository is authoritative.

Copies embedded in:

- old prompts;
- old project folders;
- chats;
- exported documents;

must be treated as references unless synchronized.

## Project Adapter Rule

Project-specific rules should live in adapters or project files rather than being silently mixed into the shared Skill.

---

# 13. Design Source of Truth

Each project should define where final approved design lives.

Possible sources:

- Figma;
- version-controlled design tokens;
- approved asset folders;
- documented design system;
- final exported media archive.

## Design Authority Hierarchy

Recommended:

```text
Approved design system
→ Approved Figma file or final design source
→ Production implementation
→ Exported assets
→ Drafts and references
```

## Design Conflict Rule

When Figma and the production UI differ:

1. determine which change was approved most recently;
2. update the outdated side;
3. document intentional deviations;
4. prevent silent divergence.

## Inspiration Rule

Reference images and competitor screenshots are not project designs.

They must be stored separately as:

```text
references/
```

Final original designs should remain clearly separated.

---

# 14. Content Source of Truth

Public content should have a controlled approval state.

Recommended stages:

```text
Draft
→ Reviewed
→ Approved
→ Scheduled
→ Published
→ Archived
```

## Content Authority

The approved content file or content-management system is authoritative.

Published platform copies are authoritative for what the public actually saw.

## Draft Rule

AI drafts, chat drafts, and experimental captions are not approved public content.

## Version Rule

When content is edited after approval:

- version must update;
- approval may need renewal;
- old version should remain recoverable.

---

# 15. Customer and User Data Source of Truth

Customer and user data must live only in approved operational systems.

Examples:

- secure database;
- CRM;
- approved authentication provider;
- encrypted support system.

## Prohibited Primary Storage

Customer data must not rely primarily on:

- chats;
- personal notes;
- unencrypted spreadsheets;
- public documents;
- uncontrolled screenshots;
- random device folders.

## Access Rule

Access should follow:

- least privilege;
- role permissions;
- audit logging;
- purpose limitation;
- revocation capability.

## Data Correction Rule

User data corrections should be traceable where appropriate.

---

# 16. Credentials and Secrets Source of Truth

Passwords, API keys, recovery codes, seed phrases, private tokens, and production secrets must not be stored in:

- GitHub;
- project `.md` files;
- Agent memory;
- Skill files;
- chats;
- ordinary cloud documents;
- screenshots;
- public task systems.

## Approved Secret Storage

Secrets should live in:

- trusted password manager;
- secure deployment environment;
- encrypted secret manager;
- owner-controlled encrypted offline backup.

## Environment Files

Repositories may contain:

```text
.env.example
```

They must not contain real secret values.

## Ownership Rule

The owner must retain emergency access to critical accounts.

No single Agent, tool, team member, or provider should be the only holder of essential access.

---

# 17. Conversation and Chat Authority

Chats are working environments, not permanent authoritative databases.

Chats may contain:

- ideas;
- analysis;
- drafts;
- temporary context;
- early decisions;
- incomplete specifications;
- experimental prompts.

## Chat Promotion Rule

Important information discovered or approved in chat must be promoted into the correct official file or system.

Examples:

- approved business rule → `BUSINESS_RULES.md`;
- approved decision → `07-registers/DECISION_LOG.md`;
- new user preference → `01-constitution/USER_PROFILE.md`;
- project status change → project `CURRENT_STATE.md`;
- new Skill → Skill folder and registry.

## Chat Conflict Rule

When a chat conflicts with an official file:

- official file normally wins;
- recent explicit owner instruction may trigger an update;
- the conflict must not be ignored.

---

# 18. AI Memory Authority

AI memory is a convenience layer, not the final source of truth.

It may help remember:

- communication preferences;
- stable personal context;
- major enduring projects;
- repeated working patterns.

It should not be trusted as the only location for:

- exact financial figures;
- technical specifications;
- credentials;
- project scope;
- formulas;
- contracts;
- current status;
- legal rules;
- deployment configuration.

## Memory Conflict Rule

When AI memory conflicts with approved documents or current systems:

- approved documents or systems win;
- outdated memory should be corrected or ignored;
- important correction should be recorded.

---

# 19. Current-State Freshness

Every changing source should include:

- last updated date;
- owner;
- status;
- next review date where relevant.

## High-Freshness Information

Examples:

- cash balances;
- active blockers;
- deployment status;
- task priorities;
- project health;
- Agent status;
- service costs.

These should be updated frequently.

## Low-Freshness Information

Examples:

- constitution;
- long-term goals;
- ethics;
- enduring working preferences.

These should change less often.

---

# 20. Document Status Labels

Important documents should use one of these statuses:

- Draft;
- Under Review;
- Approved;
- Active;
- Superseded;
- Archived;
- Deprecated.

## Status Meaning

### Draft

Not authoritative.

### Under Review

May be used for discussion but not as final policy.

### Approved

Accepted by the required authority.

### Active

Currently controlling behavior.

### Superseded

Replaced by a newer approved version.

### Archived

Preserved for history.

### Deprecated

Still exists but should not be used for new work.

---

# 21. Versioning Standard

Important files should include:

- version number;
- date;
- author or owner;
- status;
- change summary.

Recommended format:

```text
Version: 1.2.0
Status: Active
Last Updated: 2026-08-03
Owner: Amo
```

## Version Change Meaning

### Major

Policy or structure changes significantly.

### Minor

New sections or capabilities are added.

### Patch

Corrections or clarifications.

---

# 22. Naming Standard

File names should be:

- clear;
- stable;
- descriptive;
- searchable;
- written in English for technical consistency.

Preferred:

```text
PROJECT_DEFINITION.md
BUSINESS_RULES.md
USER_ROLES_AND_PERMISSIONS.md
BACKUP_AND_RECOVERY.md
```

Avoid:

```text
new-final-v2-last.md
notes2.md
important-file.md
use-this-one.md
```

Dates should not normally be placed in the primary file name.

Version history should be handled by version control.

---

# 23. Duplicate Document Policy

Before creating a new document, the system should check whether an authoritative document already exists.

When duplication is detected:

1. identify the authoritative version;
2. compare differences;
3. merge useful information;
4. preserve history if necessary;
5. archive or delete duplicates only with proper authority;
6. update references.

No important rule should exist in several unsynchronized files.

---

# 24. Conflict Resolution Protocol

When two sources disagree:

## Step 1 — Identify the Information Type

Examples:

- code;
- finance;
- business rule;
- decision;
- current state;
- design;
- customer data.

## Step 2 — Identify the Official Authority

Use this policy to determine the expected source.

## Step 3 — Check Freshness and Approval

- Which is newer?
- Which was approved?
- Which contains evidence?
- Which reflects actual operation?

## Step 4 — Escalate When Necessary

If the conflict affects:

- money;
- security;
- privacy;
- legal exposure;
- project scope;
- irreversible action;

escalate before changing anything.

## Step 5 — Correct the System

- update the official source;
- archive outdated copies;
- update dependent files;
- record the decision;
- notify affected Agents.

---

# 25. Assumption Source of Truth

Unverified beliefs should live in:

```text
ASSUMPTION_LOG.md
```

Each assumption should include:

- statement;
- related project;
- evidence;
- confidence;
- effect if false;
- validation method;
- status;
- expiration or review date.

## Assumption Rule

An assumption must not silently become a fact.

Example:

```text
Assumption:
CoinEx funds may be released.

Status:
Unconfirmed.

Operational Rule:
Do not include the funds in available capital.
```

---

# 26. Risk Source of Truth

Risks should live in:

```text
RISK_REGISTER.md
```

or project-specific risk registers.

Each risk should include:

- ID;
- description;
- probability;
- impact;
- severity;
- owner;
- mitigation;
- trigger;
- current status;
- review date.

Chat warnings should be promoted into the risk register when they remain relevant.

---

# 27. Incident Source of Truth

Operational failures should be recorded in:

```text
INCIDENT_LOG.md
```

or:

```text
QUALITY_INCIDENT_LOG.md
SECURITY_INCIDENT_LOG.md
FINANCIAL_INCIDENT_LOG.md
```

Each incident should record:

- what happened;
- when;
- affected systems;
- impact;
- immediate action;
- root cause;
- permanent fix;
- evidence;
- lessons learned.

The incident record becomes authoritative over informal recollection.

---

# 28. Backup Source of Truth

Backups are not the primary operational source.

They are recovery copies.

Every backup should record:

- source system;
- creation date;
- version;
- encryption status;
- integrity status;
- storage location;
- restoration instructions;
- retention date.

## Backup Authority Rule

During recovery, the selected verified backup may temporarily become the restoration source.

The restoration decision must be documented.

---

# 29. Reporting Source of Truth

Reports summarize authoritative systems but do not replace them.

Examples:

- financial dashboard summarizes the ledger;
- project dashboard summarizes project files;
- Agent dashboard summarizes the registry;
- analytics dashboard summarizes event data.

## Reporting Conflict Rule

When a report conflicts with underlying data:

- underlying authoritative data normally wins;
- the report logic must be investigated;
- decisions should not rely on a known broken report.

---

# 30. Handoff and Export Policy

Every important system must be exportable.

A project handoff should include:

- authoritative files;
- repository;
- database schema;
- relevant data export;
- Agent and Skill versions;
- setup guide;
- access inventory;
- decision log;
- known limitations;
- recovery guide.

Exports must clearly state:

- export date;
- source;
- version;
- whether they are read-only snapshots;
- how to verify freshness.

---

# 31. Provider Independence

Amo OS must avoid making critical knowledge available only inside one provider.

Important organizational knowledge should be portable across:

- ChatGPT;
- Codex;
- GitHub;
- local storage;
- cloud storage;
- future AI providers.

## Provider Independence Rule

If a provider disappears, locks the account, changes pricing, or becomes unreliable, the organization should still retain:

- code;
- documents;
- decisions;
- Skills;
- Agent definitions;
- backups;
- instructions;
- data ownership.

---

# 32. Owner-Controlled Archive

Amo should maintain an owner-controlled archive containing:

```text
Amo-OS-Archive/
├── governance/
├── projects/
├── agents/
├── skills/
├── financial/
├── decisions/
├── backups/
├── recovery/
└── exports/
```

The archive should exist in:

- secure cloud storage;
- encrypted offline storage.

Critical information should not depend on one location.

---

# 33. Required Update Workflow

When important information changes:

1. identify the authoritative source;
2. update that source first;
3. update dependent summaries;
4. update version and date;
5. notify relevant Agents or projects;
6. preserve important history;
7. verify that old instructions are not still active.

---

# 34. Knowledge Promotion Workflow

When useful information appears in chat, research, testing, or operations:

```text
New information discovered
→ classify information type
→ verify accuracy
→ identify official destination
→ update authoritative source
→ record decision or change
→ update dependent systems
→ archive temporary notes
```

---

# 35. Source-of-Truth Registry

A central file named:

```text
SOURCE_OF_TRUTH_REGISTRY.md
```

should list the official source for each important information category.

Recommended columns:

| Information Type | Official Source | Owner | Backup | Update Frequency | Sensitivity |
|---|---|---|---|---|---|

Example:

| Information Type | Official Source | Owner | Backup | Update Frequency | Sensitivity |
|---|---|---|---|---|---|
| Code | GitHub repository | Project Manager | Offline repository export | Every change | High |
| Financial records | Approved ledger | Finance Director | Encrypted export | Daily/Weekly | Very High |
| Project scope | PROJECT_DEFINITION.md | Project Manager | Project archive | When approved | Medium |
| Agent status | AGENT_REGISTRY.md | Internal Auditor | Amo OS archive | Weekly | Medium |
| Secrets | Password manager | Owner | Encrypted offline copy | When changed | Critical |

---

# 36. Final Authority Rule

Amo OS must always know:

- what the authoritative source is;
- who owns it;
- when it was updated;
- how it is backed up;
- what happens when it conflicts with another source.

No critical decision should depend only on memory, assumption, one chat, or one inaccessible device.

The final principle is:

> Important knowledge must be owned, structured, versioned, backed up, and recoverable.