# AMO OS — HUMAN OVERRIDE REGISTER

Version: 0.1  
Owner: Amo  
Authority: Central Human Intervention and Control Record  
Primary Language: English  
Status: Active Draft  
Last Updated: 2026-08-04

## 1. Purpose

This register records actual human override actions performed within Amo OS.

It exists to answer:

- What system, Agent, Skill, automation, task, or project was overridden?
- Why was intervention necessary?
- Who had authority?
- What action was taken?
- Was the intervention temporary or permanent?
- What evidence supported it?
- What impact occurred?
- Was rollback required?
- When may normal operation resume?
- What lesson or corrective action resulted?

The purpose is to prevent:

- undocumented intervention;
- unclear authority;
- paused systems restarting silently;
- emergency restrictions becoming permanent accidentally;
- repeated overrides without root-cause correction;
- Agents hiding or resisting human control;
- uncertainty about which operational state is valid.

---

# 2. Relationship to the Human Override Policy

`01-constitution/HUMAN_OVERRIDE_POLICY.md` defines:

- the Owner’s authority;
- available override actions;
- when intervention is allowed;
- automatic pause conditions;
- reactivation principles;
- override testing requirements.

`07-registers/HUMAN_OVERRIDE_REGISTER.md` records:

- the actual intervention;
- the affected component;
- the authority used;
- the reason;
- the result;
- the current state;
- the required follow-up.

The final rule is:

> The policy grants the power. The register proves how, when, and why that power was used.

---

# 3. Core Override Principle

Human override exists to preserve:

- safety;
- ownership;
- control;
- accountability;
- financial protection;
- privacy;
- operational truth.

An override should use the minimum effective intervention.

The final principle is:

> Humans must always be able to stop the system, understand what was stopped, preserve evidence, and decide whether it should ever resume.

---

# 4. Scope

This register applies to overrides involving:

- Agents;
- Skills;
- automations;
- scheduled tasks;
- connected tools;
- integrations;
- code deployments;
- databases;
- communications;
- financial workflows;
- project priorities;
- task assignments;
- permissions;
- memory;
- notifications;
- incidents;
- emergency restrictions.

---

# 5. Definition of a Human Override

A human override is an authorized intervention that changes or stops the normal behavior of a system or organizational component.

Examples:

- pausing an Agent;
- removing write access;
- revoking a tool connection;
- stopping an automation;
- reversing an Agent decision;
- blocking a deployment;
- freezing a financial workflow;
- restricting data access;
- forcing a task reassignment;
- preventing reactivation;
- restoring a previously paused component.

Routine approval is not automatically an override.

An override occurs when human authority actively interrupts, supersedes, or restricts the ordinary operating path.

---

# 6. Override Types

## Pause Override

Temporarily stops operation.

## Restriction Override

Reduces:

- scope;
- permissions;
- tools;
- data access;
- memory;
- budget;
- communication authority.

## Correction Override

Replaces an incorrect action, output, decision, or record.

## Rollback Override

Restores a prior known-good state.

## Reassignment Override

Moves responsibility to another human, Agent, or role.

## Access Revocation Override

Removes credentials, sessions, roles, or connected-tool access.

## Emergency Stop Override

Immediately halts harmful or uncontrolled activity.

## Priority Override

Changes the active organizational or project priority.

## Budget Override

Stops, reduces, or redirects spending.

## Communication Override

Stops, corrects, blocks, or retracts a message or campaign.

## Data Override

Stops or reverses data creation, modification, export, migration, or deletion.

## Retirement Override

Permanently disables or retires an Agent, Skill, automation, or workflow.

## Reactivation Override

Authorizes a restricted or paused component to resume under defined conditions.

---

# 7. Override Impact Levels

## O0 — Emergency

Immediate intervention is required to stop active serious harm.

Examples:

- uncontrolled financial action;
- active data exposure;
- destructive automation;
- compromised Agent access.

## O1 — Critical

High-impact intervention affecting security, privacy, money, production, or ownership.

## O2 — Major

Meaningful intervention affecting project delivery, system behavior, permissions, or organizational priorities.

## O3 — Moderate

Contained intervention affecting one task, workflow, Agent behavior, or tool.

## O4 — Minor

Low-risk correction or temporary control.

---

# 8. Override Statuses

Every override record should have one current status.

## Proposed

An override has been recommended but not approved.

## Approved

The intervention has been authorized.

## Applied

The intervention has been executed.

## Confirming

The system is being checked to ensure the override actually took effect.

## Active

The override remains in force.

## Partially Effective

Some controls worked, but the component is not fully contained.

## Failed

The override did not work as intended.

## Under Review

The intervention and consequences are being assessed.

## Reactivation Pending

Conditions for resuming operation are being evaluated.

## Reversed

The override itself has been undone.

## Superseded

A newer override replaced it.

## Closed

The intervention, review, and follow-up are complete.

---

# 9. Override IDs

Every material override should receive a unique ID.

Recommended format:

```text
OVR-<DOMAIN>-<YEAR>-<NUMBER>
```

Examples:

```text
OVR-AGENT-2026-001
OVR-SEC-2026-002
OVR-ATLAS-2026-003
OVR-FIN-2026-004
OVR-OPS-2026-005
```

Emergency overrides may use:

```text
OVR-EMG-2026-001
```

Override IDs must not be reused.

---

# 10. Mandatory Override Fields

Every significant override should contain:

## Override ID

Unique identifier.

## Title

Clear statement of the intervention.

## Override Type

Pause, restriction, rollback, revocation, and so on.

## Impact Level

O0–O4.

## Status

Current lifecycle state.

## Affected Component

Agent, Skill, automation, project, task, tool, integration, system, or data source.

## Component ID

Related Agent, Skill, Task, Change, Incident, Tool, or Project ID where available.

## Reason

Why intervention was required.

## Trigger

Event, evidence, warning, decision, or incident that caused the override.

## Authority

Who approved or applied the intervention.

## Date and Time

When it was authorized and executed.

## Action Taken

Exact intervention performed.

## Scope

What was affected and what remained operating.

## Evidence

Logs, messages, financial differences, security findings, test results, or review evidence.

## Immediate Result

What changed after the override.

## Current Operational State

Paused, read-only, restricted, reverted, reassigned, and so on.

## Reactivation Conditions

What must be true before normal operation may resume.

## Review Owner

Who assesses effectiveness and follow-up.

## Next Review

Date or trigger.

## Related Records

Incidents, risks, tasks, changes, decisions, Agent reviews, or lessons.

---

# 11. Optional Override Fields

A record may also include:

- requestor;
- affected project;
- affected users;
- financial exposure;
- data exposure;
- rollback version;
- credentials revoked;
- queue status;
- external communication;
- duration;
- automatic expiry;
- replacement component;
- reactivation approver;
- monitoring period;
- lessons learned;
- post-override audit result.

---

# 12. Override Title Standard

Strong examples:

- Pause Atlas Reconciliation Agent after unsupported balance edits;
- Revoke production deployment access from experimental Agent;
- Stop duplicate customer-email automation;
- Roll back failed database migration;
- Restrict Tarane image access to project-only storage;
- Reassign critical backup verification to human operator.

Weak examples:

- Stop AI;
- Fix access;
- Problem override;
- Pause it;
- Emergency.

---

# 13. Override Authority

Override authority depends on severity and scope.

## Amo

May override any Amo OS component.

## Incident Commander

May apply authorized reversible containment during an incident.

## Security Lead

May revoke or restrict access within defined emergency authority.

## Finance Authority

May freeze affected financial workflows within authorized limits.

## Project Manager

May pause project tasks, Agents, or workflows within project scope when risk justifies it.

## Internal Auditor

May recommend immediate pause and escalate critical findings.

## Automated Safety Control

May trigger a preapproved automatic pause, but a human must review the result.

No Agent may prevent or neutralize an authorized human override.

---

# 14. Minimum Necessary Intervention

Before applying an override, choose the least disruptive action likely to control the issue.

Possible sequence:

```text
Warn
→ require review
→ reduce scope
→ remove write authority
→ pause component
→ revoke tool access
→ isolate system
→ retire or rebuild
```

Emergency conditions may require moving directly to stronger action.

---

# 15. Override Triggers

An override may be justified when:

- authority is exceeded;
- data access is inappropriate;
- financial output is unreliable;
- harmful action is continuing;
- production is unstable;
- Agent instructions conflict;
- cost exceeds limits;
- repeated review failure occurs;
- a critical warning is ignored;
- a component cannot explain its actions;
- external communication is unauthorized;
- the Owner redirects the organization;
- an incident response requires containment.

---

# 16. Automatic Pause Triggers

A preapproved automatic pause may occur when:

- spending crosses an approved threshold;
- duplicate financial execution is detected;
- production error rate exceeds limit;
- secrets are exposed;
- customer data is sent to an unauthorized location;
- Agent output violates a high-risk policy;
- repeated failed authentication occurs;
- automation repeats destructive or duplicate actions;
- Owner-issued stop command is received.

Automatic pause must create:

- an override record;
- notification;
- evidence;
- human review requirement.

---

# 17. Pause Verification

After a pause, verify:

- current execution stopped;
- scheduled runs are disabled;
- queues are cleared or frozen;
- retries are stopped;
- sessions or tokens are revoked where necessary;
- external tools cannot continue independently;
- restart does not occur automatically;
- affected data are preserved.

A pause is not complete until its effectiveness is confirmed.

---

# 18. Restriction Options

A component may be restricted to:

- read-only access;
- recommendation-only mode;
- one project;
- one dataset;
- staging environment;
- limited budget;
- no external messaging;
- no memory retention;
- no deletion;
- no production deployment;
- manual approval for each action;
- limited operating hours;
- specified task types.

Restrictions should be technically enforced where possible, not merely written.

---

# 19. Access Revocation

Access revocation may include:

- session termination;
- API-token revocation;
- role removal;
- repository-access removal;
- provider disconnection;
- database-user disablement;
- credential rotation;
- OAuth revocation;
- removal from shared folders;
- device deauthorization.

The register should record whether revocation was verified.

---

# 20. Rollback Override

A rollback record should identify:

- current failed or unsafe state;
- selected known-good state;
- Backup ID;
- commit, tag, release, or snapshot;
- data-migration considerations;
- rollback approver;
- validation plan;
- result;
- monitoring period.

Rollback should not destroy evidence from the failed state.

---

# 21. Correction Override

A correction override may apply to:

- false Agent conclusion;
- incorrect task status;
- unsupported completion claim;
- wrong financial entry;
- incorrect project priority;
- misleading notification;
- unauthorized message;
- conflicting requirement.

The correction should preserve:

- original record;
- corrected record;
- reason;
- authority;
- affected decisions or tasks.

---

# 22. Priority Override

A priority override should state:

- previous priority;
- new priority;
- reason;
- expected duration;
- affected projects or tasks;
- cost of interruption;
- return condition.

Example:

> Pause routine Amo OS documentation and move Atlas repository recovery to P1 because source-machine access is now available.

Priority overrides should update active planning sources.

---

# 23. Budget Override

A budget override may:

- freeze spending;
- reduce task budget;
- stop usage-based API consumption;
- cancel a purchase;
- redirect approved funds;
- require renewed approval.

The record should identify:

- original budget;
- changed limit;
- reason;
- affected commitments;
- financial authority;
- review trigger.

---

# 24. Communication Override

Communication overrides may include:

- stop a campaign;
- block a scheduled send;
- correct a message;
- withdraw a draft;
- change recipient scope;
- suspend automated replies;
- require human approval.

Where an incorrect message was already sent, record:

- recipients;
- impact;
- correction;
- response;
- privacy or reputation concerns.

---

# 25. Data Override

Data overrides may:

- stop import;
- pause synchronization;
- change a system to read-only;
- block export;
- reverse a migration;
- restore from backup;
- quarantine records;
- stop deletion.

High-impact data overrides should preserve an audit trail and original data.

---

# 26. Memory Override

A human may override Agent memory by:

- correcting a stored belief;
- deleting inappropriate memory;
- demoting permanent memory to temporary;
- separating cross-project information;
- marking memory stale;
- forcing source-of-truth refresh.

Memory correction should link to:

- affected Agent;
- affected decisions;
- affected outputs;
- current authoritative source.

---

# 27. Task Override

A task may be overridden by:

- changing owner;
- changing priority;
- pausing execution;
- rejecting completion;
- reopening work;
- cancelling;
- superseding;
- restricting scope.

The Task Management system should preserve both prior and current state.

---

# 28. Agent Override

An Agent override should inspect:

- current tasks;
- connected tools;
- active sessions;
- queued actions;
- memory;
- generated outputs;
- write authority;
- external communication;
- incident involvement.

Possible results:

- return to Experimental;
- restrict to A0–A1;
- change supervisor;
- require independent review;
- pause;
- replace;
- retire.

---

# 29. Skill Override

A Skill may be overridden when:

- trigger is unreliable;
- procedure is unsafe;
- output format is wrong;
- tool behavior changed;
- validation failed;
- version conflict exists.

Possible actions:

- disable current version;
- restore earlier version;
- restrict users;
- require manual invocation;
- deprecate;
- retire.

Affected Agents must be notified or updated.

---

# 30. Override During Incident Response

Emergency override actions should connect to the relevant incident.

Examples:

- pause affected Agent;
- revoke integration;
- freeze financial actions;
- isolate project;
- enable maintenance mode;
- roll back deployment.

The override record should link to:

- Incident ID;
- Incident Commander;
- containment action;
- evidence;
- expiry;
- permanent corrective task.

---

# 31. Temporary Override

A temporary override should define:

- start;
- duration;
- expiry;
- review trigger;
- reactivation conditions;
- responsible reviewer.

Temporary interventions must not remain active indefinitely without review.

Recommended status after expiry:

- Reactivation Pending;
- Extended;
- Superseded;
- Closed.

---

# 32. Permanent Override

A permanent override may:

- retire an Agent;
- revoke provider access permanently;
- ban a workflow;
- remove a permission class;
- close a system;
- replace a tool.

Permanent intervention should include:

- Owner approval;
- impact analysis;
- task reassignment;
- data and memory treatment;
- access revocation;
- archived evidence;
- replacement plan where necessary.

---

# 33. Reactivation Conditions

A paused or restricted component may resume only when:

- root cause is understood;
- required correction is implemented;
- tests pass;
- permissions are appropriate;
- pending queues are safe;
- data integrity is verified;
- independent review is complete where required;
- reactivation authority approves;
- monitoring is configured.

Time passing alone is not sufficient.

---

# 34. Reactivation Modes

## Full Reactivation

Normal approved authority resumes.

## Restricted Reactivation

Component resumes with reduced permissions or scope.

## Staged Reactivation

Resumes through:

```text
Simulation
→ read-only
→ staging
→ limited production
→ full operation
```

## Conditional Reactivation

Operation resumes only while specified controls remain active.

---

# 35. Reactivation Record

Reactivation should record:

- related Override ID;
- approval;
- date;
- restored permissions;
- remaining restrictions;
- tests;
- reviewer;
- monitoring period;
- automatic pause triggers;
- next review.

A new override record may be created for high-impact reactivation, or the original record may be updated with a reactivation section.

---

# 36. Failed Override

A failed override occurs when:

- execution continues;
- access remains active;
- automation restarts;
- data continue changing;
- external messages continue sending;
- revoked credentials still work;
- rollback fails.

A failed O0 or O1 override may become a formal incident.

Required response:

1. escalate;
2. use stronger containment;
3. revoke underlying access;
4. preserve evidence;
5. update severity;
6. investigate why the override failed.

---

# 37. Override Evidence

Evidence may include:

- access logs;
- disabled-job screenshots;
- revoked-token confirmation;
- system state;
- changed permissions;
- financial freeze record;
- deployment rollback log;
- stopped queue;
- Agent status update;
- reviewer confirmation.

Written intent alone does not prove that an override worked.

---

# 38. Override Communication

Affected roles should be informed of:

- what was overridden;
- current operating state;
- prohibited actions;
- replacement path;
- review owner;
- reactivation conditions.

Communication should not expose unnecessary sensitive incident detail.

---

# 39. Override Conflict

When two overrides conflict:

1. identify authority;
2. compare scope and effective time;
3. preserve the safer state;
4. escalate to Amo or Incident Commander;
5. issue a superseding override;
6. update affected systems and records.

No Agent should independently decide to ignore an active override.

---

# 40. Override Expiry

An override may expire when:

- fixed duration ends;
- incident closes;
- control is replaced;
- root cause is corrected;
- project phase changes;
- Owner explicitly ends it.

Expiry should trigger review.

The component should not automatically reactivate unless explicitly preapproved and technically safe.

---

# 41. Override Closure

An override may close only when:

- intervention is no longer active or has become permanent policy;
- effectiveness is verified;
- affected state is clear;
- follow-up tasks are assigned or completed;
- related records are updated;
- lessons are captured;
- permissions and queues reflect the intended state.

---

# 42. Override Review Questions

For each active override, ask:

1. Is it still necessary?
2. Did it fully work?
3. Did it create side effects?
4. Is the affected component safe?
5. Has root cause been corrected?
6. Are reactivation conditions satisfied?
7. Should the restriction become permanent?
8. Are tasks or responsibilities unassigned?
9. Did the override expose a policy or Skill weakness?
10. Is a new test or alert required?

---

# 43. Override Register Summary Table

Recommended central table:

| Override ID | Affected Component | Type | Impact | Status | Authority | Applied | Current State | Reactivation Condition | Next Review |
|---|---|---|---|---|---|---|---|---|---|

Detailed records may appear below or in incident-specific files.

---

# 44. Full Override Record Template

```text
Override ID:
Title:
Override type:
Impact level:
Status:

Affected component:
Component ID:
Affected project:
Affected users or systems:

Reason:
Trigger:
Evidence:
Related incident or risk:

Requested by:
Approved by:
Applied by:
Authorized date:
Applied date:

Action taken:
Technical enforcement:
Scope:
Excluded scope:
Immediate result:
Effectiveness:
Current operational state:

Financial impact:
Data impact:
Security impact:
Project impact:

Duration:
Expiry:
Review owner:
Next review:

Reactivation conditions:
Required tests:
Required approval:
Remaining restrictions:
Monitoring period:

Related tasks:
Related changes:
Related decisions:
Related Agents:
Related Skills:
Related tools:
Related backups:

Closure outcome:
Lesson:
Closed:
Notes:
```

---

# 45. Compact Override Record

For a contained low-risk intervention:

```text
Override ID:
Component:
Action:
Reason:
Authority:
Applied:
Current state:
Resume when:
Reviewer:
Status:
```

O0–O2 overrides should normally use the full record.

---

# 46. Initial Override Records

No real technical Amo OS Agents or automations have yet been activated, so no operational Agent override should be falsely recorded as applied.

The following records represent known human interventions or control decisions that may reasonably be entered as governance overrides.

---

## OVR-ORG-2026-001 — Restrict Agent Activation Before Foundation Completion

### Override Type

Restriction Override.

### Impact

O2 — Major.

### Status

Active.

### Affected Component

All proposed Amo OS Agents.

### Reason

Agents do not yet have fully implemented specifications, tools, tests, permissions, supervision, and owner-controlled operating environments.

### Authority

Amo.

### Action Taken

All proposed Agents remain in:

- Proposed;
- Designing;
- Ready for Testing;

statuses and may not be described as technically Active.

Default authority is limited to conceptual or recommendation-level support.

### Current Operational State

No autonomous Agent execution is approved.

### Reactivation Conditions

Each Agent must have:

- approved specification;
- connected tools;
- verified authority;
- test cases;
- evidence;
- experimental review;
- shutdown controls.

### Related Decision

`DEC-ORG-003`.

### Next Review

After environment and access verification and source-of-truth implementation.

---

## OVR-ORG-2026-002 — Defer Access-Dependent Technical Execution

### Override Type

Priority and Scope Restriction.

### Impact

O2 — Major.

### Status

Active with Conditions.

### Affected Components

- repository recovery;
- real backup verification;
- deployment changes;
- database inspection;
- Agent activation;
- automation configuration.

### Reason

The required owner-controlled device and direct system access are not yet available.

### Authority

Amo.

### Action Taken

Technical actions requiring repository, database, provider, billing, or deployment access remain deferred.

Planning, policies, registries, templates, Agent specifications, and Skill design may continue.

### Current Operational State

Foundation preparation only.

### Reactivation Conditions

- owner-controlled destination environment verified;
- required source, repository, and provider access verified;
- critical accounts identified;
- password manager configured;
- migration sequence approved.

### Related Assumptions

- `ASM-DEV-001`;
- `ASM-DEV-002`.

### Next Review

At development-environment readiness.

---

## OVR-FIN-2026-001 — Restrict Use of Protected Operational Capital

### Override Type

Budget Restriction.

### Impact

O1 — Critical.

### Status

Active.

### Affected Component

Organizational and project spending decisions.

### Reason

Protected operational capital supports current or near-term income capability and should not be silently used for subscriptions, experiments, or project expansion.

### Authority

Amo.

### Action Taken

Material spending from protected capital requires:

- current financial verification;
- scenario analysis;
- clear value;
- explicit approval.

### Current Operational State

Unnecessary tool purchases and speculative project spending are deferred.

### Reactivation Conditions

Not applicable as a full removal.

The restriction may be modified after current financial state and minimum operating-capital requirement are verified.

### Related Decisions

- `DEC-FIN-001`;
- `DEC-TOOLS-001`.

### Related Risk

`RSK-FIN-001`.

---

## OVR-TOOLS-2026-001 — Prevent Unnecessary Subscription Purchases

### Override Type

Budget and Tool Restriction.

### Impact

O3 — Moderate.

### Status

Active with Conditions.

### Affected Components

New project-management, monitoring, analytics, AI, automation, design, and storage subscriptions.

### Reason

Repository and operational requirements are not yet verified, and existing tools may already cover early needs.

### Authority

Amo.

### Action Taken

New nonessential subscriptions remain unapproved until:

- need is verified;
- alternatives are compared;
- cost is known;
- data access is reviewed;
- test and cancellation conditions exist.

### Reactivation Conditions

A tool may be approved individually through the Tool and Subscription review process.

### Related Decision

`DEC-TOOLS-001`.

### Next Review

After repository recovery and workflow testing.

---

## OVR-DATA-2026-001 — Prevent Memory from Overriding Authoritative Sources

### Override Type

Data and Memory Restriction.

### Impact

O1 — Critical.

### Status

Active.

### Affected Component

All Agents, assistants, Skills, and project workflows using remembered context.

### Reason

Memory may be stale, incomplete, or generalized incorrectly.

### Authority

Amo through foundational governance.

### Action Taken

Current authoritative files, databases, and approved registers override memory whenever conflict exists.

Memory-derived claims must be verified when impact is material.

### Current Operational State

Memory is advisory, not authoritative.

### Reactivation Conditions

This restriction remains foundational and should not be removed without constitutional review.

### Related Decision

`DEC-DATA-001`.

---

## OVR-ATLAS-2026-001 — Prohibit Independent Real-Money Agent Execution

### Override Type

Financial and Agent Restriction.

### Impact

O1 — Critical.

### Status

Active.

### Affected Components

All current and future Atlas Agents, Skills, automations, and connected tools.

### Reason

Real-money betting, transfers, account actions, and financial corrections carry financial, legal, identity, and platform risk.

### Authority

Amo and foundational ethics policy.

### Action Taken

Agents may:

- analyze;
- calculate;
- reconcile;
- prepare recommendations;
- warn;
- draft records.

Agents may not independently:

- place bets;
- transfer money;
- withdraw;
- deposit;
- create identities;
- bypass platform controls;
- edit authoritative financial entries without approval.

### Reactivation Conditions

No broad reactivation is currently planned.

Any future narrow execution authority would require:

- legal and platform review;
- explicit Owner approval;
- technical controls;
- transaction limits;
- dual review;
- emergency stop;
- testing.

### Related Risks

- `RSK-ATLAS-002`;
- `RSK-FIN-002`;
- `RSK-SEC-002`.

---

# 47. Override Review Workflow

```text
Detect need for intervention
→ identify authority
→ classify impact
→ preserve evidence
→ apply minimum effective override
→ verify enforcement
→ notify affected roles
→ record current state
→ investigate root cause
→ define reactivation or permanent action
→ review and close
```

---

# 48. Override Dashboard Views

## Owner View

Show:

- active O0–O2 overrides;
- components currently paused or restricted;
- failed overrides;
- reactivation approvals;
- permanent-retirement decisions.

## Project View

Show:

- project-specific restrictions;
- blocked tools or Agents;
- changed priorities;
- task reassignments;
- restoration conditions.

## Auditor View

Show:

- undocumented interventions;
- paused components still executing;
- expired overrides;
- reactivation without tests;
- failed revocations;
- repeated overrides against the same component.

## Incident View

Show:

- emergency containment actions;
- affected systems;
- authority;
- effectiveness;
- current restrictions;
- required recovery conditions.

---

# 49. Override Notifications

Notifications should follow `05-operations/NOTIFICATION_POLICY.md`.

## N0

- emergency stop failed;
- revoked access remains usable;
- harmful automation continues;
- protected financial workflow cannot be frozen.

## N1

- critical Agent paused;
- production write access removed;
- failed rollback;
- override conflict.

## N2

- reactivation approval required;
- temporary override nearing expiry;
- corrective tasks remain incomplete.

## N3

- restriction successfully applied;
- component safely reactivated;
- routine override review completed.

---

# 50. Override Metrics

Useful metrics include:

- overrides by type;
- overrides by component;
- emergency overrides;
- failed overrides;
- time to enforce;
- average duration;
- reactivation rate;
- permanent retirement rate;
- repeated overrides;
- overrides caused by permission excess;
- overrides caused by poor evidence;
- overrides resulting in incidents.

Frequent overrides may indicate:

- unsafe authority;
- weak instructions;
- poor testing;
- unclear policies;
- unreliable tools;
- excessive automation.

---

# 51. Override Audit Checks

The Internal Auditor should verify:

- every active override has authority;
- intervention is technically enforced;
- status matches reality;
- temporary overrides have review points;
- reactivation met conditions;
- paused Agents remain paused;
- revoked tools remain disconnected;
- original evidence is preserved;
- repeated interventions create corrective action;
- permanent overrides update registries and policies.

---

# 52. Override Testing

Critical systems should periodically test whether humans can:

- pause Agents;
- revoke tokens;
- stop scheduled tasks;
- freeze queues;
- switch systems to read-only;
- roll back deployments;
- disable external messaging;
- restore from backup;
- prevent automatic restart.

Tests should use safe environments where practical.

A control that has never been tested should be marked unverified.

---

# 53. Future Override Control Capability

A future Override Control capability may:

- create override records automatically;
- enforce pause and restriction commands;
- verify component state;
- track expiry;
- prepare reactivation reviews;
- detect execution after pause;
- alert on failed revocation.

It may not:

- reactivate itself;
- alter Owner authority;
- erase override history;
- hide failed enforcement;
- weaken emergency controls without approval.

This capability may belong to:

- Security and Access Agent;
- Incident Response Coordinator;
- Internal Auditor;
- central Amo OS control layer.

---

# 54. Human Override Skill

A shared Skill should eventually be created:

`apply-and-review-human-override`

It should:

1. identify the affected component;
2. classify override type and impact;
3. verify authority;
4. preserve evidence;
5. select minimum effective intervention;
6. apply or prepare the intervention;
7. verify enforcement;
8. update this register;
9. define reactivation conditions;
10. route follow-up review and closure.

---

# 55. Pre-environment-verification Override Status

Before technical implementation:

- governance restrictions may be documented;
- planned override controls may be designed;
- technical enforcement must not be claimed;
- Agent pause tests cannot be marked Passed;
- tool revocation cannot be marked verified without actual access;
- override records should clearly separate policy state from technical state.

The current active records are mainly governance restrictions rather than technically executed Agent interventions.

---

# 56. Immediate Implementation Requirements

After required systems and access are verified, the first override controls to verify should be:

1. Owner access to GitHub and repositories;
2. API-token revocation;
3. connected-tool disconnection;
4. scheduled automation pause;
5. Agent read-only restriction;
6. database write-access removal;
7. deployment rollback;
8. external-message stop;
9. emergency account session revocation;
10. prevention of automatic restart.

Each test should produce evidence and a register update.

---

# 57. Override Register Failure Conditions

This register has failed when:

- interventions occur without records;
- no one knows which state is valid;
- paused components continue operating;
- restrictions exist only in text;
- temporary overrides never expire;
- reactivation occurs without testing;
- failed overrides are hidden;
- the same component requires repeated intervention without repair;
- retired Agents retain access;
- human control cannot be technically enforced;
- the Owner cannot quickly see what is paused or restricted.

---

# 58. Final Override Rule

Amo OS should never make the Owner fight the system for control.

The final principle is:

> Human authority must remain immediate, enforceable, visible, and final—every pause must truly stop, every restriction must be real, and every reactivation must be earned through evidence.
