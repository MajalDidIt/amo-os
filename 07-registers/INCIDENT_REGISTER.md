# AMO OS — INCIDENT REGISTER

Version: 0.1  
Owner: Amo  
Authority: Central Organizational Incident Record  
Primary Language: English  
Status: Active Draft  
Last Updated: 2026-08-04

## 1. Purpose

This register records every formal incident affecting Amo OS, its projects, systems, tools, Agents, Skills, finances, data, customers, or operations.

It exists to answer:

- What happened?
- When was it detected?
- Is damage still occurring?
- How severe is it?
- Who is coordinating the response?
- What systems, users, money, or data are affected?
- What has been contained?
- What remains unknown?
- What evidence has been preserved?
- What is the recovery status?
- What decisions are required?
- What follow-up work remains?
- Is the incident resolved or fully closed?

The purpose is to prevent:

- incidents being managed only through messages;
- unclear severity;
- conflicting containment actions;
- missing evidence;
- repeated incidents without lessons;
- resolved incidents being closed before follow-up is complete;
- uncertainty about the current operational state.

---

# 2. Relationship to the Incident Response Plan

`05-operations/INCIDENT_RESPONSE_PLAN.md` defines:

- incident categories;
- severity;
- declaration;
- command roles;
- containment;
- investigation;
- evidence preservation;
- recovery;
- communication;
- closure;
- post-incident review.

`07-registers/INCIDENT_REGISTER.md` records:

- each actual incident;
- its current status;
- its severity;
- its command structure;
- its impact;
- its actions;
- its recovery;
- its final outcome.

The final rule is:

> The response plan defines how incidents are managed. The register proves what actually happened and what remains unresolved.

---

# 3. Core Incident Register Principle

An incident is not controlled merely because someone is aware of it.

A controlled incident must have:

- one ID;
- one current severity;
- one Incident Commander where required;
- one timeline;
- visible containment;
- preserved evidence;
- clear recovery status;
- documented decisions;
- assigned follow-up.

The final principle is:

> During an incident, maintain one operational truth and update it as evidence changes.

---

# 4. Scope

This register applies to:

- security incidents;
- privacy incidents;
- financial incidents;
- data corruption;
- data loss;
- production outages;
- deployment failures;
- backup failures;
- account compromise;
- provider outages;
- Agent failures;
- automation failures;
- communication incidents;
- customer-safety incidents;
- repository loss;
- operational breakdowns;
- critical policy violations.

Minor defects that do not require coordinated response may remain ordinary tasks or changes.

---

# 5. Incident Statuses

Every incident should use one current status.

## Detected

A signal has been observed.

## Validating

The signal, scope, and authenticity are being checked.

## Declared

A formal incident has been opened.

## Active

Damage, investigation, or coordinated response is ongoing.

## Containing

Actions are being applied to stop further harm.

## Contained

Further damage is believed to be stopped.

## Investigating

Cause, scope, and impact are being determined.

## Eradicating

The active cause is being removed or corrected.

## Recovering

Safe operation or data is being restored.

## Monitoring

The system has been restored and is under increased observation.

## Resolved

The operational problem has been corrected or safely suspended.

## Post-Incident Review

Formal review and corrective planning are underway.

## Closed

Required response, review, communication, and follow-up are complete.

## Reopened

New evidence or recurrence has made the incident active again.

## False Positive

The original signal did not represent a real incident.

## Merged

The incident was combined with a broader related incident.

---

# 6. Incident IDs

Every formal incident should receive a unique ID.

Recommended format:

```text
INC-<DOMAIN>-<YEAR>-<NUMBER>
```

Examples:

```text
INC-ORG-2026-001
INC-ATLAS-2026-002
INC-SEC-2026-003
INC-DATA-2026-004
INC-FIN-2026-005
```

For a general organizational incident:

```text
INC-2026-001
```

Incident IDs must not be reused.

---

# 7. Incident Categories

## Security

Unauthorized access, exposed credentials, malicious activity, privilege abuse, or compromised systems.

## Privacy

Exposure, misuse, or unauthorized sharing of personal or confidential data.

## Financial

Incorrect balances, unauthorized spending, duplicate transactions, lost funds, or unreliable financial logic.

## Data Integrity

Corrupted, duplicated, deleted, incomplete, or incorrectly migrated data.

## Availability

Application, provider, database, authentication, or infrastructure outage.

## Deployment

Failed release, broken migration, incompatible production change, or rollback failure.

## Backup and Recovery

Missing backup, corrupted archive, inaccessible recovery package, or failed restore.

## Agent and Automation

Authority overreach, repeated actions, uncontrolled retries, false outputs, or failed shutdown.

## Communication

Unauthorized, incorrect, private, misleading, or mass communication.

## Customer Safety

System behavior or content creates meaningful harm or unsafe experience.

## Operational

Critical handoff, task, ownership, workflow, or coordination failure.

## Provider

External service outage, suspension, API failure, or provider-side data loss.

## Compliance

Possible violation of platform terms, contracts, regulations, licensing, or organizational restrictions.

---

# 8. Incident Severity

## SEV-1 — Critical

Confirmed or credible severe impact involving:

- major financial loss;
- customer or restricted-data exposure;
- critical account compromise;
- destructive production activity;
- organization-wide loss of access;
- uncontrolled harmful automation;
- project-survival threat.

Requires:

- immediate containment;
- immediate Owner notification;
- Incident Commander;
- formal post-incident review.

## SEV-2 — High

Serious impact or credible risk with limited or uncertain scope.

Requires:

- rapid containment;
- structured coordination;
- prompt escalation;
- formal incident record.

## SEV-3 — Moderate

Contained but meaningful operational impact requiring investigation and correction.

## SEV-4 — Low

Limited impact that benefits from incident tracking but can be handled through ordinary operational cadence.

---

# 9. Severity Change

Severity may change when:

- scope expands;
- data exposure is confirmed or disproven;
- financial impact becomes known;
- containment succeeds or fails;
- more systems are found affected;
- recovery becomes difficult;
- customer impact changes.

Every severity change should record:

- old severity;
- new severity;
- time;
- authority;
- reason;
- evidence.

Do not lower severity merely because activity has slowed.

---

# 10. Incident Priority

Incident priority may use:

## P0 — Immediate Response

Active critical damage.

## P1 — Urgent

Serious impact requiring priority over normal project work.

## P2 — High

Meaningful incident requiring timely response.

## P3 — Normal

Contained lower-severity incident.

Priority and severity are related but not identical.

---

# 11. Mandatory Incident Fields

Every formal incident should contain:

## Incident ID

Unique identifier.

## Title

Clear incident description.

## Category

Primary incident category.

## Severity

SEV-1–SEV-4.

## Priority

P0–P3.

## Status

Current lifecycle state.

## Detected Date and Time

When the first signal was observed.

## Declared Date and Time

When formal incident response began.

## Detection Source

Monitoring, user report, audit, provider alert, Agent, reconciliation, or other source.

## Incident Commander

Person or role coordinating response.

## Owner or Executive Authority

Final authority for major decisions.

## Affected Projects

Projects involved.

## Affected Systems

Repositories, databases, tools, services, Agents, automations, or devices.

## Incident Summary

Concise explanation of what is known.

## Confirmed Impact

Impact supported by evidence.

## Potential Impact

Impact that remains possible but unconfirmed.

## Current Unknowns

Important unresolved questions.

## Immediate Containment

Actions taken to stop further damage.

## Current Operational State

What is running, paused, restricted, degraded, or unavailable.

## Evidence Location

Where logs, screenshots, exports, records, or snapshots are preserved.

## Recovery Status

Current restoration state.

## Decision Required

Any Owner, financial, security, communication, or irreversible decision pending.

## Next Action

Most important current response action.

## Next Update Trigger

When the incident record or stakeholders should next be updated.

## Related Records

Risks, overrides, changes, backups, tasks, decisions, Agents, Skills, and tools.

---

# 12. Optional Incident Fields

A record may also include:

- affected users;
- affected customer count;
- affected records;
- financial exposure;
- actual financial loss;
- downtime;
- provider ticket;
- external parties;
- communication owner;
- legal review;
- forensic notes;
- root-cause status;
- known-good backup;
- rollback version;
- recovery time objective;
- actual recovery time;
- recurrence;
- public statement;
- regulator or provider notification;
- post-incident review date.

---

# 13. Incident Title Standard

Strong examples:

- Atlas ledger totals differ from verified account balances;
- Experimental Agent continued sending after pause command;
- Tarane customer image became accessible through a public link;
- Production database migration removed required account relationships;
- Amo OS Foundation archive failed restoration test.

Weak examples:

- Atlas issue;
- AI problem;
- Privacy thing;
- Database broken;
- Backup failure.

---

# 14. Incident Summary Standard

The summary should state:

- what happened;
- current impact;
- current containment state.

Example:

> A production deployment introduced an incompatible database migration that prevents customer login. Writes have been paused, the previous application version is being restored, and no confirmed data loss has been identified.

Avoid speculation and blame.

---

# 15. Confirmed Versus Potential Impact

Separate:

## Confirmed Impact

Supported by current evidence.

Examples:

- 32 records were duplicated;
- customer login failed for 47 minutes;
- one API key was published;
- €200 was charged incorrectly.

## Potential Impact

Plausible but not yet verified.

Examples:

- additional users may have accessed the link;
- more records may be inconsistent;
- historical calculations may also be wrong.

This distinction should remain visible in every major update.

---

# 16. Current Unknowns

Examples:

- exact number of affected records;
- whether a credential was used;
- whether all queued actions stopped;
- whether a backup is complete;
- whether customer notification is required;
- whether financial results are historically affected.

Unknowns should be assigned investigation actions where material.

---

# 17. Incident Commander

The Incident Commander should:

- maintain response coordination;
- assign roles;
- protect one operational timeline;
- prevent conflicting changes;
- track containment;
- route decisions;
- maintain communication cadence;
- control transition to recovery and closure.

For SEV-1 and significant SEV-2 incidents, one Incident Commander is mandatory.

---

# 18. Response Roles

A record may identify:

## Technical Lead

Investigates and repairs technical systems.

## Security Lead

Handles access, credentials, compromise, and evidence.

## Finance Lead

Handles balances, transaction freezing, and reconciliation.

## Data Lead

Handles data impact, correction, and validation.

## Communications Lead

Prepares approved internal and external updates.

## Evidence Recorder

Maintains timeline, actions, logs, and source references.

## Recovery Lead

Coordinates restoration and validation.

One person may perform several roles in a small incident.

---

# 19. Incident Timeline

Every material incident should maintain a timeline.

Recommended format:

| Time | Event or Action | Actor | Evidence | Result |
|---|---|---|---|---|

Timeline events may include:

- first alert;
- validation;
- declaration;
- Owner notification;
- Agent pause;
- access revocation;
- data snapshot;
- severity change;
- rollback;
- service restoration;
- customer notification;
- closure.

Use one consistent timezone.

---

# 20. Detection Source

Possible detection sources:

- automated monitoring;
- customer report;
- Owner observation;
- team report;
- financial reconciliation;
- Internal Auditor;
- Security Agent;
- provider alert;
- failed deployment;
- backup verification;
- test failure;
- unexpected Agent output.

Detection quality should be reviewed later.

---

# 21. Initial Validation

The initial validation should determine:

- whether the signal is real;
- whether damage is active;
- affected system;
- likely severity;
- immediate safe action;
- evidence to preserve.

When delay may increase serious harm, containment may begin before validation is complete.

---

# 22. Declaration Criteria

A formal incident should normally be declared when:

- SEV-1 or SEV-2 conditions are possible;
- several roles must coordinate;
- emergency authority is used;
- customer or private data may be affected;
- money may be lost;
- production or critical operations are unavailable;
- evidence preservation is required;
- external communication may be needed.

---

# 23. Containment Status

Containment may be classified as:

## Not Started

No control applied.

## Partial

Some harmful paths are stopped, but exposure remains.

## Believed Complete

Known active paths are stopped, but verification continues.

## Verified

Evidence confirms the harmful behavior or access has stopped.

## Failed

Containment did not stop the issue.

A record should not use `Contained` without stating the verification basis.

---

# 24. Containment Actions

Possible actions include:

- pause Agent;
- stop automation;
- revoke API tokens;
- terminate sessions;
- freeze financial workflow;
- remove deployment access;
- set database to read-only;
- disable public link;
- block outgoing communication;
- isolate provider;
- enable maintenance mode;
- preserve system snapshot.

Containment actions should link to `07-registers/HUMAN_OVERRIDE_REGISTER.md` where applicable.

---

# 25. Evidence Register

Evidence should be referenced, not necessarily copied into the public incident summary.

Possible evidence:

- logs;
- screenshots;
- transaction exports;
- database snapshots;
- access events;
- commit hashes;
- provider alerts;
- message IDs;
- file checksums;
- financial statements;
- system metrics;
- customer reports.

Sensitive evidence should remain access-controlled.

---

# 26. Evidence Index Template

```text
Evidence ID:
Description:
Source:
Collected:
Collected by:
Integrity or checksum:
Storage location:
Classification:
Related timeline event:
Notes:
```

Recommended evidence ID format:

```text
EVD-<INCIDENT-ID>-<NUMBER>
```

Example:

```text
EVD-INC-ATLAS-2026-001-03
```

---

# 27. Investigation Status

Investigation may be:

- Not Started;
- Initial Analysis;
- Scope Analysis;
- Root Cause Analysis;
- Awaiting Provider;
- Awaiting Data;
- Complete;
- Inconclusive.

An incident may begin recovery before root cause is fully known if safe containment exists.

---

# 28. Root-Cause Status

Possible statuses:

## Unknown

No reliable cause identified.

## Suspected

A likely cause exists but is unconfirmed.

## Confirmed

Evidence supports the identified cause.

## Multiple Causes

Several failures combined.

## External Provider Cause

The provider caused or materially contributed.

## Human and System Interaction

Human action combined with weak controls.

Root cause should explain why the system allowed the incident, not only the final visible error.

---

# 29. Root-Cause Statement

Recommended structure:

> Because [control or system weakness], [triggering action or condition] caused [failure], resulting in [impact].

Example:

> Because production migrations had no compatibility gate, a schema change was deployed before the matching application version, causing authentication failure.

---

# 30. Impact Assessment

Assess where relevant:

- financial loss;
- potential exposure;
- customer count;
- data classification;
- downtime;
- operational delay;
- project impact;
- legal or compliance impact;
- provider dependence;
- recovery cost;
- reputation;
- Owner workload.

Impact should be updated as evidence improves.

---

# 31. Financial Incident Fields

Financial incidents should additionally record:

- affected amount;
- currency;
- affected accounts;
- affected time period;
- authoritative source;
- disputed amount;
- frozen amount;
- reconciled amount;
- correction method;
- independent reviewer.

Original records must remain preserved.

---

# 32. Privacy Incident Fields

Privacy incidents should additionally record:

- data type;
- classification;
- affected people;
- access path;
- exposure duration;
- unauthorized recipients;
- containment;
- deletion or revocation status;
- notification review;
- retention or evidence hold.

---

# 33. Security Incident Fields

Security incidents should additionally record:

- compromised account;
- authentication method;
- credential type;
- privilege level;
- suspicious sessions;
- affected systems;
- credential rotation;
- access-log period;
- persistence risk;
- related vulnerabilities.

---

# 34. Data Incident Fields

Data incidents should additionally record:

- affected tables or files;
- record count;
- affected date range;
- corruption type;
- last known good version;
- backup availability;
- correction strategy;
- reconciliation method;
- residual uncertainty.

---

# 35. Agent Incident Fields

Agent or automation incidents should additionally record:

- Agent ID;
- version;
- task;
- tool access;
- authority level;
- instructions used;
- actions taken;
- queued actions;
- pause effectiveness;
- memory impact;
- review history;
- reactivation conditions.

---

# 36. Recovery Plan

A recovery plan should define:

- target safe state;
- source or backup;
- recovery owner;
- steps;
- dependency order;
- tests;
- rollback;
- communication;
- monitoring.

Recovery should not begin with a vague goal such as:

> Fix everything.

---

# 37. Known-Good State

The incident should identify where possible:

- known-good commit;
- release;
- database snapshot;
- Backup ID;
- configuration;
- permission state;
- verified report period.

Example:

```text
Known-good application release: v1.4.2
Known-good database backup: BKP-ATLAS-DB-2026-004
```

---

# 38. Recovery Status

Possible recovery statuses:

- Not Started;
- Planning;
- Restoring;
- Partially Restored;
- Validation Pending;
- Restored;
- Failed;
- Suspended;
- Manual Operation Active.

The register should state which functions are restored and which remain unavailable.

---

# 39. Recovery Validation

Before declaring recovery complete, verify where relevant:

- system availability;
- authentication;
- permissions;
- data integrity;
- financial totals;
- customer workflows;
- Agent or automation restrictions;
- backup availability;
- monitoring;
- external communication.

Recovery is incomplete if the system works but remains unsafe.

---

# 40. Monitoring Phase

After restoration, monitor:

- repeated errors;
- suspicious access;
- duplicate transactions;
- data mismatch;
- customer reports;
- queue behavior;
- spending;
- provider instability;
- performance;
- permission drift.

The monitoring period should reflect severity and recurrence risk.

---

# 41. Incident Updates

Major incident updates should contain:

```text
Incident:
Severity:
Status:
What changed:
Confirmed impact:
Containment:
Current unknowns:
Recovery:
Decision required:
Next update trigger:
```

Updates should include new material information.

Do not send empty repetitive updates.

---

# 42. Communication Status

Communication may be classified as:

- Internal Only;
- Owner Notified;
- Affected Team Notified;
- Provider Contacted;
- Customer Communication Drafted;
- Customer Communication Approved;
- Customer Communication Sent;
- Legal or Compliance Review;
- Public Communication;
- No External Communication Required.

External statements require appropriate authority.

---

# 43. Incident Decisions

Important decisions may include:

- shut down service;
- revoke access;
- use backup;
- notify customers;
- freeze funds;
- roll back release;
- pause project;
- replace provider;
- retire Agent;
- accept temporary degraded service.

Each major decision should link to `07-registers/DECISION_LOG.md`.

---

# 44. Related Overrides

Incident containment often creates overrides.

Examples:

- pause Agent;
- revoke deployment access;
- freeze financial workflow;
- block data export;
- stop email automation.

Each should link to its Override ID.

---

# 45. Related Changes

Permanent fixes should normally be tracked as changes.

Examples:

- add permission control;
- correct schema;
- replace formula;
- improve monitoring;
- migrate provider;
- update Agent specification;
- change Skill procedure.

The incident explains the failure.

The Change Register controls the permanent correction.

---

# 46. Related Risks

The incident should identify:

- known risk that triggered;
- new risk discovered;
- risk severity changes;
- controls that failed.

A triggered known risk should update `07-registers/RISK_REGISTER.md`.

---

# 47. Incident Tasks

Incident tasks may include:

- containment;
- evidence collection;
- investigation;
- reconciliation;
- restoration;
- testing;
- communication;
- monitoring;
- post-incident review;
- corrective changes.

P0 and P1 tasks should take priority over routine work where justified.

---

# 48. Incident Completion Versus Closure

## Resolved

The immediate operational issue is corrected or safely suspended.

## Closed

Additionally:

- impact is documented;
- evidence is preserved;
- required communication is complete;
- root cause is recorded;
- corrective tasks are assigned;
- post-incident review is complete;
- registers and policies are updated.

A resolved incident may remain open for days or weeks until learning and follow-up are complete.

---

# 49. Closure Requirements

An incident may close only when:

- containment is verified;
- recovery is complete or permanent suspension is approved;
- confirmed impact is documented;
- evidence is indexed;
- root cause is sufficiently understood;
- communication obligations are satisfied;
- follow-up tasks exist;
- related risks and changes are updated;
- required post-incident review is complete;
- Owner or authorized reviewer approves closure.

---

# 50. Post-Incident Review

SEV-1 and SEV-2 incidents require a formal review.

Recommended sections:

1. Executive summary;
2. What happened;
3. Timeline;
4. Impact;
5. Detection;
6. Containment;
7. Investigation;
8. Recovery;
9. Communication;
10. What worked;
11. What failed;
12. Root cause;
13. Contributing factors;
14. Corrective actions;
15. Preventive actions;
16. Lessons;
17. Ownership and deadlines.

---

# 51. Corrective Actions

Corrective actions repair the specific failure.

Examples:

- restore records;
- rotate credentials;
- patch code;
- correct formula;
- remove excessive permission;
- replace broken backup.

---

# 52. Preventive Actions

Preventive actions reduce recurrence.

Examples:

- add monitoring;
- add test;
- create Skill;
- change policy;
- improve approval;
- automate reconciliation;
- add backup verification;
- separate duties;
- update training or documentation.

---

# 53. Incident Recurrence

A recurrence should record:

- previous Incident ID;
- repeated cause;
- previous corrective action;
- why prevention failed;
- increased severity if appropriate;
- stronger required response.

Repeated incidents indicate that the system did not learn sufficiently.

---

# 54. False Positive Records

A false positive may still be useful to record when:

- the alert consumed meaningful effort;
- monitoring needs adjustment;
- the signal resembled serious harm;
- the event exposed a documentation gap.

Record:

- why the signal appeared;
- how it was disproven;
- whether detection logic should change.

---

# 55. Merged Incidents

Incidents should be merged when:

- one root cause affects several systems;
- several reports describe the same event;
- a broader incident already coordinates response.

The merged record should link to the primary Incident ID and preserve original evidence.

---

# 56. Central Incident Summary Table

Recommended table:

| Incident ID | Incident | Category | Severity | Status | Commander | Detected | Impact | Containment | Recovery | Next Action |
|---|---|---|---|---|---|---|---|---|---|---|

---

# 57. Full Incident Record Template

```text
Incident ID:
Title:
Category:
Severity:
Priority:
Status:

Detected:
Declared:
Detection source:
Reported by:
Incident Commander:
Owner or executive authority:

Affected projects:
Affected systems:
Affected Agents or automations:
Affected tools or providers:
Affected users:
Affected customers:
Affected data:
Affected finances:

Incident summary:
Confirmed impact:
Potential impact:
Current unknowns:
Current operational state:

Initial signal:
Validation:
Containment status:
Containment actions:
Containment evidence:

Investigation status:
Suspected cause:
Confirmed root cause:
Contributing factors:

Evidence location:
Evidence index:
Timeline location:

Known-good state:
Backup ID:
Rollback version:

Recovery plan:
Recovery owner:
Recovery status:
Recovery actions:
Recovery validation:
Monitoring plan:
Monitoring period:

Internal communication:
External communication:
Provider communication:
Decision required:

Related risks:
Related assumptions:
Related decisions:
Related changes:
Related overrides:
Related tasks:
Related Agents:
Related Skills:
Related tools:
Related backups:

Financial loss:
Potential financial exposure:
Downtime:
Customer impact:
Privacy impact:
Security impact:
Project impact:

Next action:
Next update trigger:
Next review:

Resolved:
Post-incident review:
Corrective actions:
Preventive actions:
Lessons:
Closed:
Closure authority:
Final notes:
```

---

# 58. Compact Incident Record

For a contained SEV-3 or SEV-4 incident:

```text
Incident ID:
Incident:
Severity:
Status:
Detected:
Owner:
Impact:
Containment:
Cause:
Recovery:
Follow-up:
Closed:
```

SEV-1 and SEV-2 incidents should normally use the full record.

---

# 59. Incident Folder Standard

Detailed incident files may use:

```text
incidents/
└── INC-<DOMAIN>-<YEAR>-<NUMBER>/
    ├── INCIDENT_REPORT.md
    ├── TIMELINE.md
    ├── EVIDENCE_INDEX.md
    ├── IMPACT_ASSESSMENT.md
    ├── RECOVERY_PLAN.md
    ├── COMMUNICATION_LOG.md
    ├── POST_INCIDENT_REVIEW.md
    └── CORRECTIVE_ACTIONS.md
```

Sensitive evidence should be stored separately with restricted access.

---

# 60. Initial Incident Register

No real technical Amo OS incident should be fabricated.

The organization is currently in a design and foundation stage, so the following records should remain possible initial entries only where the evidence supports formal incident treatment.

---

## INC-ORG-2026-001 — Amo OS Foundation Not Yet Preserved in Durable Storage

### Category

Backup, Recovery, and Continuity.

### Severity

SEV-3 — Moderate.

### Priority

P2 — High.

### Status

Active.

### Detected

2026-08-04.

### Detection Source

Foundation review and Backup Register creation.

### Incident Commander

Amo until operational Agents exist.

### Incident Summary

A substantial set of Amo OS foundation documents currently exists primarily within conversation history and has not yet been packaged into owner-controlled versioned files with verified independent backups.

### Confirmed Impact

- current documents are not yet organized in a durable repository;
- version history outside the conversation is not confirmed;
- no full restoration test exists.

### Potential Impact

- document loss;
- repeated reconstruction;
- conflicting copied versions;
- inability to provide complete Agent context.

### Current Operational State

Foundation drafting may continue, but the system should not be described as durably implemented.

### Containment

- consistent document names are being used;
- `07-registers/BACKUP_REGISTER.md` defines the required backup;
- packaging is now a registered change.

### Related Risk

`RSK-ORG-002`.

### Related Change

`CHG-ORG-2026-001`.

### Related Backup

`BKP-AMOOS-2026-001`.

### Recovery Plan

Export and package Foundation v1 into:

- owner-controlled repository;
- owner-controlled cloud archive;
- independent encrypted backup.

### Resolution Condition

Foundation v1 can be located, cloned or opened, and reconstructed without relying on conversation history.

### Closure Condition

- backup verified;
- restore test passed;
- inventory and manifest complete;
- source of truth declared.

---

## INC-DEV-2026-001 — Project Source Ownership and Recovery State Unverified

### Category

Operational, Security, and Continuity.

### Severity

SEV-3 — Moderate.

### Priority

P2 until source-machine access becomes available; P1 during migration.

### Status

Active with Limited Current Response.

### Detection Source

Repository continuity planning.

### Incident Summary

The current ownership, remote status, uncommitted work, account control, and backup condition of existing project repositories have not yet been directly verified.

### Confirmed Impact

Amo cannot currently prove complete independent recovery readiness for every project.

### Potential Impact

- local-only work loss;
- inaccessible repositories;
- missing Git history;
- exposed secrets;
- dependence on another person or device.

### Current Unknowns

- repository count;
- branch condition;
- uncommitted work;
- database ownership;
- local assets;
- existing remote backups.

### Current Operational State

Technical migration remains deferred until direct access and development-environment readiness.

### Containment

- no source deletion is authorized;
- repository recovery plan exists;
- owner-controlled GitHub is the approved future source;
- pre-transfer backup is required.

### Related Risks

- `RSK-DEV-001`;
- `RSK-DEV-002`;
- `RSK-SEC-001`.

### Related Change

`CHG-DEV-2026-001`.

### Related Override

`OVR-ORG-2026-002`.

### Resolution Condition

Every project source is inventoried and either verified recoverable or given a reconstruction plan.

### Closure Condition

Repositories, databases, and critical assets are transferred, verified, backed up, and owner-controlled.

---

# 61. Incident Review Workflow

```text
Collect new signals
→ validate
→ declare where required
→ assign severity and commander
→ contain
→ preserve evidence
→ investigate
→ recover
→ validate restoration
→ monitor
→ resolve
→ complete post-incident review
→ close
```

---

# 62. Incident Dashboard Views

## Owner View

Show:

- active SEV-1 and SEV-2 incidents;
- pending decisions;
- confirmed financial or customer impact;
- failed containment;
- recovery blockers;
- external communication requirements.

## Incident Commander View

Show:

- current timeline;
- owners;
- tasks;
- unknowns;
- containment;
- recovery;
- next update trigger.

## Project View

Show:

- incidents affecting the project;
- unavailable workflows;
- task interruptions;
- recovery status;
- corrective changes.

## Auditor View

Show:

- undeclared serious events;
- severity reductions without evidence;
- missing timelines;
- incomplete evidence;
- resolved incidents not reviewed;
- repeated incidents;
- overdue corrective actions.

---

# 63. Incident Notifications

Notifications should follow `05-operations/NOTIFICATION_POLICY.md`.

## N0

- active SEV-1;
- containment failed;
- major financial or privacy harm continues;
- emergency stop is ineffective;
- critical recovery is failing.

## N1

- SEV-2 declared;
- Owner decision required;
- customer notification may be required;
- known-good backup unavailable;
- severity increases.

## N2

- recovery blocked;
- provider response required;
- post-incident corrective decision pending;
- monitoring reveals possible recurrence.

## N3

- incident contained;
- recovery completed;
- routine post-incident review ready;
- SEV-3 incident resolved.

## N4

- low-impact false positive or routine closure with no action required.

---

# 64. Incident Metrics

Useful metrics include:

- incidents by category;
- incidents by severity;
- time to detect;
- time to declare;
- time to contain;
- time to recover;
- time to close;
- financial impact;
- affected users;
- failed containment;
- failed recovery;
- repeated incidents;
- incidents linked to known risks;
- overdue corrective tasks;
- incidents caused by Agents or Skills;
- false-positive rate.

Metrics must not encourage hiding or downgrading incidents.

---

# 65. Incident Audit Checks

The Internal Auditor should verify:

- serious events received Incident IDs;
- severity matches evidence;
- Commander is assigned;
- containment is real;
- evidence is preserved;
- confirmed and potential impact are separated;
- resolved incidents meet closure standards;
- corrective actions have owners;
- related risks, changes, and overrides are updated;
- repeated incidents are escalated;
- no incident is closed merely to improve reporting.

---

# 66. Incident Response Agent

The future Incident Response Coordinator may:

- create incident records;
- classify initial severity;
- assign response tasks;
- maintain timeline;
- collect evidence references;
- prepare updates;
- monitor containment and recovery;
- enforce closure requirements.

It may not:

- conceal incidents;
- lower severity without evidence;
- publish external statements;
- transfer funds;
- delete evidence;
- close its own SEV-1 incident without independent review.

---

# 67. Incident Response Skill

The shared Skill:

`run-incident-response`

should:

1. validate the signal;
2. classify category and severity;
3. create the incident record;
4. assign Incident Commander;
5. identify immediate containment;
6. preserve evidence;
7. route notifications;
8. coordinate investigation and recovery;
9. update related risks, changes, and overrides;
10. prepare post-incident review and closure.

---

# 68. Pre-environment-verification Incident Status

Before technical systems are directly accessible:

- continuity and governance incidents may still be recorded;
- technical impact must not be overstated;
- direct repository, database, deployment, and backup evidence remains incomplete;
- incidents should distinguish verified facts from recovery concerns;
- no technical containment or restore success should be claimed without evidence.

---

# 69. Immediate Incident Readiness Actions

The first incident-readiness actions should be:

1. create the incident folder template;
2. create timeline and evidence templates;
3. define Incident Commander responsibilities;
4. define Owner notification format;
5. link override and backup records;
6. verify emergency account-access procedures;
7. test Agent and automation pause controls after activation;
8. test one nonproduction recovery exercise;
9. prepare financial-incident reconciliation template;
10. prepare privacy-incident exposure checklist.

---

# 70. Incident Register Failure Conditions

This register has failed when:

- serious incidents remain only in messages;
- no single current status exists;
- severity is unclear;
- containment actions conflict;
- evidence is missing;
- confirmed and potential impact are mixed;
- recovery is claimed without testing;
- resolved incidents remain unreviewed;
- corrective actions have no owner;
- repeated incidents occur without stronger controls;
- the Owner cannot quickly understand what is happening and what decision is needed.

---

# 71. Final Incident Register Rule

Amo OS should remain truthful and coordinated when something goes wrong.

The final principle is:

> Give every serious incident one ID, one current truth, one responsible commander, visible containment, preserved evidence, tested recovery, and a lesson that changes the system.