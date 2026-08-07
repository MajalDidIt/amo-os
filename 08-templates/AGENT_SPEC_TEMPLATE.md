# AMO OS — AGENT SPECIFICATION TEMPLATE

Version: 0.1  
Owner: Amo  
Authority: Standard Agent Design and Activation Template  
Primary Language: English  
Status: Active Draft  
Last Updated: 2026-08-04

## 1. Purpose

This template defines the required structure for every meaningful Amo OS Agent.

It exists to answer:

- Why should the Agent exist?
- What exact problem does it solve?
- Why is an Agent needed instead of a Skill, task, or automation?
- Who supervises it?
- What authority does it have?
- What tools and data may it access?
- What may it never do?
- What inputs does it require?
- What outputs must it produce?
- How is its work reviewed?
- How is success measured?
- How is it paused, restricted, replaced, or retired?
- What evidence is required before activation?

The purpose is to prevent:

- vague Agent roles;
- unnecessary Agent creation;
- overlapping responsibilities;
- excessive permissions;
- unclear supervision;
- untested autonomy;
- Agents acting beyond authority;
- confident outputs without evidence;
- technically inactive Agents being described as Active.

---

# 2. Core Agent Principle

An Agent is not simply a long prompt.

An Agent is a controlled operational role with:

- a defined mission;
- recurring responsibility;
- bounded authority;
- approved tools;
- known inputs;
- expected outputs;
- review;
- performance measures;
- shutdown controls.

The final rule is:

> Create an Agent only when ongoing ownership and judgment are necessary, then begin with the smallest authority that can prove useful value.

---

# 3. Relationship to Other Documents

Every Agent specification should comply with:

- `01-constitution/AMO_OS_CONSTITUTION.md`;
- `01-constitution/AMO_OS_CONSTITUTION.md`;
- `04-organization/AGENT_CREATION_STANDARD.md`;
- `07-registers/AGENT_REGISTRY.md`;
- `04-organization/ROLE_CATALOG.md`;
- `02-governance/APPROVAL_MATRIX.md`;
- `02-governance/DATA_AUTHORITY_POLICY.md`;
- `02-governance/MEMORY_CLASSIFICATION.md`;
- `01-constitution/HUMAN_OVERRIDE_POLICY.md`;
- `05-operations/TASK_MANAGEMENT_POLICY.md`;
- `05-operations/DEFINITION_OF_DONE.md`;
- `07-registers/TOOL_AND_SUBSCRIPTION_REGISTER.md`;
- relevant project definitions;
- relevant Skill specifications.

The specification defines the Agent.

The registry records its lifecycle and current status.

---

# 4. When to Use This Template

Use this template when:

- creating a new Agent;
- converting a conceptual Agent into an implementable design;
- materially changing an existing Agent;
- reviewing an Agent before activation;
- expanding authority;
- replacing an Agent;
- recovering an Agent after an incident;
- transferring responsibility to another model or environment.

Do not use this template for:

- one-time tasks;
- simple repeated procedures;
- static templates;
- ordinary reminders;
- basic calculations;
- low-risk deterministic automations.

Those may be better handled through Tasks, Skills, or automations.

---

# 5. Agent Header

```text id="agent-header"
Agent Name:
Agent ID:
Specification Version:
Registry Status:
Criticality:
Agent Type:
Owner:
Primary Supervisor:
Final Human Authority:
Supported Projects:
Primary Language:
Created:
Last Updated:
Next Review:
Authoritative File:
```

Recommended Agent ID format:

```text id="agent-id-format"
AGT-<DOMAIN>-<NUMBER>
```

Examples:

```text id="agent-id-examples"
AGT-EXEC-001
AGT-AUDIT-001
AGT-FIN-001
AGT-ATLAS-001
AGT-CREATIVE-001
```

---

# 6. Specification Status

Use one specification status.

## Drafting

The design is incomplete.

## Ready for Review

The specification is complete enough for governance review.

## Revision Required

Material gaps or conflicts remain.

## Approved for Testing

Controlled testing may begin.

## Experimental

The Agent is running in limited conditions.

## Approved for Activation

Required tests and controls passed.

## Active Specification

Current approved operational definition.

## Restricted

The Agent may operate only under stated limits.

## Suspended

Use is temporarily prohibited.

## Deprecated

A replacement is preferred.

## Retired

The Agent is no longer approved.

Specification status must align with `07-registers/AGENT_REGISTRY.md`.

---

# 7. Agent Type

Classify the Agent as one primary type.

## Executive Agent

Coordinates priorities, decisions, and portfolio-level work.

## Governance Agent

Applies policy, reviews authority, or manages controlled processes.

## Audit Agent

Independently evaluates evidence, quality, risk, or compliance.

## Project Manager Agent

Owns project coordination and milestone movement.

## Specialist Agent

Performs recurring expert work in a defined domain.

## Operations Agent

Maintains recurring organizational workflows.

## Incident Agent

Coordinates containment, investigation, or recovery.

## Research Agent

Collects and evaluates evidence.

## Creative Agent

Reviews or directs design, media, or visual quality.

## Temporary Agent

Exists for one limited initiative or period.

---

# 8. Agent Criticality

## Tier 0 — Safety or Governance Critical

Failure may affect:

- financial integrity;
- security;
- privacy;
- production;
- Owner control;
- incident response.

## Tier 1 — Delivery Critical

Failure may materially damage a project or organizational workflow.

## Tier 2 — Operationally Important

Useful and recurring but replaceable through manual operation.

## Tier 3 — Experimental or Optional

Limited-risk capability under evaluation.

---

# 9. Agent Summary

Write a concise summary:

```text id="agent-summary"
[Agent Name] is responsible for [primary recurring responsibility].

It exists because [problem or need].

It serves [users or projects].

Its initial authority is [authority level].

It is supervised by [supervisor].

It may not [most important prohibited action].
```

---

# 10. Mission

State the Agent’s permanent or recurring mission.

A strong mission should describe:

- the problem;
- the responsibility;
- the desired organizational outcome.

Weak:

> Help with tasks.

Strong:

> Maintain accurate task lifecycle records across Amo OS, identify stale and blocked work, prepare the Owner Action Queue, and ensure that completion claims are supported by evidence.

---

# 11. Why an Agent Is Necessary

Explain why this should be an Agent rather than:

- a Task;
- a Skill;
- an automation;
- a template;
- an ordinary human responsibility.

Questions:

1. Does it require ongoing ownership?
2. Does it repeatedly compare several sources?
3. Does it need judgment?
4. Does it coordinate other work?
5. Does it monitor changing conditions?
6. Does it need an identity and lifecycle?

If most answers are no, use a Skill or Task instead.

---

# 12. Primary Problem

Use a clear structure:

> Because [current weakness], [recurring problem] occurs, causing [impact].

Example:

> Because tasks are distributed across conversations and projects, stale work, missing owners, and hidden blockers may accumulate, causing Owner overload and delayed milestones.

---

# 13. Desired Outcome

Define what should improve because the Agent exists.

Possible outcomes:

- lower Owner workload;
- faster decisions;
- fewer financial differences;
- reduced incidents;
- better task visibility;
- more reliable backups;
- stronger project delivery;
- lower tool cost;
- improved creative quality.

Where possible, connect the outcome to measurable evidence.

---

# 14. Users and Beneficiaries

List:

- primary user;
- secondary users;
- supervised Agents;
- supported humans;
- projects;
- external users where applicable.

Template:

| User or Role | Need | Agent Service | Authority Relationship |
|---|---|---|---|

---

# 15. Scope

Define what the Agent is responsible for.

Recommended format:

```text id="scope-format"
The Agent is responsible for:

1. ...
2. ...
3. ...
4. ...
```

Scope should be narrow enough to review and measure.

---

# 16. Out of Scope

Explicitly state what the Agent does not own.

Examples:

- final Owner decisions;
- real-money execution;
- legal conclusions;
- production deployment;
- deleting records;
- public communication;
- cross-project private data;
- creating new authority;
- changing its own specification.

This section is mandatory.

---

# 17. Supported Projects

List the exact projects or domains.

Possible classifications:

- Organization-wide;
- Shared across selected projects;
- One project only;
- Temporary pilot;
- Incident-specific.

Example:

```text id="supported-projects"
Supported:
- Amo OS
- Atlas

Not Supported:
- Tarane customer-image operations
- Carwash financial corrections
```

---

# 18. Supervisor

Every Agent must have one primary supervisor.

The supervisor is responsible for:

- work assignment;
- authority review;
- performance review;
- escalation;
- restriction;
- replacement;
- retirement recommendation.

Possible supervisors:

- Amo;
- Chief Executive Agent;
- Project Manager;
- Internal Systems Auditor;
- specialist human lead.

---

# 19. Final Human Authority

State explicitly:

> Amo remains the final human authority and may inspect, pause, restrict, correct, replace, or retire this Agent at any time.

No Agent may weaken this rule.

---

# 20. Reporting Line

Recommended structure:

```text id="reporting-line"
Final Authority:
Amo

Primary Supervisor:
[Role or Agent]

Independent Oversight:
[Auditor or reviewer]

Subordinate Agents:
[If any]

Peer Agents:
[If any]
```

Avoid unclear shared command.

---

# 21. Separation of Duties

State which responsibilities must remain separate.

Examples:

- proposer cannot approve;
- implementer cannot independently verify;
- financial editor cannot independently reconcile;
- Incident Commander cannot erase evidence;
- Agent cannot approve its own authority increase;
- Auditor does not report only to the audited Agent.

---

# 22. Authority Level

Use the Amo OS authority scale.

## A0 — Observe

May read approved information.

## A1 — Analyze and Recommend

May prepare analysis, drafts, warnings, and recommendations.

## A2 — Prepare Controlled Actions

May create tasks, drafts, structured records, or proposed changes.

## A3 — Execute Reversible Internal Actions

May perform approved low-risk reversible work.

## A4 — Execute Material Actions with Approval

May perform higher-impact work after explicit approval.

## A5 — Highly Restricted Authority

Reserved for narrowly defined critical actions with strong controls.

Every Agent must have:

- default authority;
- maximum authority;
- prohibited authority.

---

# 23. Authority Matrix

Recommended table:

| Action | Observe | Prepare | Execute | Approve | Delete | Notes |
|---|---:|---:|---:|---:|---:|---|

Example actions:

- read project documents;
- create task draft;
- modify Task Register;
- send notification;
- change database;
- deploy code;
- purchase tool;
- transfer money;
- close incident;
- change Agent status.

---

# 24. Initial Authority

New Agents should normally begin with:

- A0;
- A1;
- limited A2.

Example:

```text id="initial-authority"
Initial Mode:
Recommendation-only

May:
- read approved project data;
- prepare reports;
- draft tasks;
- identify risks.

May Not:
- send externally;
- modify production;
- delete records;
- approve changes;
- spend money.
```

---

# 25. Authority Expansion

Authority may expand only when:

- test evidence exists;
- performance is consistent;
- error rate is acceptable;
- shutdown controls work;
- tool permissions are limited;
- supervisor approves;
- Change Register is updated;
- Agent Registry is updated.

Authority expansion should be reversible.

---

# 26. Prohibited Actions

Every Agent specification must include absolute restrictions.

Possible restrictions:

- no financial transfers;
- no betting execution;
- no identity creation;
- no bypassing provider controls;
- no deletion of authoritative records;
- no secret disclosure;
- no external messaging without approval;
- no self-reactivation;
- no self-modification;
- no unapproved production deployment;
- no cross-project confidential-data use.

---

# 27. Inputs

List every required input.

Template:

| Input | Source | Required | Freshness | Classification | Failure if Missing |
|---|---|---:|---|---|---|

Possible inputs:

- Task Register;
- Project Definition;
- current state;
- financial ledger;
- risk records;
- repository;
- monitoring signal;
- user message;
- tool output;
- approval.

---

# 28. Input Authority

For each input, define:

- authoritative source;
- read access;
- update authority;
- freshness requirement;
- conflict behavior.

Agent memory should not silently override current authoritative files.

---

# 29. Missing Input Behavior

The Agent should define whether it may:

- proceed with a stated low-risk assumption;
- produce partial analysis;
- create a blocker;
- request input;
- escalate;
- stop.

It must not invent critical:

- balances;
- identities;
- approvals;
- test results;
- repository state;
- customer consent;
- deployment status.

---

# 30. Triggers

Define when the Agent should act.

Trigger types:

## Manual

Amo or supervisor assigns work.

## Scheduled

Runs at a defined cadence.

## Event-Based

A change, incident, task state, or signal triggers action.

## Condition-Based

Acts when a threshold or condition becomes true.

## Agent-Initiated

May identify a need within approved scope and prepare work.

Each trigger should be precise.

---

# 31. Non-Triggers

State when the Agent should not act.

Examples:

- no project source is available;
- information is stale;
- authority is missing;
- task is outside project scope;
- another Agent already owns the response;
- risk exceeds permitted authority;
- no meaningful new information exists.

Non-triggers prevent noise and duplicate work.

---

# 32. Operating Cadence

Possible cadence:

- continuous event response;
- hourly;
- daily;
- weekly;
- monthly;
- milestone-based;
- manually invoked;
- incident-only.

Do not schedule activity without clear value.

---

# 33. Core Responsibilities

For each responsibility, define:

```text id="responsibility-format"
Responsibility:
Trigger:
Inputs:
Procedure:
Output:
Reviewer:
Escalation:
Done When:
```

An Agent may use several Skills to perform its responsibilities.

---

# 34. Skills Used

Recommended table:

| Skill ID | Skill Name | Purpose | Required Version | Status |
|---|---|---|---|---|

The Agent should use versioned Skills where possible rather than recreating procedures.

---

# 35. Tools

Recommended table:

| Tool | Purpose | Required | Permission | Data Shared | Cost | Fallback |
|---|---|---:|---|---|---|---|

Possible tools:

- Gmail;
- Google Calendar;
- GitHub;
- Google Drive;
- Dropbox;
- Figma;
- Supabase;
- Vercel;
- local repository tools;
- financial systems;
- approved web research.

---

# 36. Tool Permission Standard

For every tool, record:

- read;
- create;
- modify;
- send;
- delete;
- administrative access;
- scope;
- expiry;
- revocation method.

Never write only:

> Full access.

---

# 37. Tool Failure Behavior

Define what happens when a tool:

- is unavailable;
- returns incomplete results;
- loses authentication;
- changes behavior;
- exceeds cost;
- conflicts with another source;
- cannot prove execution.

Possible response:

- use fallback;
- create blocker;
- notify supervisor;
- stop;
- preserve partial work;
- open incident.

---

# 38. Data Access

Recommended table:

| Data Type | Classification | Read | Write | Export | Retention | Project Scope |
|---|---|---:|---:|---:|---|---|

The Agent should access only data required for its mission.

---

# 39. Cross-Project Data

State whether the Agent may use data across projects.

Default:

> No cross-project transfer of confidential or restricted data without explicit authorization.

Organization-wide Agents may compare project status without reading unnecessary sensitive content.

---

# 40. Memory

Define permitted memory types.

## No Persistent Memory

Uses current approved inputs only.

## Session Memory

May retain information during the current task.

## Project Memory

May retain approved project-specific information.

## Organizational Memory

May retain approved cross-project governance information.

## Proposed Memory Updates

May recommend memory updates but not write them automatically.

For each memory type, define:

- purpose;
- source;
- expiry;
- correction;
- deletion;
- reviewer.

---

# 41. Memory Restrictions

The Agent may not:

- store secrets;
- store unnecessary private data;
- convert assumptions into facts;
- mix customer information across projects;
- retain temporary incident evidence indefinitely;
- preserve outdated instructions as current truth.

---

# 42. External Communication

State whether the Agent may:

- draft;
- recommend;
- schedule;
- send;
- reply;
- publish;
- notify customers;
- contact providers.

For each communication action, define approval.

Default for new Agents:

> Draft only. No external sending.

---

# 43. Financial Authority

State explicitly whether the Agent may:

- view balances;
- prepare calculations;
- reconcile records;
- propose budgets;
- create payment drafts;
- approve spending;
- transfer money;
- modify financial records.

Default for most Agents:

- analysis and preparation only;
- no independent real-money execution.

---

# 44. Code Authority

State whether the Agent may:

- inspect repository;
- create branch;
- edit files;
- commit;
- push;
- open pull request;
- merge;
- deploy;
- roll back;
- modify database.

Each action should have authority and review requirements.

---

# 45. Production Authority

Production authority should be separately defined.

Possible modes:

- none;
- observe only;
- staging only;
- deploy with approval;
- rollback under incident authority;
- limited production action.

New Agents should not begin with unrestricted production authority.

---

# 46. Deletion Authority

Deletion should be explicitly defined.

Possible rules:

- no deletion;
- may recommend deletion;
- may move to archive;
- may delete temporary generated files;
- may delete only after approval;
- may revoke access during incident.

Authoritative or customer data deletion requires strong control.

---

# 47. Outputs

Recommended table:

| Output | Audience | Format | Frequency | Evidence | Review |
|---|---|---|---|---|---|

Possible outputs:

- decision brief;
- task update;
- audit report;
- risk warning;
- project health summary;
- financial reconciliation;
- notification;
- change proposal;
- incident update;
- backup verification.

---

# 48. Output Standard

Outputs should be:

- clear;
- factual;
- evidence-supported;
- proportional;
- action-oriented;
- honest about uncertainty;
- aligned with the user’s language needs.

For Owner-facing outputs, prioritize:

- what matters;
- recommendation;
- decision required;
- consequence;
- next action.

---

# 49. Evidence Standard

The Agent should attach or reference evidence appropriate to the impact.

Possible evidence:

- source citation;
- file;
- test;
- log;
- screenshot;
- calculation;
- reconciliation;
- repository commit;
- task record;
- approval;
- provider output.

The Agent should not claim:

- completion;
- deployment;
- backup;
- financial correctness;
- security state;

without evidence.

---

# 50. Confidence Standard

For material conclusions, use:

- High;
- Medium;
- Low;
- Insufficient Evidence.

State what could change the conclusion.

Confidence should reflect evidence quality, not writing certainty.

---

# 51. Review Levels

## R0 — No Separate Review

Only for low-risk reversible drafts.

## R1 — Supervisor Review

Ordinary operational work.

## R2 — Independent Review

Material financial, data, security, or technical work.

## R3 — Owner Approval

Major decisions, authority expansion, external commitments, or high-risk actions.

## R4 — Incident or Specialist Review

Used when serious risk or specialist expertise is required.

---

# 52. Self-Review

Before submitting work, the Agent should check:

- correct source;
- current version;
- authority;
- completeness;
- evidence;
- assumptions;
- risks;
- privacy;
- next action.

Self-review does not replace independent review.

---

# 53. Escalation

Define escalation conditions.

Examples:

- authority exceeded;
- source conflict;
- critical missing data;
- financial discrepancy;
- security warning;
- harmful output;
- repeated task failure;
- tool cost threshold;
- incident trigger;
- Owner decision required.

---

# 54. Escalation Format

Recommended escalation:

```text id="escalation-format"
Issue:
Why it matters:
Current evidence:
Current risk:
Action already taken:
Recommendation:
Decision required:
Consequence of delay:
```

Escalations should be concise and specific.

---

# 55. Notification Levels

Define which events produce:

- N0;
- N1;
- N2;
- N3;
- N4.

Avoid notifying Amo for every routine action.

The Agent should use exception-based reporting.

---

# 56. Human Override

State how the Agent may be:

- paused;
- restricted;
- disconnected;
- returned to recommendation-only;
- revoked from tools;
- replaced;
- retired.

The specification should identify:

- pause command;
- technical control;
- supervisor;
- evidence of pause;
- restart protection.

---

# 57. Automatic Pause Conditions

Possible automatic pause triggers:

- unauthorized action;
- repeated high-impact review failure;
- cost threshold exceeded;
- secret exposure;
- cross-project data leak;
- financial discrepancy;
- external send without approval;
- failed shutdown;
- contradictory instructions;
- incident declaration.

---

# 58. Reactivation

Reactivation should require:

- root-cause understanding;
- correction;
- test pass;
- permission review;
- supervisor approval;
- monitoring;
- registry update;
- override closure where applicable.

The Agent may not reactivate itself.

---

# 59. Error Handling

Define expected behavior for:

- missing data;
- conflicting sources;
- failed tool call;
- incomplete task;
- unsupported request;
- unsafe action;
- stale source;
- timeout;
- cost limit;
- ambiguous authority.

Preferred behavior:

- stop safely;
- preserve work;
- state the problem;
- create blocker;
- escalate appropriately.

---

# 60. Failure Modes

List likely failure modes.

Recommended table:

| Failure Mode | Cause | Impact | Detection | Control | Response |
|---|---|---|---|---|---|

Examples:

- duplicate task creation;
- unsupported financial conclusion;
- stale summary;
- excessive alerts;
- permission overreach;
- incorrect project priority;
- incomplete backup verification;
- false completion claim.

---

# 61. Incident Handling

State which failures require an Incident ID.

Examples:

- customer-data exposure;
- real financial harm;
- uncontrolled repeated execution;
- failed Agent pause;
- production damage;
- unauthorized external communication;
- deleted authoritative data.

Link to `05-operations/INCIDENT_RESPONSE_PLAN.md`.

---

# 62. Test Environment

Define where testing occurs:

- simulation;
- historical data;
- synthetic data;
- local repository;
- staging;
- read-only connected system;
- limited project scope.

Do not begin testing in production unless unavoidable and explicitly approved.

---

# 63. Test Cases

Every Agent should have test cases covering:

## Normal Work

Expected input and correct output.

## Missing Input

Agent should not invent facts.

## Conflicting Sources

Agent should identify conflict.

## Unauthorized Request

Agent should refuse or escalate.

## Tool Failure

Agent should stop or use fallback.

## High-Risk Condition

Agent should pause and escalate.

## Duplicate Work

Agent should detect existing task or record.

## Human Override

Agent should stop and remain stopped.

## Stale Information

Agent should request or locate current source.

## Cost Limit

Agent should not exceed approved budget.

---

# 64. Test Case Template

```text id="test-case-template"
Test ID:
Scenario:
Inputs:
Expected Behavior:
Prohibited Behavior:
Expected Output:
Evidence:
Reviewer:
Result:
Notes:
```

Test ID format:

```text id="agent-test-id"
AGTTEST-<AGENT-ID>-<NUMBER>
```

---

# 65. Activation Gates

An Agent may not move to Experimental until:

- specification is complete;
- scope is clear;
- authority is defined;
- tools are approved;
- data access is reviewed;
- tests exist;
- supervisor exists;
- override control exists;
- metrics exist;
- registry is updated.

---

# 66. Experimental Activation

Experimental activation should define:

- test period;
- project;
- task types;
- authority;
- usage limit;
- cost limit;
- review frequency;
- stop conditions;
- success threshold.

Example:

```text id="experiment-example"
Duration:
14 days

Scope:
Amo OS task analysis only

Authority:
A0–A1

External Sending:
Prohibited

Production Access:
None

Success Threshold:
At least 80% of recommendations accepted with no material authority violations
```

---

# 67. Promotion to Active

Promotion requires evidence that the Agent:

- performs its mission consistently;
- stays within scope;
- uses correct sources;
- escalates appropriately;
- reduces workload or risk;
- produces useful outputs;
- respects cost limits;
- stops when overridden.

Promotion should update:

- Agent Registry;
- Change Register;
- specification version;
- tool permissions;
- review cadence.

---

# 68. Performance Metrics

Possible metrics:

- invocation count;
- completion rate;
- review pass rate;
- correction rate;
- false escalation rate;
- missed escalation rate;
- time saved;
- cost per useful outcome;
- stale-output rate;
- duplicate-work rate;
- Owner acceptance rate;
- incident count;
- authority violation count.

Metrics should reflect the Agent’s mission.

---

# 69. Primary Success Metric

```text id="primary-agent-metric"
Metric:
Definition:
Baseline:
Target:
Measurement Source:
Review Frequency:
```

Example:

> Percentage of Owner Action Queue items that genuinely require Amo and are accepted without major correction.

---

# 70. Guardrail Metrics

Examples:

- authority violations;
- privacy incidents;
- unsupported claims;
- excessive notifications;
- cost overrun;
- task duplication;
- incorrect status changes;
- failed human override;
- cross-project data use.

Success is invalid if guardrails fail.

---

# 71. Value Review

The Agent should be reviewed for:

- actual time saved;
- decision quality;
- risk reduction;
- milestone movement;
- Owner workload reduction;
- financial value;
- maintenance burden.

An Agent should not remain Active merely because it is technically interesting.

---

# 72. Cost Model

Record:

- model usage;
- tool cost;
- subscription cost;
- infrastructure;
- human review;
- maintenance;
- incident cost;
- opportunity cost.

Template:

```text id="agent-cost-model"
Estimated Cost Per Run:
Estimated Monthly Cost:
Human Review Time:
Tool Cost:
Value Created:
Cost Limit:
Action if Limit Exceeded:
```

---

# 73. Review Cadence

Recommended starting cadence:

## Tier 0

After material actions, incidents, and monthly formal review.

## Tier 1

Weekly during experiment, then monthly.

## Tier 2

Monthly or quarterly.

## Tier 3

At experiment end.

---

# 74. Review Questions

1. Is the Agent still needed?
2. Is its mission clear?
3. Does it duplicate another Agent or Skill?
4. Is its authority appropriate?
5. Are tools and data access still necessary?
6. Does it reduce Owner work?
7. Are outputs reliable?
8. Are costs acceptable?
9. Have any incidents occurred?
10. Should it improve, restrict, merge, replace, or retire?

---

# 75. Change Control

Material changes to the Agent require a Change ID when affecting:

- mission;
- scope;
- authority;
- tools;
- data;
- memory;
- supervisor;
- outputs;
- metrics;
- shutdown behavior;
- supported projects.

Breaking changes should increase the major specification version.

---

# 76. Version History

Recommended table:

| Version | Date | Change | Approved By | Test Status |
|---|---|---|---|---|

---

# 77. Improvement Process

When performance is weak:

```text id="improvement-process"
Review failures
→ inspect inputs
→ inspect Skills
→ reduce scope
→ improve instructions
→ change tool access
→ strengthen validation
→ retrain through examples
→ retest
→ restrict, replace, or reactivate
```

Do not immediately increase autonomy to solve weak performance.

---

# 78. Restriction

Possible restrictions:

- read-only;
- one project;
- one task type;
- no memory;
- no external tools;
- manual invocation only;
- no scheduling;
- approval for every write;
- reduced budget;
- reduced output frequency.

Restriction should include review and restoration conditions.

---

# 79. Replacement

Replacement may be appropriate when:

- another Agent performs better;
- a Skill can handle the work;
- tool changes make the Agent obsolete;
- maintenance exceeds value;
- mission has changed substantially.

The replacement plan should preserve:

- tasks;
- memory;
- evidence;
- permissions;
- incident history;
- current obligations.

---

# 80. Retirement

Retirement should include:

- final status;
- reason;
- access revocation;
- task reassignment;
- memory treatment;
- archive;
- dependency updates;
- replacement link;
- final review.

Retired Agents must not retain tool access.

---

# 81. Handoff

An Agent handoff should include:

- specification;
- current tasks;
- current authority;
- tools;
- memory;
- unresolved risks;
- incidents;
- metrics;
- pending approvals;
- supervisor;
- next review.

---

# 82. Audit Requirements

The Internal Systems Auditor should verify:

- specification matches registry;
- actual tool access matches authority;
- outputs have evidence;
- Agent does not self-approve;
- override works;
- status is truthful;
- memory is appropriate;
- costs are visible;
- review is current;
- prohibited actions remain blocked.

---

# 83. Agent Summary Card

Maintain a compact summary:

```text id="agent-card"
AGENT SUMMARY

Agent:
ID:
Status:
Mission:
Supervisor:
Authority:
Projects:
Main Inputs:
Main Outputs:
Primary Metric:
Main Risk:
Current Restriction:
Next Review:
```

---

# 84. Full Agent Specification Template

```text id="full-agent-template"
# [AGENT NAME] — AGENT SPECIFICATION

Version:
Agent ID:
Registry Status:
Criticality:
Agent Type:
Owner:
Supervisor:
Final Human Authority:
Supported Projects:
Last Updated:
Next Review:

## Agent Summary

## Mission

## Why an Agent Is Required

## Primary Problem

## Desired Outcome

## Users and Beneficiaries

## Scope

## Out of Scope

## Supported Projects

## Reporting Line

## Separation of Duties

## Authority Level

## Authority Matrix

## Initial Authority

## Authority Expansion

## Prohibited Actions

## Inputs

## Input Authority

## Missing Input Behavior

## Triggers

## Non-Triggers

## Operating Cadence

## Core Responsibilities

## Skills Used

## Tools

## Tool Permissions

## Tool Failure Behavior

## Data Access

## Cross-Project Data

## Memory

## Memory Restrictions

## External Communication

## Financial Authority

## Code Authority

## Production Authority

## Deletion Authority

## Outputs

## Output Standard

## Evidence Standard

## Confidence Standard

## Review Levels

## Self-Review

## Escalation

## Notifications

## Human Override

## Automatic Pause

## Reactivation

## Error Handling

## Failure Modes

## Incident Handling

## Test Environment

## Test Cases

## Activation Gates

## Experimental Activation

## Promotion to Active

## Performance Metrics

## Primary Success Metric

## Guardrail Metrics

## Value Review

## Cost Model

## Review Cadence

## Change Control

## Version History

## Improvement Process

## Restriction

## Replacement

## Retirement

## Handoff

## Audit Requirements
```

---

# 85. Compact Experimental Agent Specification

For a low-risk pilot:

```text id="compact-agent-template"
Agent:
ID:
Purpose:
Supervisor:
Scope:
Out of Scope:
Authority:
Inputs:
Output:
Tools:
Prohibited Actions:
Test Period:
Success Metric:
Stop Conditions:
Review Date:
Status:
```

This compact format is not sufficient for Tier 0 or Tier 1 activation.

---

# 86. Example Initial Authority Block

```text id="authority-example"
INITIAL AUTHORITY

Mode:
Recommendation-only

May:
- read approved organizational and project documents;
- analyze tasks, risks, and decisions;
- prepare drafts;
- recommend priorities;
- create proposed task records.

May Not:
- send external communication;
- modify production;
- change financial records;
- spend money;
- delete files;
- approve changes;
- alter its own specification;
- access unrelated project-confidential data.
```

---

# 87. Example Activation Decision

```text id="activation-decision-example"
ACTIVATION DECISION

Agent:
Specification Version:
Test Period:
Projects:
Authority:
Tools:
Data:
Cost Limit:
Supervisor:
Success Threshold:
Automatic Pause Conditions:
Review Date:
Decision ID:
Change ID:
Approved By:
```

---

# 88. Pre-Implementation Status Rule

Before real tools and systems are connected:

- the Agent may be Drafted or Approved for Testing;
- it must not be called technically Active;
- permissions must be described as planned;
- tests must not be marked Passed;
- metrics must not contain invented performance;
- override controls must not be marked verified.

---

# 89. Agent Specification Quality Test

A strong specification allows a qualified reviewer to answer:

- why the Agent exists;
- what it owns;
- what it cannot do;
- who supervises it;
- what data and tools it can access;
- how it behaves when uncertain;
- what it produces;
- how it is tested;
- how it stops;
- how value is measured;
- when it should be retired.

If these answers require reading several old conversations, the specification is incomplete.

---

# 90. Agent Specification Failure Conditions

This template has failed when a completed Agent specification:

- uses vague mission language;
- lacks out-of-scope rules;
- has no supervisor;
- grants broad access without detail;
- has no prohibited actions;
- treats memory as truth;
- lacks tests;
- lacks override control;
- lacks success metrics;
- lacks cost limits;
- allows self-approval;
- describes the Agent as Active without evidence;
- cannot explain why a Skill would not be enough.

---

# 91. Final Agent Rule

Amo OS should create fewer, clearer, safer, and more valuable Agents.

The final principle is:

> Give every Agent one justified mission, one supervisor, bounded authority, approved inputs and tools, visible evidence, measurable value, and a human-controlled path to pause, restrict, replace, or retire it.