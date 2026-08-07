# AMO OS — INCIDENT REPORT TEMPLATE

Version: 0.1  
Owner: Amo  
Authority: Standard Incident Documentation and Post-Incident Review Template  
Primary Language: English  
Status: Active Draft  
Last Updated: 2026-08-04

## 1. Purpose

This template defines how to document a formal Amo OS incident from detection through closure.

It exists to answer:

- What happened?
- When did it begin?
- When was it detected?
- Is harm still occurring?
- Who is coordinating the response?
- Which systems, people, money, data, or projects are affected?
- What is confirmed?
- What remains uncertain?
- What containment actions were taken?
- Did containment actually work?
- What evidence was preserved?
- How was operation recovered?
- What caused the incident?
- Which controls failed?
- What corrective and preventive work remains?
- Who owns each follow-up action?
- When may the incident be considered closed?

The purpose is to prevent:

- incidents being managed only through scattered messages;
- speculation being recorded as fact;
- conflicting timelines;
- evidence being lost;
- containment being assumed rather than verified;
- recovery being claimed without testing;
- blame replacing root-cause analysis;
- corrective work having no owner;
- repeated incidents without organizational learning.

---

# 2. Core Incident Reporting Principle

An incident report must separate:

- observation from interpretation;
- confirmed impact from potential impact;
- immediate cause from root cause;
- containment from recovery;
- resolution from closure;
- individual action from system weakness.

The final rule is:

> Record the incident truthfully enough that another qualified person can understand what happened, verify the response, recover the system, and prevent recurrence without reconstructing the event from memory.

---

# 3. Relationship to Other Amo OS Documents

Every formal incident report should comply with:

- `05-operations/INCIDENT_RESPONSE_PLAN.md`;
- `07-registers/INCIDENT_REGISTER.md`;
- `01-constitution/HUMAN_OVERRIDE_POLICY.md`;
- `07-registers/HUMAN_OVERRIDE_REGISTER.md`;
- `07-registers/RISK_REGISTER.md`;
- `07-registers/CHANGE_REGISTER.md`;
- `07-registers/TASK_REGISTER.md`;
- `07-registers/BACKUP_REGISTER.md`;
- `07-registers/DECISION_LOG.md`;
- `02-governance/DATA_AUTHORITY_POLICY.md`;
- `05-operations/NOTIFICATION_POLICY.md`;
- relevant Project Definition;
- relevant Agent and Skill specifications.

The Incident Register provides the live summary.

This template provides the full incident record and post-incident analysis.

---

# 4. When to Use This Template

Use the full template for:

- every SEV-1 incident;
- every SEV-2 incident;
- financial loss or serious financial uncertainty;
- customer or private-data exposure;
- account compromise;
- destructive or uncontrolled automation;
- failed human override;
- production outage with material impact;
- database corruption or loss;
- failed critical backup or restore;
- unauthorized communication;
- repository or ownership loss;
- repeated SEV-3 incidents;
- any event requiring formal external, legal, provider, or customer communication.

A compact incident report may be used for contained SEV-3 or SEV-4 events.

---

# 5. Incident File Structure

Recommended location:

```text id="4qd1bx"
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

For smaller incidents, these sections may remain inside one file.

Sensitive evidence should be stored separately with controlled access.

---

# 6. Incident Header

```text id="jxfkxg"
INCIDENT ID:
INCIDENT TITLE:
CATEGORY:
SEVERITY:
PRIORITY:
STATUS:
PROJECT OR DOMAIN:
DETECTED:
DECLARED:
CONTAINED:
RECOVERED:
RESOLVED:
CLOSED:
INCIDENT COMMANDER:
OWNER AUTHORITY:
TECHNICAL LEAD:
SECURITY LEAD:
DATA LEAD:
FINANCE LEAD:
COMMUNICATIONS LEAD:
REPORT OWNER:
LAST UPDATED:
NEXT UPDATE:
```

---

# 7. Report Status

Use one current report status.

## Draft

Information is incomplete and response is active.

## Active Incident Record

The file is the current operational report.

## Recovery Review

Containment is complete and recovery is being assessed.

## Post-Incident Review

Operational impact has ended and analysis is underway.

## Ready for Closure

Required evidence and corrective ownership are complete.

## Closed

Closure authority approved the report.

## Reopened

New evidence or recurrence requires renewed response.

---

# 8. Executive Summary

Write a brief, decision-ready summary.

Template:

```text id="cvxnbw"
On [date and time], [incident] affected [systems, users, data, or finances].

The incident was detected through [source].

Confirmed impact:
[brief confirmed impact]

Potential impact:
[brief potential impact]

Containment:
[what was stopped or restricted]

Recovery:
[current recovery state]

Root cause:
[confirmed root cause or current status]

Current decision or action required:
[next important action]
```

This section should remain understandable without reading the full report.

---

# 9. Incident Classification

## Category

Select one primary category:

- Security;
- Privacy;
- Financial;
- Data Integrity;
- Availability;
- Deployment;
- Backup and Recovery;
- Agent and Automation;
- Communication;
- Customer Safety;
- Operational;
- Provider;
- Compliance.

Secondary categories may be listed.

## Severity

Use:

- SEV-1 Critical;
- SEV-2 High;
- SEV-3 Moderate;
- SEV-4 Low.

## Priority

Use:

- P0 Immediate;
- P1 Urgent;
- P2 High;
- P3 Normal.

---

# 10. Severity Justification

Explain why the incident received its current severity.

Consider:

- active harm;
- financial exposure;
- customer impact;
- private data;
- production availability;
- ownership;
- recovery difficulty;
- legal or provider implications;
- uncertainty;
- recurrence.

Template:

```text id="jupxmj"
Current Severity:
Reason:
Confirmed Factors:
Potential Factors:
Conditions That Would Increase Severity:
Conditions That Would Reduce Severity:
```

Every severity change should appear in the timeline.

---

# 11. Incident Scope

Define the current known boundaries.

## Included

- affected systems;
- affected time period;
- affected users;
- affected data;
- affected financial records;
- affected providers;
- affected Agents or automations.

## Not Currently Affected

List systems checked and believed unaffected.

## Unknown

List unresolved boundaries.

Scope should be updated as evidence changes.

---

# 12. Initial Detection

Record:

```text id="0egxgl"
DETECTION TIME:
DETECTION SOURCE:
DETECTED BY:
INITIAL SIGNAL:
INITIAL EVIDENCE:
INITIAL ASSUMPTION:
FIRST ACTION:
TIME TO DECLARATION:
```

Possible detection sources:

- monitoring;
- customer report;
- Owner observation;
- reconciliation;
- audit;
- provider alert;
- Agent;
- failed test;
- failed deployment;
- backup verification.

---

# 13. Initial Incident Statement

Write what was known at declaration time.

Example:

> Atlas summary balances differed from verified platform account balances after a recent import. The exact affected period and cause were unknown. Further financial edits were paused while source records were preserved.

Do not rewrite the initial statement later to make early understanding appear more accurate than it was.

---

# 14. Confirmed Facts

List only information supported by evidence.

Recommended table:

| Fact ID | Confirmed Fact | Evidence | Confirmed By | Time |
|---|---|---|---|---|

Fact ID format:

```text id="ygxmsj"
FACT-<INCIDENT-ID>-<NUMBER>
```

Examples:

- one production key was committed;
- 41 duplicate transactions were created;
- login failed for 52 minutes;
- a public link was accessible without authentication;
- the automation continued after the first pause request.

---

# 15. Potential Impact

List plausible but unconfirmed effects.

| Potential Impact | Why Possible | Validation Required | Owner |
|---|---|---|---|

Potential impact must not be presented as confirmed.

Examples:

- additional users may have accessed the file;
- historical financial cycles may also be affected;
- the exposed credential may have been used;
- older backups may contain the same corruption.

---

# 16. Current Unknowns

Recommended table:

| Unknown | Why It Matters | Investigation Action | Owner | Status |
|---|---|---|---|---|

Examples:

- exact exposure duration;
- number of affected records;
- whether the token was used;
- last known-good backup;
- whether customer notification is required;
- whether the issue exists in other projects.

---

# 17. Affected Assets

Recommended table:

| Asset | Type | Environment | Owner | Impact | Current State |
|---|---|---|---|---|---|

Assets may include:

- repository;
- database;
- table;
- file bucket;
- deployment;
- domain;
- user accounts;
- Agent;
- Skill;
- provider;
- financial ledger;
- customer data.

---

# 18. Affected Users and Parties

Record where applicable:

- internal users;
- customers;
- administrators;
- partners;
- shareholders;
- providers;
- contractors;
- regulators or platforms.

Protect unnecessary personal information.

Recommended table:

| Group | Estimated Count | Confirmed or Potential | Impact |
|---|---:|---|---|

---

# 19. Financial Impact

For financial incidents, record:

```text id="m9rx0d"
CURRENCY:
CONFIRMED LOSS:
POTENTIAL EXPOSURE:
FROZEN AMOUNT:
DISPUTED AMOUNT:
RECOVERED AMOUNT:
AFFECTED ACCOUNTS:
AFFECTED PERIOD:
AUTHORITATIVE SOURCE:
LAST RECONCILED STATE:
```

Separate:

- confirmed loss;
- temporary difference;
- unavailable funds;
- possible exposure;
- expected recovery.

Do not force totals to match by changing source records.

---

# 20. Privacy Impact

Record:

```text id="5k6trb"
DATA TYPE:
CLASSIFICATION:
AFFECTED PEOPLE:
ACCESS METHOD:
EXPOSURE START:
EXPOSURE END:
UNAUTHORIZED RECIPIENTS:
DOWNLOAD POSSIBILITY:
SEARCH INDEXING POSSIBILITY:
CONTAINMENT:
DELETION OR REVOCATION:
NOTIFICATION REVIEW:
```

Do not include unnecessary private content inside the incident report.

---

# 21. Security Impact

Record:

```text id="t9hn1z"
COMPROMISED ACCOUNT OR ASSET:
AUTHENTICATION METHOD:
CREDENTIAL TYPE:
PRIVILEGE LEVEL:
SUSPICIOUS SESSIONS:
AFFECTED SYSTEMS:
PERSISTENCE RISK:
ROTATION STATUS:
ACCESS LOG PERIOD:
```

---

# 22. Data Integrity Impact

Record:

```text id="w9ia10"
AFFECTED TABLES OR FILES:
CORRUPTION TYPE:
AFFECTED RECORD COUNT:
AFFECTED DATE RANGE:
DUPLICATE COUNT:
MISSING COUNT:
INVALID RELATIONSHIPS:
LAST KNOWN-GOOD STATE:
BACKUP AVAILABLE:
RECONCILIATION STATUS:
```

---

# 23. Availability Impact

Record:

```text id="dd0hbk"
SERVICE:
OUTAGE START:
OUTAGE END:
TOTAL DOWNTIME:
DEGRADED FUNCTIONS:
UNAVAILABLE FUNCTIONS:
AFFECTED USERS:
WORKAROUND:
SERVICE RESTORED:
```

---

# 24. Agent or Automation Impact

Record:

```text id="ubmifk"
AGENT OR AUTOMATION:
ID:
VERSION:
TASK:
AUTHORITY LEVEL:
TOOLS USED:
ACTIONS TAKEN:
QUEUED ACTIONS:
PAUSE REQUESTED:
PAUSE EFFECTIVE:
MEMORY IMPACT:
EXTERNAL EFFECT:
```

---

# 25. Timeline

Maintain one chronological record.

Recommended table:

| Time | Event or Action | Actor | Evidence | Result |
|---|---|---|---|---|

Include:

- first signal;
- validation;
- declaration;
- severity changes;
- Owner notification;
- containment;
- evidence capture;
- access revocation;
- rollback;
- recovery;
- communications;
- resolution;
- closure.

Use one timezone consistently.

---

# 26. Timeline Standards

Each timeline entry should be:

- time-stamped;
- factual;
- concise;
- linked to evidence where possible;
- written without blame.

Weak:

> The developer broke everything.

Strong:

> 2026-08-04 18:42 — Migration `20260804_add_account_links` completed. Authentication failures began on the next application request.

---

# 27. Evidence Preservation

Evidence may include:

- logs;
- screenshots;
- transaction exports;
- database snapshots;
- access records;
- message IDs;
- commit hashes;
- provider alerts;
- file hashes;
- test results;
- backup files;
- user reports.

Preserve original evidence separately from analysis.

---

# 28. Evidence Index

Recommended table:

| Evidence ID | Description | Source | Collected | Location | Classification |
|---|---|---|---|---|---|

Evidence ID format:

```text id="fb1xgg"
EVD-<INCIDENT-ID>-<NUMBER>
```

---

# 29. Evidence Integrity

Where material, record:

- original filename;
- collection method;
- collector;
- timestamp;
- checksum;
- storage;
- access;
- whether the evidence changed.

Do not edit original evidence to improve presentation.

Create a separate working copy if redaction or annotation is required.

---

# 30. Immediate Containment Objective

State the immediate objective.

Examples:

- stop unauthorized access;
- stop duplicate transactions;
- stop outgoing communication;
- prevent more data loss;
- isolate compromised account;
- freeze financial edits;
- preserve source device;
- prevent automatic restart.

Containment is about stopping further harm, not fully repairing the system.

---

# 31. Containment Actions

Recommended table:

| Action | Owner | Start | Result | Verification | Override ID |
|---|---|---|---|---|---|

Possible actions:

- pause Agent;
- revoke token;
- rotate credential;
- disable public link;
- set database read-only;
- freeze financial workflow;
- stop queue;
- disable deployment;
- isolate provider;
- enable maintenance mode.

---

# 32. Containment Status

Use one status:

- Not Started;
- Partial;
- Believed Complete;
- Verified;
- Failed.

Explain the verification basis.

Example:

> Verified because the public link now returns unauthorized, access logs show no further requests, and the file was moved into private project storage.

---

# 33. Failed Containment

When containment fails, record:

- action attempted;
- expected result;
- actual result;
- why it failed;
- stronger action;
- severity change;
- incident escalation;
- evidence.

A failed pause or revocation should be treated seriously.

---

# 34. Human Overrides

List all overrides used.

| Override ID | Component | Action | Authority | Status |
|---|---|---|---|---|

Examples:

- Agent pause;
- production access revocation;
- financial freeze;
- deployment rollback;
- communication block.

---

# 35. Investigation Plan

Define:

1. questions to answer;
2. systems to inspect;
3. evidence required;
4. responsible investigator;
5. safe tools;
6. actions that must not occur;
7. expected outputs.

Investigation should not destroy evidence or worsen impact.

---

# 36. Investigation Status

Use:

- Not Started;
- Initial Analysis;
- Scope Analysis;
- Root-Cause Analysis;
- Awaiting Provider;
- Awaiting Data;
- Complete;
- Inconclusive.

---

# 37. Hypotheses

Recommended table:

| Hypothesis | Supporting Evidence | Contradicting Evidence | Status |
|---|---|---|---|

Status:

- Proposed;
- Investigating;
- Supported;
- Rejected;
- Confirmed.

Avoid choosing a root cause too early.

---

# 38. Root Cause

Use a structured statement:

> Because [system or control weakness], [triggering condition] caused [failure], resulting in [impact].

Example:

> Because financial imports had no unique transaction constraint or duplicate-detection review, the same source file was processed twice, creating duplicate transactions and overstating available capital.

---

# 39. Immediate Cause Versus Root Cause

## Immediate Cause

The direct event before failure.

Example:

- migration ran;
- key was committed;
- import was repeated;
- public link was created.

## Root Cause

The deeper system weakness that allowed the event to create harm.

Example:

- no production migration gate;
- no secret scanning;
- no idempotency control;
- no private-storage default.

Both should be recorded.

---

# 40. Contributing Factors

Possible contributing factors:

- unclear ownership;
- excessive access;
- missing tests;
- stale documentation;
- time pressure;
- poor handoff;
- weak monitoring;
- tool limitation;
- missing backup;
- conflicting instructions;
- manual workaround;
- incomplete review;
- poor data quality.

Contributing factors should explain context without replacing accountability.

---

# 41. Five-Why Analysis

Use when helpful.

```text id="ehx33e"
Problem:
Why 1:
Why 2:
Why 3:
Why 4:
Why 5:
Systemic Cause:
```

Do not force exactly five levels when the evidence does not support them.

---

# 42. Control Failure Analysis

Recommended table:

| Expected Control | Expected Behavior | Actual Behavior | Failure Reason |
|---|---|---|---|

Examples:

- test should detect;
- approval should stop;
- permission should deny;
- backup should restore;
- alert should notify;
- human override should pause;
- review should catch inconsistency.

---

# 43. Detection Analysis

Record:

- how incident was detected;
- whether detection was timely;
- what earlier signal existed;
- why it was missed;
- what monitoring should be added;
- whether false positives are a concern.

Useful measures:

- time to detect;
- time to declare;
- time to contain.

---

# 44. Response Analysis

Assess:

- what worked;
- what delayed response;
- where authority was unclear;
- where evidence was difficult to find;
- whether communication was effective;
- whether tools helped or failed;
- whether containment was proportional.

---

# 45. Recovery Objective

State the safe target state.

Examples:

- restore previous application release;
- restore ledger to last reconciled state;
- restore private access;
- rebuild repository under Owner control;
- resume manual operation without affected automation;
- restore data from verified backup.

---

# 46. Known-Good State

Record:

```text id="3h6pcc"
APPLICATION COMMIT:
RELEASE:
DATABASE BACKUP:
BACKUP ID:
CONFIGURATION:
PERMISSION STATE:
DESIGN VERSION:
LAST VERIFIED:
VERIFIED BY:
```

---

# 47. Recovery Plan

Recommended structure:

```text id="1a2qme"
RECOVERY OBJECTIVE:

PREREQUISITES:

STEPS:
1. ...
2. ...
3. ...

VALIDATION:

ROLLBACK IF RECOVERY FAILS:

RECOVERY OWNER:

APPROVAL:
```

---

# 48. Recovery Actions

Recommended table:

| Action | Owner | Result | Evidence | Status |
|---|---|---|---|---|

---

# 49. Recovery Status

Use one:

- Not Started;
- Planning;
- Restoring;
- Partially Restored;
- Validation Pending;
- Restored;
- Failed;
- Suspended;
- Manual Operation Active.

---

# 50. Recovery Validation

Verify where applicable:

- application availability;
- authentication;
- permissions;
- data integrity;
- financial totals;
- customer workflow;
- Agent restrictions;
- backup health;
- deployment;
- monitoring.

Recovery is not complete because the page opens.

---

# 51. Financial Recovery Validation

For money-related incidents:

- authoritative source identified;
- affected period defined;
- duplicate and missing records identified;
- corrections use approved method;
- original records preserved;
- totals reconcile;
- independent reviewer approves;
- current available and protected capital are separated.

---

# 52. Data Recovery Validation

Check:

- expected record counts;
- relationships;
- duplicate records;
- missing records;
- file links;
- permissions;
- historical data;
- application compatibility;
- reconciliation.

---

# 53. Security Recovery Validation

Check:

- credentials rotated;
- unauthorized sessions ended;
- access list reviewed;
- persistence removed;
- permissions reduced;
- logs monitored;
- affected devices or providers reviewed;
- restored systems remain secure.

---

# 54. Monitoring Phase

After recovery, define:

```text id="94dg1e"
MONITORING START:
MONITORING END:
METRICS:
ALERTS:
OWNER:
RECURRENCE TRIGGER:
ROLLBACK TRIGGER:
```

Monitor for:

- repeated errors;
- suspicious access;
- duplicate actions;
- data differences;
- support reports;
- provider instability;
- permission drift;
- financial mismatch.

---

# 55. Internal Communication

Record:

- who was informed;
- when;
- what was communicated;
- what action was requested;
- whether receipt was confirmed.

Recommended table:

| Time | Audience | Message Purpose | Sender | Status |
|---|---|---|---|---|

---

# 56. External Communication

Possible recipients:

- affected customers;
- provider;
- partner;
- contractor;
- platform;
- insurer;
- legal or compliance advisor.

Record:

- approval;
- message version;
- recipients;
- time;
- delivery;
- follow-up.

External communication should be factual and avoid unsupported claims.

---

# 57. Customer Communication Content

When required, communicate:

- what happened in understandable terms;
- what information or service was affected;
- what was done;
- what the customer should do;
- where to get help;
- what remains under investigation.

Do not include unnecessary technical or sensitive detail.

---

# 58. Provider Communication

Record:

```text id="8697we"
PROVIDER:
TICKET ID:
OPENED:
ISSUE:
EVIDENCE SENT:
PROVIDER RESPONSE:
CURRENT STATUS:
NEXT FOLLOW-UP:
```

---

# 59. Decision Log

List material incident decisions.

| Decision ID | Decision | Authority | Reason | Time |
|---|---|---|---|---|

Examples:

- shut down service;
- notify customers;
- restore backup;
- pause project;
- retire Agent;
- switch provider;
- accept degraded operation.

---

# 60. Task Register

List incident tasks.

| Task ID | Task | Owner | Priority | Status |
|---|---|---|---|---|

Separate:

- containment;
- investigation;
- recovery;
- communication;
- corrective;
- preventive.

---

# 61. Risk Register Updates

Record:

- risk that triggered;
- risk not previously identified;
- risk score change;
- failed control;
- new mitigation;
- owner.

Recommended table:

| Risk ID | Incident Effect | Required Update |
|---|---|---|

---

# 62. Change Register Updates

Permanent fixes should have Change IDs.

Examples:

- add constraint;
- change permission;
- add backup verification;
- replace provider;
- update Agent specification;
- add monitoring;
- change workflow.

The incident report should not act as the implementation plan for every permanent correction.

---

# 63. Corrective Actions

Corrective actions repair the specific incident damage.

Recommended table:

| Action ID | Corrective Action | Owner | Priority | Due or Trigger | Status |
|---|---|---|---|---|---|

Examples:

- restore records;
- rotate key;
- fix schema;
- reverse transaction;
- remove public access;
- correct report.

---

# 64. Preventive Actions

Preventive actions reduce recurrence.

Examples:

- add automated test;
- add database constraint;
- add access review;
- create Skill;
- improve backup;
- improve monitoring;
- change approval;
- reduce Agent authority;
- update documentation;
- improve handoff.

---

# 65. Action Quality Standard

Each action should have:

- one owner;
- one outcome;
- one priority;
- one completion condition;
- evidence;
- related Change or Task ID.

Weak:

> Improve security.

Strong:

> Add automated secret scanning to pull requests and block merges when verified credentials are detected.

---

# 66. Lessons Learned

Record:

## What Worked

- controls;
- people;
- tools;
- decisions;
- backups;
- communication.

## What Failed

- control;
- procedure;
- monitoring;
- handoff;
- documentation;
- authority.

## What Surprised Us

Unexpected behavior or dependencies.

## What Must Change

Specific organizational or technical learning.

---

# 67. Accountability Without Blame

The report should identify:

- decisions;
- actions;
- responsibilities;
- failed controls;
- authority;
- missing review.

It should avoid:

- humiliation;
- unsupported accusations;
- vague blame;
- hiding system weaknesses behind one person’s mistake.

The purpose is stronger accountability and safer systems.

---

# 68. Recurrence Analysis

For repeated incidents, record:

```text id="4t414r"
PREVIOUS INCIDENT:
SIMILARITY:
PREVIOUS CORRECTIVE ACTION:
WHY IT DID NOT PREVENT RECURRENCE:
STRONGER RESPONSE REQUIRED:
```

Recurrence may justify increased severity.

---

# 69. Incident Cost

Where practical, estimate:

- financial loss;
- recovery cost;
- provider cost;
- human time;
- project delay;
- customer support;
- opportunity cost;
- Agent or API cost.

Do not create false precision.

---

# 70. Incident Metrics

Record:

```text id="f2mlzh"
TIME TO DETECT:
TIME TO DECLARE:
TIME TO CONTAIN:
TIME TO RECOVER:
TIME TO RESOLVE:
TIME TO CLOSE:
DOWNTIME:
AFFECTED USERS:
AFFECTED RECORDS:
CONFIRMED LOSS:
POTENTIAL EXPOSURE:
```

---

# 71. Resolution Criteria

An incident may be marked Resolved when:

- active harm has stopped;
- recovery is complete or safe suspension is approved;
- critical functionality is stable;
- immediate impact is controlled;
- monitoring is active.

Resolution does not mean all corrective work is complete.

---

# 72. Closure Criteria

An incident may be Closed only when:

1. containment is verified;
2. recovery is validated;
3. impact is documented;
4. evidence is indexed;
5. root cause is sufficiently understood;
6. communications are complete;
7. corrective and preventive actions have owners;
8. related registers are updated;
9. post-incident review is complete;
10. closure authority approves.

---

# 73. Closure Decision

```text id="yhn5vf"
CLOSURE RESULT:
- Closed
- Closed with Follow-Up Tasks
- Remains Open
- Reopened

CLOSURE AUTHORITY:
DATE:
REASON:
OPEN FOLLOW-UP:
NEXT REVIEW:
```

---

# 74. Closed with Follow-Up Tasks

This status may be used when:

- operational incident work is complete;
- no active unacceptable risk remains;
- longer-term improvements are registered;
- every follow-up has an owner;
- closure does not hide unfinished work.

---

# 75. Post-Incident Review Meeting

Record:

```text id="4s9grc"
DATE:
FACILITATOR:
PARTICIPANTS:
MATERIAL REVIEWED:
DECISIONS:
DISAGREEMENTS:
ACTION ITEMS:
NEXT REVIEW:
```

The review should focus on evidence and system improvement.

---

# 76. Report Approval

Recommended approval:

## SEV-1

- Incident Commander;
- relevant specialist lead;
- Internal Systems Auditor;
- Amo.

## SEV-2

- Incident Commander;
- reviewer;
- Amo or delegated authority.

## SEV-3

- incident owner;
- project reviewer.

---

# 77. Confidentiality

Classify the report:

- Internal;
- Confidential;
- Highly Confidential;
- Restricted.

Sensitive evidence may require stronger classification than the main report.

The report should not expose:

- real secrets;
- unnecessary personal data;
- private customer content;
- sensitive security details outside authorized storage.

---

# 78. Redacted Version

When a broader audience needs the report, create a redacted copy.

The redacted version may remove:

- secret details;
- personal identifiers;
- security-sensitive paths;
- private financial records;
- customer content;
- evidence locations.

Do not alter the factual conclusion.

---

# 79. Report Update Rules

During an active incident:

- update current status;
- append timeline entries;
- preserve earlier understanding;
- identify changed conclusions;
- record severity changes;
- avoid rewriting history.

After closure, material changes require:

- reopened incident;
- appendix;
- controlled correction;
- version update.

---

# 80. Version History

| Version | Date | Change | Author | Approval |
|---|---|---|---|---|

---

# 81. Incident Summary Card

```text id="fstt5f"
INCIDENT SUMMARY

ID:
Title:
Severity:
Status:
Commander:
Detected:
Affected:
Confirmed Impact:
Potential Impact:
Containment:
Recovery:
Root Cause:
Decision Required:
Next Action:
Next Update:
```

---

# 82. Full Incident Report Template

```text id="jvop6f"
# [INCIDENT TITLE] — INCIDENT REPORT

Version:
Incident ID:
Category:
Severity:
Priority:
Status:
Project:
Classification:
Detected:
Declared:
Contained:
Recovered:
Resolved:
Closed:
Incident Commander:
Owner Authority:
Report Owner:
Last Updated:
Next Update:

## Incident Summary

## Severity Justification

## Scope

## Initial Detection

## Initial Incident Statement

## Confirmed Facts

## Potential Impact

## Current Unknowns

## Affected Assets

## Affected Users

## Financial Impact

## Privacy Impact

## Security Impact

## Data Integrity Impact

## Availability Impact

## Agent or Automation Impact

## Timeline

## Evidence Index

## Immediate Containment Objective

## Containment Actions

## Containment Verification

## Human Overrides

## Investigation Plan

## Investigation Status

## Hypotheses

## Immediate Cause

## Root Cause

## Contributing Factors

## Control Failure Analysis

## Detection Analysis

## Response Analysis

## Known-Good State

## Recovery Objective

## Recovery Plan

## Recovery Actions

## Recovery Validation

## Monitoring

## Internal Communication

## External Communication

## Provider Communication

## Incident Decisions

## Incident Tasks

## Risk Updates

## Change Updates

## Corrective Actions

## Preventive Actions

## Lessons Learned

## Recurrence Analysis

## Incident Cost

## Incident Metrics

## Resolution Criteria

## Closure Criteria

## Closure Decision

## Post-Incident Review

## Confidentiality

## Version History
```

---

# 83. Compact Incident Report

For contained lower-severity incidents:

```text id="m8o2z1"
INCIDENT ID:
TITLE:
SEVERITY:
STATUS:
DETECTED:
OWNER:

WHAT HAPPENED:

CONFIRMED IMPACT:

POTENTIAL IMPACT:

CONTAINMENT:

CAUSE:

RECOVERY:

EVIDENCE:

FOLLOW-UP TASKS:

RESOLVED:

CLOSED:
```

---

# 84. Rapid Incident Update Template

Use during active response:

```text id="go2h8s"
INCIDENT:
SEVERITY:
STATUS:
TIME:

WHAT CHANGED:
- ...

CONFIRMED IMPACT:
- ...

CONTAINMENT:
- ...

CURRENT UNKNOWNS:
- ...

RECOVERY:
- ...

DECISION REQUIRED:
- ...

NEXT ACTION:
- ...

NEXT UPDATE:
- ...
```

---

# 85. Financial Incident Report Addendum

```text id="h8hs45"
FINANCIAL INCIDENT ADDENDUM

Authoritative Ledger:
Affected Accounts:
Affected Period:
Currency:
Expected Total:
Actual Total:
Confirmed Difference:
Potential Difference:
Duplicate Records:
Missing Records:
Frozen Amount:
Recovered Amount:
Correction Method:
Independent Reviewer:
Reconciliation Evidence:
```

---

# 86. Privacy Incident Report Addendum

```text id="4ufqw8"
PRIVACY INCIDENT ADDENDUM

Data Type:
Classification:
Affected People:
Exposure Method:
Exposure Duration:
Publicly Accessible:
Downloaded:
Indexed:
Contained:
Deleted or Revoked:
Third Parties:
Notification Review:
Retention Hold:
```

---

# 87. Agent Incident Report Addendum

```text id="9be79o"
AGENT INCIDENT ADDENDUM

Agent:
Agent ID:
Version:
Supervisor:
Authority:
Task:
Trigger:
Inputs:
Tools:
Actions:
Prohibited Action:
Pause Attempt:
Pause Result:
Memory Impact:
Output Impact:
Related Skill:
Reactivation Conditions:
```

---

# 88. Backup Failure Addendum

```text id="a9osad"
BACKUP FAILURE ADDENDUM

Backup ID:
Asset:
Expected Backup:
Actual Condition:
Failure Type:
Last Known-Good Backup:
Restore Attempt:
Restore Result:
Current Exposure:
Temporary Protection:
Permanent Correction:
Next Restore Test:
```

---

# 89. Incident Report Quality Test

A strong report allows a qualified reviewer to answer:

- what happened;
- what was confirmed;
- what remained uncertain;
- what was affected;
- how harm was stopped;
- whether containment worked;
- what evidence exists;
- how recovery was verified;
- why the incident happened;
- which control failed;
- who owns prevention;
- whether closure is justified.

If those answers require searching messages or asking the responders to remember details, the report is incomplete.

---

# 90. Incident Report Failure Conditions

This template has failed when a completed report:

- mixes fact and speculation;
- has no reliable timeline;
- hides failed containment;
- lacks evidence;
- calls recovery complete without validation;
- identifies only an individual mistake as root cause;
- lacks corrective ownership;
- omits related changes and risks;
- closes before communication or follow-up is controlled;
- exposes secrets or unnecessary private data;
- rewrites earlier understanding;
- cannot explain why the incident should not recur.

---

# 91. Final Incident Report Rule

Amo OS should become stronger every time something goes wrong.

The final principle is:

> Preserve the facts, stop the harm, prove the recovery, identify the system weakness, assign the permanent correction, and close the incident only when the organization has truly learned from it.