# AMO OS — DATA AUTHORITY POLICY

Version: 0.1  
Owner: Amo  
Authority: Foundational Data Governance Policy  
Primary Language: English  
Status: Active Draft  
Last Updated: 2026-08-04

## 1. Purpose

This policy defines who may access, create, change, export, share, archive, restore, or delete data inside Amo OS.

It applies to:

- personal information;
- project information;
- customer information;
- team information;
- financial records;
- repositories;
- databases;
- designs;
- media;
- Agent data;
- Skill data;
- analytics;
- credentials;
- backups;
- logs;
- messages;
- operational records.

The purpose is to ensure that data remains:

- owned;
- accurate;
- private;
- secure;
- traceable;
- recoverable;
- available only to authorized people and systems.

---

# 2. Core Data Principle

Access to data must be based on:

- legitimate responsibility;
- minimum necessary access;
- approved purpose;
- sensitivity;
- reversibility;
- accountability.

Possessing technical access does not automatically grant authority to use, modify, copy, disclose, or delete data.

The default rule is:

> No person, Agent, Skill, tool, or automation receives more data authority than its mission genuinely requires.

---

# 3. Final Data Authority

Amo is the final authority over Amo OS organizational data, subject to:

- applicable law;
- customer rights;
- contractual obligations;
- partner ownership;
- intellectual-property rights;
- data-protection obligations.

The Owner may:

- approve access;
- revoke access;
- assign custodians;
- require export;
- require correction;
- pause data processing;
- approve deletion;
- transfer ownership where legally and contractually permitted.

No Agent may override the Owner’s final authority.

---

# 4. Data Ownership Versus Data Custody

## Data Owner

The person or organization with final authority and responsibility for a category of data.

## Data Custodian

The person, Agent, team, or provider responsible for maintaining or operating the data.

## Data User

An authorized person or system using data for an approved purpose.

## Data Subject

The person the information describes.

## Important Distinction

A custodian does not automatically own the data.

Examples:

- a developer may maintain a database without owning customer data;
- an Agent may analyze financial records without owning them;
- a cloud provider may store files without receiving authority to reuse them;
- Amo may control a platform while customers retain rights over their personal data.

---

# 5. Data Authority Roles

## Owner

May approve access and high-impact data actions across Amo OS.

## Chief Executive Agent

May coordinate data use, recommend permissions, detect conflicts, and initiate reversible protective actions within approved boundaries.

It may not grant itself new access.

## Project Manager

May manage project data within an approved project scope.

It may not access unrelated projects without authorization.

## Data or System Administrator

May maintain:

- databases;
- storage;
- permissions;
- backups;
- technical access.

Administrative capability must not be used for unrelated inspection or disclosure.

## Finance Authority

May access approved financial records required for:

- accounting;
- reconciliation;
- forecasting;
- reporting;
- risk analysis.

## Internal Auditor

Normally receives broad read access and restricted write access.

It may create findings, reports, and incident records but should not silently alter the records it audits.

## Team Member

Receives only the access necessary for assigned responsibilities.

## Customer or External User

May access their own approved information and shared platform information according to role permissions.

## Agent, Skill, or Automation

Receives explicit machine authority defined by:

- mission;
- tools;
- access scope;
- data classification;
- allowed actions;
- expiration;
- audit requirements.

---

# 6. Data Classification

Every important data category should use one of the following classifications.

## Public

Information approved for public release.

Examples:

- published website pages;
- public marketing content;
- public product descriptions;
- approved portfolio items;
- public pricing.

## Internal

Information intended for Amo OS operations but not public distribution.

Examples:

- normal project notes;
- internal procedures;
- task plans;
- non-sensitive reports;
- internal meeting summaries.

## Confidential

Information whose unauthorized release could create meaningful harm.

Examples:

- business plans;
- unpublished product strategies;
- internal financial summaries;
- private team records;
- non-public project designs;
- customer support records.

## Highly Confidential

Information whose exposure could create serious financial, privacy, contractual, or reputational harm.

Examples:

- customer personal data;
- detailed financial records;
- private messages;
- identity information;
- unreleased commercial agreements;
- sensitive security findings.

## Restricted

Information requiring the strongest controls.

Examples:

- passwords;
- API keys;
- recovery codes;
- seed phrases;
- identity documents;
- production secrets;
- payment credentials;
- encryption keys;
- highly sensitive legal or financial records.

---

# 7. Default Authority by Classification

## Public Data

Authorized roles may:

- read;
- distribute;
- publish;
- reference.

Modification still requires content or project authority.

## Internal Data

Authorized team members and Agents may read when relevant.

Sharing outside the organization requires approval.

## Confidential Data

Access must be explicitly connected to role and project.

Export and sharing require stronger review.

## Highly Confidential Data

Access should be:

- explicitly approved;
- limited;
- logged;
- temporary where practical;
- protected through secure systems.

## Restricted Data

Access must be extremely limited.

Restricted data should never be provided to an Agent or tool unless absolutely necessary and specifically approved.

---

# 8. Standard Data Actions

This policy distinguishes between the following actions:

- Read;
- Create;
- Modify;
- Correct;
- Approve;
- Export;
- Copy;
- Share;
- Publish;
- Archive;
- Restore;
- Delete;
- Anonymize;
- Transfer Ownership.

Authority for one action does not grant authority for every other action.

For example:

- read access does not grant export authority;
- modify access does not grant deletion authority;
- export authority does not grant public-sharing authority;
- backup authority does not grant operational modification authority.

---

# 9. Read Authority

Read access should be granted when:

- the data are relevant to the role;
- the purpose is legitimate;
- no less-sensitive source is sufficient;
- access is consistent with user expectations;
- the access can be revoked.

## Read Restrictions

Do not access data merely because it may be interesting.

Do not inspect:

- private messages;
- customer records;
- financial details;
- employee information;
- unrelated project folders;

without a real operational reason.

---

# 10. Create Authority

Authorized users and systems may create data required by their role.

Examples:

- project managers create tasks and project records;
- finance staff create ledger entries;
- Agents create reports;
- customers create profile or transaction data;
- administrators create configuration records.

Created data must:

- use the correct source of truth;
- include required metadata;
- respect classification;
- avoid unnecessary personal information;
- have a responsible owner.

---

# 11. Modify Authority

Modification authority should be limited to data categories the role is responsible for maintaining.

Examples:

- a content manager may edit approved content;
- a project manager may update project status;
- a finance authority may create correction entries;
- an administrator may update technical configuration.

## Modification Rules

Important modifications should:

- preserve history;
- record who made the change;
- record when it changed;
- record why when material;
- trigger review where necessary.

---

# 12. Correction Authority

Correction is different from silent rewriting.

When correcting important records:

- preserve the original where appropriate;
- state the reason;
- create an adjustment or correction record;
- obtain approval when required;
- notify affected systems;
- verify dependent reports.

Financial, legal, security, and customer records require stronger correction controls.

---

# 13. Approval Authority

Approval authority means accepting information as official, publishable, operational, or final.

Approval may apply to:

- project definitions;
- financial periods;
- public content;
- production releases;
- customer-data exports;
- deletion requests;
- Agent access;
- policy changes.

No Agent may approve its own high-risk work when independent review is required.

---

# 14. Export Authority

Exporting data creates a new copy and therefore creates additional risk.

Exports should define:

- purpose;
- scope;
- recipient;
- classification;
- storage location;
- retention period;
- encryption requirement;
- deletion expectation.

## Restricted Export Conditions

Owner approval is normally required for exports containing:

- customer personal data;
- financial records;
- identity information;
- private messages;
- credentials;
- complete production databases;
- sensitive security records.

---

# 15. Copying Data

Copies should be created only when needed for:

- backup;
- testing;
- reporting;
- migration;
- analysis;
- handoff;
- recovery.

Copies must not become uncontrolled alternative sources of truth.

Every important copy should state whether it is:

- live;
- snapshot;
- backup;
- test data;
- export;
- archive;
- temporary working copy.

---

# 16. Sharing Authority

Sharing may occur:

- internally;
- with a customer;
- with a partner;
- with a provider;
- publicly.

Before sharing, confirm:

- recipient identity;
- recipient authority;
- approved purpose;
- minimum necessary scope;
- classification;
- secure delivery method;
- retention expectations.

Sensitive data must not be shared through insecure informal channels when safer methods exist.

---

# 17. Publication Authority

Publishing makes information accessible beyond the internal organization.

Public release should require approval when content includes:

- company statements;
- financial claims;
- customer information;
- personal information;
- product commitments;
- legal claims;
- controversial material;
- confidential project details.

Drafts are not approved public content.

---

# 18. Archive Authority

Archiving preserves information while removing it from active use.

Archive authority may be granted to:

- project managers;
- knowledge managers;
- administrators;
- backup operators;
- authorized Agents.

Archived items should include:

- status;
- date;
- owner;
- replacement or reason;
- retention rule;
- restoration method.

Archiving must not be used to hide unresolved incidents or failures.

---

# 19. Restore Authority

Restoration authority depends on impact.

## Low-Risk Restoration

Examples:

- restoring a deleted draft;
- restoring a development branch;
- restoring a nonproduction document.

This may be performed by an authorized project manager or administrator.

## High-Risk Restoration

Examples:

- production database;
- financial ledger;
- customer records;
- identity system;
- public production release.

This requires appropriate owner approval, validation, and recovery records.

---

# 20. Deletion Authority

Deletion is classified as:

- temporary deletion;
- recoverable deletion;
- permanent deletion;
- legal or privacy deletion;
- emergency isolation.

## General Rule

No critical or sensitive information may be permanently deleted without:

- authority;
- dependency review;
- retention review;
- backup decision;
- evidence;
- deletion record.

## Owner Approval Normally Required

- complete project deletion;
- repository deletion;
- production-data deletion;
- financial-history deletion;
- customer-record deletion;
- backup deletion;
- Agent or Skill history deletion;
- identity-record deletion.

---

# 21. Anonymization Authority

Data may be anonymized or pseudonymized for:

- testing;
- research;
- analytics;
- demonstrations;
- training;
- reporting.

Anonymization must remove or transform identifiers strongly enough to reduce re-identification risk.

Replacing a person’s name alone may not be sufficient.

---

# 22. Ownership Transfer

Transferring ownership of data or systems requires:

- clear authority;
- contractual basis where relevant;
- access transfer;
- backup transfer;
- credential rotation;
- source-of-truth update;
- confirmation of former access removal;
- handoff record.

This applies to:

- client projects;
- repositories;
- domains;
- databases;
- design files;
- customer records;
- media;
- project documentation.

---

# 23. Personal Data Authority

Personal information about Amo should be separated into:

- stable profile;
- current state;
- private working context;
- restricted personal data.

## Permitted Uses

Personal data may be used to:

- personalize advice;
- manage goals;
- coordinate projects;
- improve communication;
- support approved decisions.

## Restrictions

Personal data should not be:

- unnecessarily copied into every project;
- exposed to unrelated team members;
- stored in public repositories;
- used for unrelated commercial profiling;
- shared without owner approval.

---

# 24. Customer Data Authority

Customers retain applicable rights over their personal data.

Amo OS may process customer information only for approved purposes such as:

- account operation;
- service delivery;
- payments;
- support;
- security;
- legally appropriate analytics;
- customer-approved communication.

## Customer Access

Customers should normally be able to access information relevant to their own account.

## Customer Modification

Customers may update appropriate personal information.

Protected operational or financial history should not be directly overwritten without controlled procedures.

## Customer Deletion

Deletion requests should be evaluated against:

- legal retention;
- financial records;
- fraud prevention;
- contractual obligations;
- backup retention;
- operational dependencies.

---

# 25. Employee and Contractor Data

Access to worker information should be limited to legitimate management, payment, support, security, or compliance needs.

Protected information may include:

- compensation;
- personal contact details;
- performance records;
- identity information;
- private disputes;
- account activity.

Managers should not receive access to unrelated private data.

---

# 26. Financial Data Authority

Financial data are Highly Confidential or Restricted depending on content.

## Read Authority

May be granted to:

- Owner;
- authorized finance roles;
- Internal Auditor;
- relevant Project Manager;
- approved financial Agents.

## Modify Authority

May be granted only to approved financial operators and systems.

## Approval Authority

Material financial closure, correction, transfer preparation, and budget changes require the authority defined in the Approval Matrix.

## Financial History

Historical records should not be silently rewritten.

Use:

- correction entries;
- adjustments;
- reconciliations;
- audit logs.

---

# 27. Atlas Data Authority

Atlas requires strict project-specific controls because it involves:

- money;
- identities;
- accounts;
- platform activity;
- operational strategies;
- financial results.

## Owner

May access all authorized project data.

## Admin

May access operational data according to assigned responsibilities.

## Operations Staff

May access only the accounts, events, identities, or workflows assigned to them.

## Shareholder

May see only approved personal investment, share, and profit information.

## Accountant

May access financial records required for reconciliation but should not automatically receive unrelated identity credentials.

## Identity Manager

May manage approved identity prerequisites but should not automatically access full financial strategy or shareholder information.

## Restrictions

No role should receive complete access merely for convenience.

Credentials and identity documents should be isolated from ordinary operational dashboards.

---

# 28. Alireza Universe Data Authority

## Public Users

May access approved public profiles, content, products, and services.

## Registered Users

May access their own account and authorized subscriber content.

## Admins

May manage content, approved users, products, and moderation according to assigned scope.

## Owner

Retains full project authority.

## Restricted Areas

- payment details;
- private consultation records;
- private user documents;
- internal business-generation strategies;
- owner-only analytics;
- private partner information.

---

# 29. Morteza Carwash Data Authority

## Business Owner

May access all approved business records.

## Manager or Admin

May manage services, payments, workers, customers, and reports according to assigned scope.

## Worker

Should access only information necessary to perform assigned services.

## Customer

Should access:

- their profile;
- their vehicles;
- their services;
- their receipts;
- approved offers.

Customers must not see other customers’ information.

## Accountant

May access financial records but should not automatically receive unrelated customer notes or system administration authority.

---

# 30. Tarane Tattoo Data Authority

This project may process sensitive images, body photographs, personal symbolism, location, messages, and commercial records.

## Client

May access their own:

- profile;
- questionnaire;
- uploaded references;
- generated designs;
- purchases;
- booking requests;
- conversations.

## Artist

May access only information required for:

- approved design requests;
- bookings;
- customer communication;
- transactions.

## Admin

May access moderation and support data according to need.

## Owner

Maintains final platform authority.

## Sensitive Media Rules

Body photographs and private references should:

- be treated as Highly Confidential;
- use secure storage;
- have limited access;
- avoid unrelated AI or tool exposure;
- support deletion and retention controls;
- never be used publicly without explicit permission.

---

# 31. Repository Data Authority

## Read Access

May be granted to developers, Codex, reviewers, or Agents with a legitimate project need.

## Write Access

Should be limited to approved contributors.

## Main Branch Authority

Protected branches require review or controlled merge rules.

## Administrative Access

Repository deletion, transfer, visibility changes, and security configuration require Owner or approved administrator authority.

## Secrets

Real credentials must never be stored in repository history.

---

# 32. Database Authority

Database access should be separated into:

- read-only;
- operational write;
- schema modification;
- administrative;
- backup;
- restore.

A person or Agent who needs to read tables should not automatically receive schema or deletion authority.

Production access should be more restricted than development access.

---

# 33. Design and Media Authority

## Designers

May create and modify assigned design files.

## Developers

May access approved implementation assets.

## Marketing Roles

May access approved public media and campaign assets.

## Owner

Approves major branding, publication, and ownership transfers.

## Sensitive Media

Private user images, raw personal photography, and unreleased campaigns require limited access.

Editable source files should remain owner-controlled.

---

# 34. Agent Data Authority

Every Agent specification must define:

- readable data categories;
- writable data categories;
- prohibited data;
- export rights;
- retention;
- tool access;
- review date.

## Default Agent Authority

Agents should normally begin with:

- read-only access;
- narrow project context;
- no unrestricted export;
- no secret access;
- no permanent deletion;
- no authority to expand permissions.

Write authority should be granted only when needed and proven safe.

---

# 35. Skill Data Authority

A Skill inherits only the authority granted by the invoking role or Agent.

A Skill must not:

- create new permissions;
- access unrelated projects;
- export additional data;
- bypass approval;
- retain data beyond its defined need.

Skill documentation should declare data sensitivity and handling rules.

---

# 36. Automation Data Authority

Automation requires explicit definition of:

- trigger;
- source data;
- destination;
- transformation;
- write behavior;
- failure behavior;
- logs;
- approval requirements;
- pause control.

Automated data movement must not become invisible.

## High-Risk Automation

Owner review is required when automation:

- modifies financial records;
- contacts customers;
- exports personal data;
- deletes information;
- changes permissions;
- moves production data;
- affects public content.

---

# 37. Analytics Data Authority

Analytics should collect only information needed to understand:

- product usage;
- performance;
- conversion;
- reliability;
- customer experience;
- business health.

Avoid unnecessary collection of:

- private messages;
- detailed identity information;
- sensitive personal behavior;
- unrelated customer data.

Reports should use aggregated or anonymized data where practical.

---

# 38. Test and Development Data

Production-sensitive information should not be copied directly into development environments without necessity.

Preferred approaches:

- synthetic data;
- anonymized data;
- limited sample data;
- isolated test accounts.

When production data must be used:

- obtain approval;
- reduce the dataset;
- protect access;
- define deletion;
- avoid external exposure.

---

# 39. AI and External Tool Data Sharing

Before sending data to an AI model, plugin, API, or external provider, evaluate:

- what data are being sent;
- why they are needed;
- provider sensitivity;
- retention behavior;
- project authorization;
- whether redaction is possible;
- whether a safer tool exists.

Do not send Restricted information to external AI systems unless specifically approved and securely supported.

---

# 40. Data Access Requests

A request for access should state:

- requester;
- project;
- data category;
- action required;
- purpose;
- duration;
- tool or system;
- sensitivity;
- approval authority.

Temporary access should expire automatically where practical.

---

# 41. Data Access Review

Access should be reviewed:

- when a person joins;
- when a role changes;
- when a project changes stage;
- after an incident;
- when an Agent changes mission;
- when a contractor leaves;
- periodically for critical systems.

Unused and excessive access should be removed.

---

# 42. Data Logging

Important actions should be logged where practical.

Examples:

- logins;
- permission changes;
- exports;
- financial modifications;
- production-data changes;
- backup restoration;
- deletion;
- public publication;
- Agent write actions.

Logs should be protected from silent alteration.

---

# 43. Emergency Data Authority

During an incident, authorized systems may perform reversible protective actions such as:

- pausing automation;
- revoking sessions;
- disabling write access;
- isolating a database;
- creating a backup;
- preserving logs;
- restricting public access.

Permanent deletion, irreversible restoration, or major data transfer still requires proper approval unless immediate action is necessary to prevent severe harm.

All emergency actions must be recorded and reviewed.

---

# 44. Data Breach or Exposure

When unauthorized exposure is suspected:

1. contain access;
2. preserve evidence;
3. identify affected data;
4. identify affected people and systems;
5. revoke credentials;
6. notify the Owner;
7. assess notification duties;
8. restore safe operation;
9. document the incident;
10. update permissions and controls.

Do not conceal exposure to preserve reputation.

---

# 45. Data Retention

Data should be retained only as long as necessary for:

- operations;
- customer service;
- financial records;
- legal requirements;
- security;
- recovery;
- legitimate historical value.

Retention periods should eventually be defined per data category.

Expired data should be:

- deleted securely;
- anonymized;
- archived under approved controls.

---

# 46. Data Portability

Important organizational data must remain exportable.

Amo OS should avoid provider lock-in by maintaining portable forms of:

- code;
- documents;
- financial records;
- Agent definitions;
- Skill specifications;
- customer exports;
- database schemas;
- design files;
- decisions;
- backups.

Exports must preserve enough context to remain understandable.

---

# 47. Access Revocation

Access must be revoked when:

- employment or collaboration ends;
- role changes;
- project access is no longer required;
- compromise is suspected;
- Agent is paused or retired;
- tool is replaced;
- approval expires.

Revocation should include:

- sessions;
- API keys;
- repository access;
- databases;
- cloud storage;
- password-manager access;
- design tools;
- deployment providers;
- backups.

---

# 48. Data Authority Matrix

A central file named:

`02-governance/DATA_AUTHORITY_POLICY.md`

should eventually record permissions by:

- role;
- project;
- data category;
- classification;
- action;
- approval requirement.

Recommended action columns:

| Role | Data Category | Read | Create | Modify | Export | Share | Delete | Approver |
|---|---|---:|---:|---:|---:|---:|---:|---|

The matrix should be generated from approved project roles rather than maintained through memory alone.

---

# 49. Data Authority Review Questions

Before granting data authority, ask:

1. Does the role genuinely need this data?
2. Can less data satisfy the purpose?
3. Is read-only access enough?
4. Is the data sensitive?
5. Can the action be logged?
6. Can access expire?
7. What happens if the account is compromised?
8. Does the person or Agent need export rights?
9. Does the action require owner approval?
10. Can the authority be revoked quickly?

---

# 50. Final Data Rule

Amo OS must treat data as an owned responsibility, not as material available to anyone with technical access.

The final principle is:

> The right data must be available to the right person or system, for the right purpose, with the smallest necessary authority and a clear record of what happened.