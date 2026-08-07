# AMO OS — TOOL AND SUBSCRIPTION REGISTER

Version: 0.1  
Owner: Amo  
Authority: Operational Cost and Tool Governance Register  
Primary Language: English  
Status: Active Draft  
Last Updated: 2026-08-04

## 1. Purpose

This register records every important tool, platform, subscription, service, provider, integration, and software dependency used or planned by Amo OS and its projects.

It exists to answer:

- What tools are currently used?
- Why does each tool exist?
- Who owns the account?
- What does it cost?
- Which projects depend on it?
- What data can it access?
- Is a cheaper or stronger alternative available?
- When does it renew?
- What happens if it becomes unavailable?
- Should it be kept, replaced, paused, or cancelled?

The purpose is to prevent:

- forgotten subscriptions;
- duplicated tools;
- unnecessary spending;
- hidden provider lock-in;
- unclear ownership;
- unsafe permissions;
- tools remaining active without measurable value.

---

# 2. Core Tool Principle

A tool should remain active only when it provides enough value to justify its:

- financial cost;
- operational complexity;
- security exposure;
- maintenance;
- provider dependency;
- learning effort.

The final rule is:

> Every paid or connected tool must have a clear purpose, an owner, a cost, a review point, and an exit path.

---

# 3. Scope

This register applies to:

- AI platforms;
- software-development tools;
- code repositories;
- cloud providers;
- deployment platforms;
- databases;
- design tools;
- video and image tools;
- productivity systems;
- project-management tools;
- communication tools;
- storage providers;
- analytics;
- monitoring;
- automation;
- security services;
- financial tools;
- domain registrars;
- email providers;
- marketplace services;
- hardware-related software.

---

# 4. Tool Categories

Each tool should be assigned one primary category.

## AI and Agent Platforms

Examples:

- ChatGPT;
- Codex;
- Claude;
- Gemini;
- image-generation tools;
- AI coding assistants.

## Development

Examples:

- GitHub;
- Git;
- package registries;
- code editors;
- testing services;
- CI systems.

## Database and Backend

Examples:

- Supabase;
- PostgreSQL providers;
- authentication providers;
- storage services;
- API platforms.

## Deployment and Infrastructure

Examples:

- Vercel;
- Hostinger;
- cloud servers;
- domain providers;
- CDN services;
- monitoring platforms.

## Design and Creative

Examples:

- Figma;
- Adobe tools;
- video editors;
- 3D software;
- music libraries;
- asset libraries.

## Productivity and Operations

Examples:

- task managers;
- spreadsheets;
- document systems;
- note tools;
- scheduling tools.

## Communication

Examples:

- Gmail;
- business email;
- messaging systems;
- customer-support tools;
- notification providers.

## Storage and Backup

Examples:

- Google Drive;
- Dropbox;
- external drives;
- encrypted backup services.

## Financial and Accounting

Examples:

- spreadsheets;
- accounting software;
- payment providers;
- reporting tools.

## Analytics and Monitoring

Examples:

- web analytics;
- error monitoring;
- uptime monitoring;
- product analytics;
- log providers.

## Security

Examples:

- password managers;
- authentication apps;
- secret managers;
- scanning tools;
- firewall services.

---

# 5. Tool Statuses

Every registered tool should use one current status.

## Proposed

Under consideration.

## Evaluating

Being compared or tested.

## Trial

Temporarily active for validation.

## Active

Currently approved and used.

## Restricted

Active with limited permissions or project scope.

## Paused

Temporarily not in use.

## Replace Soon

Still active but a replacement is planned.

## Cancel Before Renewal

Should remain active only until the current paid period ends.

## Cancelled

Subscription or account has been ended.

## Retired

No longer used and preserved only for history.

## Critical Dependency

Active and essential to current operations.

---

# 6. Tool Criticality

## Tier 0 — Critical

Loss could stop major operations or threaten ownership.

Examples:

- GitHub;
- password manager;
- primary database;
- domain registrar;
- production deployment provider;
- financial source of truth.

## Tier 1 — Essential

Loss would significantly delay work.

Examples:

- active design platform;
- cloud storage;
- primary AI development environment;
- email provider.

## Tier 2 — Useful

Provides meaningful value but can be replaced without major disruption.

## Tier 3 — Optional

Convenient but nonessential.

Criticality should influence:

- backup;
- ownership;
- access review;
- alternative-provider planning;
- monitoring.

---

# 7. Mandatory Tool Fields

Every significant tool should record:

## Tool ID

Unique identifier.

Recommended format:

```text
TOL-<CATEGORY>-<NUMBER>
```

Examples:

```text
TOL-AI-001
TOL-DEV-003
TOL-DATA-002
TOL-DESIGN-004
```

## Tool Name

Official product or service name.

## Category

Primary category.

## Status

Current lifecycle status.

## Criticality

Tier 0–3.

## Purpose

Why the tool exists.

## Supported Projects

Which projects depend on it.

## Account Owner

Who controls the account.

## Billing Owner

Who pays for it.

## Cost

Monthly, yearly, usage-based, or free.

## Billing Currency

Currency used for billing.

## Renewal or Review Date

When the cost or need should be reviewed.

## Data Access

What information the tool can access.

## Permission Level

Read, write, admin, billing, deployment, database, and so on.

## Alternatives

Known alternatives.

## Exit Plan

How to leave the provider.

## Current Decision

Keep, test, restrict, replace, pause, or cancel.

---

# 8. Optional Tool Fields

A tool may also record:

- website;
- account email;
- workspace name;
- plan name;
- license count;
- annual cost;
- trial expiration;
- API usage cost;
- project budget source;
- usage frequency;
- last used;
- integration owner;
- authentication method;
- backup method;
- export support;
- provider-risk notes;
- cancellation instructions;
- contract terms;
- related Agent or Skill;
- known limitations.

Real passwords or secrets must not be stored in this register.

---

# 9. Account Ownership Rule

Important tools should use accounts controlled by Amo or an explicitly approved organizational owner.

Avoid critical tools being owned only by:

- a friend;
- contractor;
- former developer;
- employee;
- Agent;
- external agency;
- provider-specific temporary account.

The register should clearly distinguish:

- account administrator;
- billing owner;
- technical operator;
- recovery authority.

---

# 10. Credential Storage

This register may record:

- which password manager contains the credential;
- which email owns the account;
- whether two-factor authentication is enabled;
- whether recovery codes exist;
- who has emergency access.

It must not store:

- passwords;
- API keys;
- seed phrases;
- recovery codes;
- authentication cookies;
- private keys.

Use references such as:

> Credential location: approved password manager.

---

# 11. Cost Classification

Every tool should classify cost as:

## Free

No current direct cost.

## Included

Covered by an existing plan.

## Fixed Monthly

Same expected monthly payment.

## Fixed Annual

Annual subscription.

## Usage-Based

Depends on API, storage, compute, generation, bandwidth, or transactions.

## One-Time

Single purchase.

## Variable Contract

Custom pricing or changing agreement.

## Unknown

Cost has not yet been verified.

Unknown cost should create a review task.

---

# 12. True Cost

The real cost of a tool includes more than subscription price.

Consider:

- license fees;
- usage fees;
- storage;
- API calls;
- bandwidth;
- paid add-ons;
- employee time;
- maintenance;
- migration cost;
- support;
- training;
- provider lock-in;
- switching risk.

A free tool may still create high operational cost.

---

# 13. Value Classification

Every active tool should be evaluated as:

## High Value

Essential or creates strong measurable benefit.

## Positive Value

Benefits exceed cost and complexity.

## Unclear Value

Evidence is insufficient.

## Low Value

Useful but weak relative to cost.

## Negative Value

Costs, risks, or complexity exceed benefit.

Unclear and Low Value tools should receive a defined test or cancellation review.

---

# 14. Value Evidence

Value may be demonstrated through:

- time saved;
- errors prevented;
- project milestones completed;
- revenue supported;
- operating cost reduced;
- owner workload reduced;
- design quality improved;
- deployment speed;
- backup protection;
- customer satisfaction;
- capability unavailable elsewhere.

A tool should not remain active only because it is popular.

---

# 15. Tool Approval

Before adding a paid or connected tool, record:

- problem being solved;
- expected value;
- cost;
- data access;
- alternatives;
- trial duration;
- approval authority;
- stop condition;
- review date.

Creating a free account may still require review when the tool receives sensitive data or broad permissions.

---

# 16. Trial Policy

Trials should have:

- start date;
- end date;
- test objective;
- expected usage;
- success metric;
- cancellation date;
- responsible owner.

The trial should not silently convert into a paid subscription without review.

Recommended rule:

> Set the cancellation or review date at the moment the trial begins.

---

# 17. Subscription Renewal Policy

Before renewal, review:

- last usage;
- measurable value;
- current cost;
- future need;
- available alternatives;
- migration effort;
- contract changes;
- data export;
- cancellation deadline.

Possible decisions:

- Renew;
- Downgrade;
- Negotiate;
- Replace;
- Pause;
- Cancel.

---

# 18. Renewal Notifications

Recommended defaults:

## Annual Subscription

Review 30 days before renewal.

## Monthly Subscription

Review when value becomes unclear or before the next billing cycle.

## Trial

Review several days before automatic conversion.

## Usage-Based Tool

Review when spending crosses approved thresholds.

Notifications should follow `05-operations/NOTIFICATION_POLICY.md`.

---

# 19. Duplication Review

The register should detect tools with overlapping purposes.

Examples:

- several AI coding assistants;
- several cloud storage services;
- multiple task-management systems;
- several analytics platforms;
- multiple video editors;
- duplicate database services.

For each overlap, determine:

- whether each tool serves a unique purpose;
- whether one can replace the others;
- whether data are fragmented;
- whether costs can be reduced.

---

# 20. Default Tool Selection Preference

When capabilities are similar, prefer:

1. already owned and trusted tools;
2. free or open-source solutions;
3. tools with strong export and portability;
4. providers with clear ownership and security;
5. tools that reduce complexity;
6. paid tools only when measurable value justifies them.

Lowest price is not always the strongest option.

---

# 21. New Tool Evaluation

Before selecting a tool, evaluate:

- fit for purpose;
- current and future cost;
- ease of use;
- integration support;
- API availability;
- security;
- privacy;
- data ownership;
- export capability;
- provider reliability;
- maintenance;
- learning difficulty;
- available support;
- alternative tools.

---

# 22. Build Versus Buy Decision

Amo OS should compare:

## Buy

Advantages:

- faster;
- maintained by provider;
- existing reliability;
- support;
- mature features.

Risks:

- recurring cost;
- lock-in;
- data exposure;
- changing prices;
- limited customization.

## Build Internally

Advantages:

- control;
- customization;
- reusable intellectual property;
- potential long-term cost reduction.

Risks:

- development cost;
- maintenance;
- security responsibility;
- slower initial delivery;
- hidden complexity.

The decision should consider total cost, not only subscription price.

---

# 23. Tool Data Classification

Record what classification of data the tool may process:

- Public;
- Internal;
- Confidential;
- Highly Confidential;
- Restricted.

Tools should not receive data above their approved classification.

Restricted information should remain outside ordinary AI and external tools unless specifically approved and securely supported.

---

# 24. Tool Permission Review

For connected tools, record whether they can:

- read files;
- edit files;
- delete files;
- send messages;
- access email;
- access calendar;
- deploy code;
- access databases;
- manage billing;
- export data;
- create users;
- change permissions.

Use the minimum necessary authority.

---

# 25. Integration Risk

Connected tools may introduce:

- data leakage;
- permission abuse;
- accidental deletion;
- hidden synchronization;
- provider dependence;
- billing surprises;
- access persistence.

Each integration should define:

- purpose;
- permissions;
- owner;
- logs;
- pause control;
- revocation method;
- review point.

---

# 26. Tool Security Requirements

Tier 0 and Tier 1 tools should normally have:

- strong unique password;
- multi-factor authentication;
- owner-controlled recovery;
- limited administrators;
- access review;
- account activity monitoring;
- documented export;
- documented cancellation;
- backup or alternative plan.

---

# 27. Provider Lock-In

Provider lock-in should be assessed by asking:

- Can data be exported?
- Is the export understandable?
- Can code or configuration be migrated?
- Are proprietary formats involved?
- Is another provider compatible?
- How long would migration take?
- What would be lost?
- Is account ownership clear?

Critical tools require an exit plan.

---

# 28. Exit Plan Requirements

A tool exit plan should identify:

- data export method;
- configuration export;
- alternative provider;
- migration tasks;
- access revocation;
- billing cancellation;
- backup retention;
- required communication;
- expected downtime;
- responsible owner.

The exit plan may be short for low-risk tools.

---

# 29. Tool Failure Planning

For critical tools, define what happens if:

- account is suspended;
- service goes offline;
- data become unavailable;
- prices increase;
- API changes;
- provider closes;
- authentication fails;
- integration breaks.

Possible responses:

- fallback tool;
- local copy;
- alternate provider;
- manual workflow;
- temporary service reduction;
- data restoration.

---

# 30. AI Tool Governance

AI tools should record:

- supported use cases;
- data permitted;
- project access;
- model or plan;
- usage cost;
- output review requirements;
- provider-specific limitations;
- whether generated work must be exported.

AI tools must not become the only location of:

- project requirements;
- code;
- decisions;
- Agent definitions;
- Skills;
- customer data;
- financial records.

---

# 31. Development Tool Governance

Development tools should define:

- repository ownership;
- branch protection;
- contributor access;
- CI usage;
- deployment permissions;
- secret handling;
- backup or mirror;
- billing.

The owner must be able to recover code without depending on one developer’s device or account.

---

# 32. Database Tool Governance

Database services should record:

- project;
- production or development;
- region;
- plan;
- backup capability;
- restoration capability;
- storage;
- authentication;
- admin access;
- data sensitivity;
- migration path;
- monthly cost.

Production databases are normally Tier 0.

---

# 33. Deployment Tool Governance

Deployment providers should record:

- deployed projects;
- domains;
- environment access;
- production administrators;
- billing;
- logs;
- rollback capability;
- usage limits;
- provider alternatives;
- account ownership.

A successful deployment should not depend on credentials held only by another person.

---

# 34. Design Tool Governance

Design tools should record:

- editable-source ownership;
- project files;
- collaborators;
- exports;
- asset licensing;
- backup method;
- billing;
- replacement path.

Final designs should not exist only inside a provider account without export or backup.

---

# 35. Storage and Backup Tool Governance

Storage providers should record:

- data stored;
- classification;
- encryption;
- account owner;
- sharing settings;
- retention;
- offline backup;
- restoration process;
- cost;
- provider alternative.

Cloud synchronization alone is not automatically a backup.

---

# 36. Communication Tool Governance

Communication tools should define:

- sender identities;
- approved users;
- customer-data access;
- automation permissions;
- sending limits;
- archive;
- account recovery;
- billing;
- suspension risk.

Tools capable of sending messages require strong pause and approval controls.

---

# 37. Financial Tool Governance

Financial tools should define:

- source of truth;
- currencies;
- account access;
- modification permissions;
- exports;
- audit history;
- backups;
- reconciliation method;
- owner;
- cost.

A reporting tool does not automatically become the authoritative financial ledger.

---

# 38. Monitoring Tool Governance

Monitoring tools should define:

- systems monitored;
- alert thresholds;
- recipients;
- data retained;
- cost;
- false-positive rate;
- fallback;
- dashboard owner.

Monitoring that produces ignored alerts provides limited value.

---

# 39. Tool Review Frequency

## Tier 0

Review at least monthly or after material incidents and changes.

## Tier 1

Review monthly or quarterly depending on use.

## Tier 2

Review quarterly or before renewal.

## Tier 3

Review before renewal or during cost cleanup.

Usage-based tools should receive spending review more frequently.

---

# 40. Keep-or-Cancel Decision Test

Ask:

1. Is the tool actively used?
2. Does it support an active project?
3. What measurable value does it create?
4. Is another tool duplicating it?
5. Is the cost acceptable?
6. Is the data safe?
7. Can the owner export and recover the work?
8. Is provider dependence acceptable?
9. Would cancelling it create real damage?
10. Is there a cheaper or simpler alternative?

---

# 41. Cancellation Procedure

Before cancelling:

1. identify dependent projects;
2. export data;
3. save configuration;
4. notify affected roles;
5. migrate workflows;
6. revoke integrations;
7. confirm final billing;
8. record cancellation;
9. verify replacement where applicable.

Do not cancel critical tools impulsively before securing data.

---

# 42. Tool Replacement Procedure

When replacing a tool:

```text
Identify replacement
→ compare capability and cost
→ test in limited scope
→ export source data
→ migrate configuration
→ validate workflows
→ switch users or systems
→ monitor
→ cancel old provider
→ update register
```

Run both tools temporarily only when necessary.

---

# 43. Tool Downgrade

A downgrade may be appropriate when:

- usage falls;
- premium features are unused;
- project pauses;
- lower plan is sufficient;
- costs must be reduced.

Before downgrading, check:

- data retention;
- user limits;
- storage;
- export;
- feature loss;
- deployment impact.

---

# 44. Tool Pause

A tool may be paused when:

- project is paused;
- evaluation is incomplete;
- security concern exists;
- cost needs review;
- replacement is being tested;
- access is temporarily unnecessary.

Pausing should include:

- integration stop;
- user notification;
- data preservation;
- billing check;
- review date.

---

# 45. Emergency Tool Restriction

During incidents, authorized roles may:

- revoke access;
- disable integration;
- pause billing where practical;
- remove write permission;
- stop sending;
- rotate credentials;
- export critical data;
- isolate provider access.

Emergency restriction must be recorded and later reviewed.

---

# 46. Tool Usage Metrics

Useful metrics include:

- active users;
- last used date;
- tasks completed;
- projects supported;
- hours saved;
- API usage;
- monthly cost;
- cost per successful output;
- incidents;
- failed integrations;
- cancellation savings.

Metrics should be proportional to tool importance.

---

# 47. Subscription Cost Summary

The register should eventually produce:

## Monthly Fixed Cost

Total predictable monthly subscriptions.

## Annual Fixed Cost

Total annual commitments.

## Usage-Based Exposure

Maximum or expected variable spending.

## Project Allocation

Cost assigned to each project.

## Unused or Unclear Cost

Tools without proven value.

## Cancellation Opportunity

Potential savings from removing or downgrading tools.

---

# 48. Project Cost Allocation

Shared tools may be allocated across projects based on:

- usage;
- user count;
- API consumption;
- equal allocation;
- strategic judgment.

Project reporting should distinguish:

- direct project tools;
- shared organizational tools;
- experimental tools;
- personal tools.

---

# 49. Tool Budget Limits

Each project may define:

- monthly tool budget;
- annual tool budget;
- API usage limit;
- experiment budget;
- emergency budget.

Automated spending should stop or alert before exceeding approved thresholds.

---

# 50. Register Review Workflow

```text
Collect current tools
→ verify account ownership
→ verify cost and renewal
→ map project dependencies
→ classify data and permissions
→ measure usage and value
→ identify duplication
→ review alternatives
→ decide keep, restrict, replace, pause, or cancel
→ assign actions
→ update register
```

---

# 51. Initial Tool Register Template

| Tool ID | Tool | Category | Status | Tier | Projects | Owner | Cost | Renewal/Review | Data Access | Decision |
|---|---|---|---|---|---|---|---:|---|---|---|

---

# 52. Detailed Tool Record Template

```text
Tool ID:
Tool name:
Category:
Status:
Criticality:
Purpose:
Supported projects:
Account owner:
Billing owner:
Plan:
Cost:
Currency:
Billing type:
Renewal or review:
Trial expiration:
Data classification:
Data access:
Permission level:
Integrations:
Credential location:
MFA enabled:
Backup or export:
Alternatives:
Exit plan:
Known risks:
Usage evidence:
Value classification:
Current decision:
Action owner:
Next action:
Last reviewed:
```

---

# 53. Initial Planned Tool Inventory

The following tools or categories are already known or strongly expected.

Exact account status, cost, ownership, and plan must be verified later.

## TOL-AI-001 — ChatGPT

### Category

AI and Agent Platform

### Status

Unverified

### Criticality

Tier 1

### Purpose

- strategy;
- project planning;
- writing;
- research;
- artifact creation;
- connected-tool coordination;
- Amo OS design.

### Supported Projects

All.

### Current Cost

Unverified. Verify plan and billing from protected account evidence; do not record credentials or payment details here.

### Data Access

Potential access to:

- conversation context;
- uploaded files;
- connected sources when authorized;
- project information.

### Main Risks

- critical knowledge trapped in conversation;
- provider dependence;
- sensitive information shared unnecessarily;
- generated files expiring before durable storage.

### Current Decision

Candidate — retain only after access, ownership, plan, and value are verified.

### Required Control

Export important outputs into owner-controlled files and repositories.

---

## TOL-AI-002 — Codex

### Category

AI Development Platform

### Status

Unverified

### Criticality

Tier 1

### Purpose

- repository inspection;
- code implementation;
- testing;
- debugging;
- migrations;
- deployment preparation;
- Skill execution.

### Supported Projects

- Atlas;
- Alireza Universe;
- Morteza Carwash;
- Tarane;
- Amo OS.

### Main Risks

- changes made without full project context;
- work remaining on another device;
- insufficient review;
- broad repository access;
- uncommitted code.

### Current Decision

Candidate — verify access and ownership, then standardize approved use through Codex task templates and repository instructions.

---

## TOL-DEV-001 — GitHub

### Category

Development

### Status

Proposed

### Criticality

Tier 0

### Purpose

- owner-controlled repositories;
- version history;
- collaboration;
- issues;
- pull requests;
- project continuity.

### Supported Projects

All software projects and Amo OS.

### Main Risks

- repositories owned by another person;
- missing branch protection;
- secrets committed;
- account recovery failure.

### Current Decision

Candidate authoritative code source, subject to verified repository ownership, access, and recovery.

### Required Action

After verified development-environment setup, recover every repository and place it under owner-controlled GitHub.

---

## TOL-DATA-001 — Supabase

### Category

Database and Backend

### Status

Unverified

### Criticality

Tier 0 for production projects using it

### Purpose

- PostgreSQL database;
- authentication;
- storage;
- backend functions;
- row-level security;
- realtime capabilities.

### Supported Projects

To be verified through repository audit.

Likely candidates:

- Atlas;
- Alireza Universe;
- Carwash;
- Tarane.

### Main Risks

- incorrect permissions;
- database drift;
- undocumented manual changes;
- production data loss;
- owner access unclear;
- cost growth.

### Current Decision

Candidate — decide separately for each project only after repository, data, access, ownership, and cost verification.

---

## TOL-DEPLOY-001 — Vercel

### Category

Deployment and Infrastructure

### Status

Unverified

### Criticality

Tier 0 or Tier 1 for deployed projects

### Purpose

- deploy web applications;
- preview deployments;
- domains;
- environment variables;
- logs;
- serverless functions.

### Supported Projects

To be verified.

### Main Risks

- deployments owned by another account;
- hidden environment variables;
- cost growth;
- provider dependence;
- incorrect production configuration.

### Current Decision

Candidate — decide for compatible web applications only after deployment, ownership, access, and cost audit.

---

## TOL-HOST-001 — Hostinger

### Category

Deployment and Infrastructure

### Status

Unverified

### Criticality

Tier 1 or Tier 2 depending on actual project use

### Purpose

- web hosting;
- domain or website services;
- possible deployment of simpler sites.

### Supported Projects

To be determined.

### Main Risks

- duplication with Vercel;
- unclear best use case;
- separate billing and account ownership.

### Current Decision

Evaluate against real deployment requirements.

---

## TOL-DESIGN-001 — Figma

### Category

Design and Creative

### Status

Unverified

### Criticality

Tier 1 for design-heavy projects

### Purpose

- interface design;
- prototypes;
- design systems;
- diagrams;
- editable visual sources;
- design-to-code support.

### Supported Projects

- Alireza Universe;
- Tarane;
- Carwash;
- Amo OS;
- possibly Atlas.

### Main Risks

- design and implementation divergence;
- editable sources not exported;
- collaborator ownership;
- premium-plan cost.

### Current Decision

Candidate — retain or adopt only if ownership, access, cost, and authoritative-source responsibilities are verified.

---

## TOL-STORAGE-001 — Google Drive

### Category

Storage and Productivity

### Status

Unverified

### Criticality

Tier 1

### Purpose

- document storage;
- project exports;
- collaboration;
- office files;
- operational archive.

### Main Risks

- duplicate files;
- weak folder structure;
- public links;
- dependence on one account;
- synchronization confused with backup.

### Current Decision

Candidate — use only after ownership and access are verified, and never treat synchronization as the only backup.

---

## TOL-STORAGE-002 — Dropbox

### Category

Storage and Backup

### Status

Unverified

### Criticality

Tier 1 or Tier 2

### Purpose

- file storage;
- sharing;
- project archive;
- file collection;
- possible secondary cloud backup.

### Main Risks

- duplication with Drive;
- unclear source of truth;
- subscription overlap;
- broad shared links.

### Current Decision

Evaluate whether it should become the secondary cloud archive or be removed if Drive is sufficient.

---

## TOL-COMMS-001 — Gmail

### Category

Communication

### Status

Unverified

### Criticality

Tier 1

### Purpose

- project communication;
- client communication;
- provider accounts;
- approvals;
- account recovery.

### Main Risks

- critical accounts tied to one email;
- inbox overload;
- sensitive attachments;
- phishing;
- recovery dependence.

### Current Decision

Candidate — verify account ownership, recovery controls, and access before relying on it operationally.

---

## TOL-CALENDAR-001 — Google Calendar

### Category

Productivity and Operations

### Status

Unverified

### Criticality

Tier 2

### Purpose

- meetings;
- reviews;
- deadlines;
- recurring operating routines;
- project scheduling.

### Current Decision

Use selectively for real commitments and review cycles, not artificial deadlines.

---

## TOL-PASSWORD-001 — Password Manager

### Category

Security

### Status

Proposed — provider not selected or verified

### Criticality

Tier 0

### Purpose

- secure credentials;
- recovery information;
- shared authorized access;
- account ownership continuity.

### Current Decision

Select or confirm an owner-controlled trusted password manager before major project migration.

---

## TOL-BACKUP-001 — Encrypted External Storage

### Category

Storage and Backup

### Status

Proposed

### Criticality

Tier 0

### Purpose

- offline Amo OS archive;
- repository mirrors;
- database exports;
- recovery files;
- critical documents.

### Current Decision

Evaluate and prepare after development-environment and recovery requirements are verified.

---

## TOL-PM-001 — Task Management System

### Category

Productivity and Operations

### Status

Proposed — not selected

### Criticality

Tier 1 after implementation

### Purpose

- task IDs;
- priorities;
- owners;
- status;
- blockers;
- reviews;
- evidence;
- Owner Action Queue.

### Possible Options

- GitHub Projects;
- Linear;
- Notion;
- ClickUp;
- custom Amo OS dashboard;
- initial markdown or spreadsheet register.

### Current Decision

Do not purchase yet.

Begin with a simple owner-controlled structure, then select after repositories are recovered and workflows are tested.

---

## TOL-MONITOR-001 — Monitoring and Error Tracking

### Category

Analytics and Monitoring

### Status

Proposed — not selected

### Criticality

Tier 1 after deployment

### Purpose

- production errors;
- uptime;
- logs;
- alerts;
- performance;
- incident detection.

### Current Decision

Select per project after deployment architecture is known.

---

## TOL-ANALYTICS-001 — Product and Web Analytics

### Category

Analytics and Monitoring

### Status

Proposed — not selected

### Criticality

Tier 2

### Purpose

- traffic;
- conversion;
- user behavior;
- monetization;
- feature usage.

### Current Decision

Select after first public deployment and privacy requirements are defined.

---

## TOL-CREATIVE-001 — Image Generation Provider

### Category

AI and Creative

### Status

Unverified

### Criticality

Tier 2

### Purpose

- tattoo designs;
- marketing images;
- visual concepts;
- product assets.

### Main Risks

- cost;
- inconsistent output;
- identity preservation;
- usage rights;
- private-image exposure;
- dependence on one model.

### Current Decision

Evaluate by project and restrict sensitive-image access.

---

## TOL-CREATIVE-002 — Video Editing System

### Category

Design and Creative

### Status

Proposed — not selected as organizational standard

### Criticality

Tier 2

### Purpose

- social media;
- campaigns;
- project demos;
- tutorials;
- creative media.

### Current Decision

Select based on verified environment compatibility, export control, creative quality, and source-file ownership.

---

# 54. Tools Not Yet to Purchase

Until repository requirements and current tool coverage are verified, avoid unnecessary purchases for:

- project management;
- monitoring;
- additional AI coding platforms;
- premium analytics;
- multiple cloud storage providers;
- expensive design libraries;
- advanced automation platforms;
- 3D services;
- customer-support software.

First verify:

- real project need;
- existing tool coverage;
- free alternative;
- expected value;
- deployment dependency.

---

# 55. Pre-environment-verification Tool Actions

Before provider and account verification, Amo OS can still:

- create this register;
- list all known accounts;
- identify account owners;
- record current subscriptions;
- identify renewal dates;
- compare duplicated tools;
- select a password manager;
- design the future folder structure;
- prepare cancellation and migration checklists;
- prepare the post-environment-verification setup order.

Actual account verification should use current billing records and provider dashboards.

---

# 56. Post-environment-verification Tool Setup Order

Recommended order:

1. Secure the current owner-controlled development device.
2. Configure password manager.
3. Configure multi-factor authentication.
4. Configure owner-controlled email.
5. Configure Git and GitHub.
6. Recover repositories.
7. Configure cloud storage.
8. Create encrypted offline backup.
9. Verify Supabase and database ownership.
10. Verify Vercel or deployment ownership.
11. Install required development tools.
12. Audit existing subscriptions.
13. Connect only required integrations.
14. Add monitoring after deployment.
15. Review costs after the first operating month.

---

# 57. Tool Review Template

```text
TOOL REVIEW

Tool:
Review date:
Current status:
Projects supported:
Monthly or annual cost:
Usage evidence:
Value created:
Data accessed:
Security concerns:
Duplication:
Alternatives:
Migration difficulty:
Recommendation:
- Keep
- Restrict
- Downgrade
- Replace
- Pause
- Cancel

Next review:
Owner:
```

---

# 58. Future Tool Management Agent

A future Tool and Cost Management Agent may:

- maintain this register;
- detect upcoming renewals;
- compare usage and cost;
- identify duplicate tools;
- recommend cancellation;
- track permissions;
- detect provider dependence;
- prepare monthly cost summaries.

It may not:

- purchase subscriptions;
- cancel critical providers;
- change billing;
- expand permissions;
- transfer ownership;

without proper authority.

---

# 59. Tool Management Skill

A shared Skill should eventually be created:

`evaluate-tool-and-subscription`

It should:

1. identify the need;
2. inspect existing capabilities;
3. compare alternatives;
4. evaluate cost and value;
5. classify data and permissions;
6. assess provider risk;
7. define test and stop conditions;
8. recommend keep, buy, restrict, replace, or cancel;
9. update the register;
10. set the next review point.

---

# 60. Tool Register Failure Conditions

This register has failed when:

- subscriptions renew without review;
- cost is unknown;
- critical accounts are owned by another person;
- tools have unnecessary permissions;
- duplicate services remain unexplained;
- data cannot be exported;
- the Owner cannot revoke access;
- projects depend on forgotten credentials;
- trials convert automatically;
- unused tools continue charging.

---

# 61. Final Tool Rule

Amo OS should use tools to increase capability, not accumulate subscriptions, fragmented data, and hidden dependencies.

The final principle is:

> Own the account, understand the cost, limit the access, prove the value, preserve an exit path, and cancel anything that no longer earns its place.
