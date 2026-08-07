# AMO OS — ACTIVE PROJECTS

Version: 0.2  
Status: Canonical Active Draft  
State Date: 2026-08-07  
Owner: Amo

## 1. Purpose

This document records the approved project portfolio order, current organizational statuses, documented missions, intended users, requirements, exclusions, risks, and proposed milestones.

It does not claim that described functionality is implemented.

## 2. Provenance

This document reconciles:

| Superseded source | SHA-256 |
|---|---|
| `ACTIVE_PROJECTS.md` | `ad8cf27af6809cc46426e0d02c341eb6723e9641697548b68a3d28d41f9202de` |
| `00_foundation/ACTIVE_PROJECTS.md` | `0472bef92cabea14bfc9244fca294ca895902facab5aefff4a62309faa01b70d` |

Those paths are historical provenance only.

## 3. Foundation Relationship

Amo OS Foundation is the operating framework and prerequisite for project work.

It is not a normal portfolio project and is not included in the ranking below.

## 4. Approved Portfolio

| Order | Project | Project ID | Status | Evidence boundary |
|---:|---|---|---|---|
| 1 | Project Atlas | `PRJ-ATLAS-001` | Recovering | Repository, data, formulas, deployment, and backup remain Unverified |
| 2 | Morteza Carwash | `PRJ-CARWASH-001` | Recovering | Repository, workflows, roles, financial outputs, deployment, and backup remain Unverified |
| 3 | Tarane Tattoo | `PRJ-TARANE-001` | Defining | Product intent exists; implementation and provider architecture remain Unverified |
| 4 | Alireza / Personal Platform | `PRJ-UNIVERSE-001` | Defining | Product intent exists; implementation and deployment remain Unverified |

`Recovering` is an approved organizational status. It does not mean recovery has succeeded.

## 5. Project Atlas

### Mission

Create an Owner-controlled operational and financial system for the documented surebet workflow, including identities, platform accounts, deposits, withdrawals, events, bet legs, bonuses, rollover, results, expenses, balances, and reconciliation.

### Intended Users

- Amo;
- approved operational staff;
- approved financial or reconciliation users;
- approved management views where required.

### Important Documented Requirements

- controlled identity and account relationships;
- deposits, withdrawals, money movement, events, and bet-leg records;
- bonus and rollover rules;
- daily and cycle reconciliation;
- visible unresolved differences;
- role-controlled access;
- mobile-friendly operation;
- reporting, export, audit history, backup, and recovery;
- independent validation of financial formulas.

### Proposed First Operational Boundary

A reliable operational ledger and reconciliation workflow. It should establish financial truth before broad automation or advanced analytics.

### Explicit First-Release Exclusions

- autonomous bet placement;
- automated account or identity creation;
- direct autonomous financial transfer;
- unrestricted production Agent authority;
- broad AI recommendations;
- large analytics or shareholder automation not required for the first controlled release.

### Principal Risks

- lost source or uncommitted work;
- incomplete or inconsistent financial data;
- incorrect or undocumented formulas;
- sensitive identity and account data;
- scope expansion before ledger truth;
- unsafe automation.

### Proposed Milestone

`MS-ATLAS-001 — Recover and Understand Atlas`

Completion requires verified Owner-controlled source, preserved uncommitted work, identified databases/assets, an independent clone, attempted build/tests, documented architecture, located financial sources, and registered gaps.

## 6. Morteza Carwash

### Mission

Create a practical role-based carwash operations system covering customers, vehicles, services, staff, payments, receipts, reporting, and understandable exports.

### Intended Users

- designated business owner;
- administrators and managers;
- workers;
- customers;
- accountant or reporting users.

### Important Documented Requirements

- authenticated, enforced roles;
- customer, vehicle, and service records;
- cash/bank payment distinction;
- receipt generation tied to authoritative transactions;
- accountant-readable exports and summary totals;
- responsive operation;
- backup, recovery, and beginner documentation.

### Proposed First Operational Boundary

Recover and stabilize the existing application before visual expansion. Verify workflows, data, roles, receipts, exports, totals, and deployment.

### Explicit Exclusions

- broad redesign before operational workflows are understood;
- unsupported flagship-level complexity;
- unlimited support or infrastructure obligations without an approved boundary.

### Principal Risks

- financial reports that do not reconcile;
- interface-only permissions;
- loss of customer records;
- mixed payment sources;
- receipts that do not match transactions;
- unclear ownership, support, or hosting obligations.

### Proposed Milestone

`MS-CARWASH-001 — Recover and Audit Existing Application`

Completion requires recovered source, identified data, inspected roles/exports/receipts, documented primary workflows, and a registered defect/requirement inventory.

## 7. Tarane Tattoo

### Mission

Define a privacy-safe AI-assisted tattoo design workflow that may later support artists, design sales, booking, and marketplace activity.

### Intended Users

- tattoo clients;
- approved tattoo artists;
- Owner/Admin users.

### Important Documented Requirements

- guided design discovery;
- approved reference-image handling;
- style and placement workflows;
- controlled design generation;
- artist review;
- consent, retention, deletion, and access rules;
- design ownership terms;
- safe purchasing or booking pathways;
- cost and generation limits.

### Proposed First Operational Boundary

A private design-request workflow for a controlled user group. Privacy and image architecture must be defined before customer-image implementation.

### Explicit First-Release Exclusions

- open multi-artist marketplace;
- public customer-image sharing;
- large social feed;
- automated artist verification;
- complex international payments or revenue sharing;
- unlimited generation;
- autonomous permanent memory of private stories;
- broad multi-artist booking automation.

### Principal Risks

- exposure of private body images or personal stories;
- unbounded scope;
- weak design quality or uniqueness;
- ownership conflict;
- marketplace fraud or moderation burden;
- uncontrolled AI/provider cost.

### Proposed Milestone

`MS-TARANE-001 — Define Safe Private Design Workflow`

Completion requires an approved first-release user/workflow, data classifications, storage/access design, consent/retention/deletion rules, a monetization test, and explicit deferral of marketplace expansion.

## 8. Alireza / Personal Platform

### Mission

Define a functional personal platform that can present identity, work, selected content, services, products, and controlled audience actions without allowing the long-term platform vision to overwhelm the first release.

### Intended Users

- initially Amo and approved administrators;
- later approved creators, customers, subscribers, partners, or visitors as defined by a future release.

### Important Documented Requirements

- sign-up/login and controlled roles;
- manageable public profile;
- content and link publishing;
- selected products or services;
- one clear first-release monetization/value path;
- mobile-friendly operation;
- controlled content management;
- data separation and export;
- performance-conscious motion or interactive elements.

### Proposed First Operational Boundary

One approved creator can create and manage a public profile, publish selected content and links, offer one product or service, and receive one controlled audience action.

### Explicit First-Release Exclusions

- full AI page generator;
- large marketplace or social network;
- extensive 3D world;
- advanced course or subscription catalog;
- investor data rooms;
- public user-generated applications;
- advanced Agent ecosystem.

### Principal Risks

- unbounded scope;
- design replacing functional workflows;
- too many user types or monetization models;
- performance problems;
- unclear product positioning;
- complex multi-user permissions;
- mixed private and public data.

### Proposed Milestone

`MS-UNIVERSE-001 — Define the Smallest Functional Personal Platform`

Completion requires an approved primary user, account/role model, content model, one value path, explicit exclusions, and an end-to-end success test.

## 9. Shared Capability Principles

Potentially reusable patterns include authentication, reporting, exports, notifications, administration, and file storage.

Reuse must follow evidence:

1. recover or define each project;
2. inspect real requirements and architecture;
3. identify genuinely reusable patterns;
4. standardize only when benefit exceeds migration cost;
5. do not rebuild stable work merely for consistency.

Project data remains separated. Atlas financial/identity information, Carwash customer records, Tarane private images, and Personal Platform public/private content must not be mixed.

## 10. Portfolio Controls

A project may move into broader implementation only when:

- Owner and purpose are clear;
- current state and first release are documented;
- repository/data control is verified where applicable;
- a primary task and review path exist;
- material risks are accepted or controlled;
- provider ownership is known where required;
- backup evidence exists;
- work can be reviewed and reversed.

No project receives broad autonomous Agent authority at the current stage.

## 11. Update Rule

Repository recovery may prove a different implementation state. When that happens:

1. record the evidence;
2. update the project through `02-governance/SOURCE_OF_TRUTH_POLICY.md`;
3. update this file and relevant registers;
4. do not rewrite historical provenance.
