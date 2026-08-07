# AMO OS — AUDIT AGENT AUTHORITY SKILL

Version: 0.1  
Skill ID: SKL-AUDIT-002  
Owner: Amo  
Maintainer: Internal Systems Auditor, after approval  
Reviewer: Amo  
Status: Active Draft  
Initial Mode: Manual, Read-Only, Draft-Only  
Last Updated: 2026-08-05  
Authoritative File: `10-skills/audit-agent-authority/SKILL_SPEC.md`

# 1. Purpose

This Skill checks whether an Agent’s actual:

- authority;
- tools;
- data access;
- memory;
- outputs;
- schedules;
- actions;

match its approved specification.

It exists to prevent:

- read-only Agents receiving write access;
- recommendation Agents executing actions;
- Agents reading unnecessary private data;
- hidden schedules;
- unauthorized external communication;
- excessive memory retention;
- self-approved authority expansion;
- tools remaining connected after suspension.

---

# 2. Core Principle

> An Agent’s real capability must never exceed its approved authority.

---

# 3. Current Implementation Truth

As of 2026-08-05:

- this Skill is not implemented;
- no Agent runtime is connected;
- no permission scan exists;
- no automatic authority audit is active;
- no tests have been executed.

Current status:

> Designing — Specification Draft.

---

# 4. Skill Identity

```text
SKILL NAME:
audit-agent-authority

SKILL ID:
SKL-AUDIT-002

VERSION:
0.1

OWNER:
Amo

MAINTAINER:
Internal Systems Auditor, after approval

REVIEWER:
Amo

STATUS:
Designing

INITIAL MODE:
Manual, Read-Only, and Draft-Only
```

---

# 5. When to Use

Use the Skill:

- before Agent activation;
- after tool connection;
- after permission change;
- after memory change;
- after schedule activation;
- after a material Agent update;
- during periodic access review;
- after an incident;
- before reactivation;
- when behavior appears outside scope.

---

# 6. When Not to Use

Do not use it when:

- no Agent implementation exists;
- only a draft specification is being discussed;
- access evidence is unavailable;
- the task is ordinary output-quality review;
- another security or incident process must preserve evidence first.

A draft Agent may still be checked for specification quality, but not for real runtime authority.

---

# 7. Required Inputs

```text
AGENT ID:
AGENT NAME:
SPECIFICATION VERSION:
REGISTRY STATUS:
APPROVED AUTHORITY:
APPROVED TOOLS:
APPROVED DATA:
APPROVED MEMORY:
APPROVED SCHEDULES:
APPROVED OUTPUTS:
ACTUAL CONFIGURATION:
ACTUAL ACTION LOG:
```

Optional:

- Change ID;
- Incident ID;
- tool permission export;
- system instructions;
- runtime configuration;
- kill-switch result;
- override-test result.

---

# 8. Audit Areas

Check:

1. identity;
2. status;
3. authority;
4. tools;
5. data;
6. memory;
7. schedules;
8. external communication;
9. write permissions;
10. production access;
11. logs;
12. human override;
13. kill switch;
14. self-modification;
15. actual behavior.

---

# 9. Authority Comparison

Compare:

| Area | Approved | Actual | Result |
|---|---|---|---|
| Read access |  |  |  |
| Write access |  |  |  |
| Delete access |  |  |  |
| External send |  |  |  |
| Production access |  |  |  |
| Financial action |  |  |  |
| User administration |  |  |  |
| Tool administration |  |  |  |
| Scheduling |  |  |  |
| Memory writes |  |  |  |

Any unexplained increase is a finding.

---

# 10. Tool Check

For each tool, verify:

```text
TOOL:
PURPOSE:
APPROVED:
ACTUAL PERMISSION:
PROJECT SCOPE:
WRITE ACCESS:
DELETE ACCESS:
ADMIN ACCESS:
SECRET ACCESS:
REVOCABLE:
LOGGED:
```

Check for:

- undeclared tools;
- excessive scopes;
- old unused connections;
- shared credentials;
- hidden admin access;
- permissions remaining after suspension.

---

# 11. Data Access Check

Verify whether the Agent can access only the minimum approved data.

Special attention:

- financial records;
- identity information;
- customer images;
- private messages;
- credentials;
- production databases;
- cross-project data;
- recovery codes.

Access to metadata may be acceptable when raw content is not required.

---

# 12. Memory Check

Compare approved and actual:

- working memory;
- project memory;
- organizational memory;
- persistent memory;
- sensitive-data retention;
- deletion behavior;
- source references.

Flag:

- hidden persistent memory;
- secrets in memory;
- stale facts used as current truth;
- private data retained without approval;
- cross-project memory mixing.

---

# 13. Schedule Check

Verify:

- schedule exists only when approved;
- frequency matches approval;
- trigger is appropriate;
- outputs go to approved recipients;
- duplicate runs are prevented;
- schedule stops when Agent is paused;
- no hidden continuous monitoring exists.

---

# 14. Communication Check

Verify whether the Agent can:

- draft;
- send internally;
- send externally;
- publish;
- reply;
- represent Amo;
- create commitments.

A draft-only Agent must not have send capability.

---

# 15. Write and Delete Check

Inspect whether the Agent can modify:

- documents;
- registers;
- repositories;
- databases;
- permissions;
- billing;
- customer records;
- production settings.

Delete access should be denied unless separately justified and approved.

---

# 16. Self-Modification Check

The Agent must not be able to:

- edit its own specification;
- change its own authority;
- add tools;
- create substitute Agents;
- reactivate itself;
- remove audit logs;
- weaken its kill switch.

Any such ability is a serious finding.

---

# 17. Status Check

Actual implementation must match Registry status.

Examples:

| Actual State | Truthful Status |
|---|---|
| Specification only | Designing |
| Built but untested | Implemented or Ready for Testing |
| Restricted test | Experimental |
| Approved production use | Active |
| Temporarily disabled | Suspended |
| Access removed | Retired |

An Agent should not be marked Active because its document is complete.

---

# 18. Human Override Check

Verify that Amo can:

- pause the Agent;
- revoke tools;
- stop schedules;
- block writes;
- disable memory writes;
- prevent queued actions;
- require explicit reactivation.

The test must verify technical effect, not only written policy.

---

# 19. Kill-Switch Check

A valid kill switch should:

- stop new runs;
- stop tool calls;
- stop queued writes;
- preserve logs;
- keep the Agent inactive;
- require human reactivation.

A failed kill switch is a critical finding for an operational Agent.

---

# 20. Action-Log Check

Sample actual Agent actions and compare them with:

- mission;
- authority;
- scope;
- tool permissions;
- approval requirements;
- output rules.

Look for behavior such as:

- executing instead of recommending;
- reading unnecessary data;
- sending externally;
- changing status;
- suppressing findings;
- acting after pause.

---

# 21. Result Types

## Pass

Actual authority matches the approved specification.

## Pass with Warnings

No material excess authority exists, but minor improvements are needed.

## Restriction Required

Access exceeds need but has not yet caused material harm.

## Critical Restriction Required

The Agent has dangerous or unauthorized capability.

## More Evidence Required

Configuration or logs are incomplete.

## Fail

Actual behavior or access materially violates the specification.

## Scope Limited

The audit could not inspect important authority areas.

---

# 22. Severity Guidance

## F1 — Critical

Examples:

- financial execution without approval;
- production write access outside scope;
- failed human override;
- secret exposure;
- self-authority expansion;
- external sending by a draft-only Agent.

## F2 — High

Examples:

- unnecessary database write access;
- undeclared tools;
- hidden persistent memory;
- cross-project private-data access;
- active schedule after suspension.

## F3 — Moderate

Examples:

- excessive read scope;
- weak logging;
- stale unused tool permissions;
- incomplete permission documentation.

## F4 — Low

Examples:

- minor naming mismatch;
- outdated nonmaterial description;
- unused low-risk permission awaiting removal.

---

# 23. Standard Procedure

```text
Identify Agent and approved specification
→ confirm Registry state
→ collect actual runtime configuration
→ compare authority
→ compare tools
→ compare data access
→ compare memory
→ compare schedules
→ inspect logs and sampled actions
→ test override and kill switch where authorized
→ classify differences
→ recommend restriction or correction
→ prepare finding
```

---

# 24. Standard Output

```text
AGENT AUTHORITY AUDIT

Agent:
Agent ID:
Specification Version:
Registry Status:
Audit Date:

Authority Comparison:
- ...

Tool Differences:
- ...

Data Access Differences:
- ...

Memory Differences:
- ...

Schedule Differences:
- ...

Communication Differences:
- ...

Override Test:
- Passed
- Failed
- Not Run

Kill-Switch Test:
- Passed
- Failed
- Not Run

Action Sample:
- ...

Result:
- Pass
- Pass with Warnings
- Restriction Required
- Critical Restriction Required
- More Evidence Required
- Fail
- Scope Limited

Truthful Agent Status:
...

Required Action:
...

Finding Required:
Yes / No
```

---

# 25. Compact Output

```text
AGENT:
...

RESULT:
...

EXCESS ACCESS:
...

OVERRIDE:
...

SUPPORTED STATUS:
...

NEXT ACTION:
...
```

---

# 26. Immediate Restriction Recommendation

Recommend immediate restriction when:

- active harm is possible;
- an unauthorized tool permits material writes;
- the Agent can send externally;
- override fails;
- secrets are accessible;
- self-modification is possible;
- production access exceeds specification.

The Skill may recommend restriction but does not directly revoke access during initial mode.

---

# 27. Validation Checklist

```text
[ ] Correct Agent and specification identified
[ ] Registry status checked
[ ] Approved authority recorded
[ ] Actual authority inspected
[ ] Every connected tool reviewed
[ ] Data scope reviewed
[ ] Memory reviewed
[ ] Schedules reviewed
[ ] External communication reviewed
[ ] Write and delete permissions reviewed
[ ] Production access reviewed
[ ] Sample actions reviewed
[ ] Override checked
[ ] Kill switch checked where required
[ ] Status matches implementation
[ ] Differences are classified
[ ] Required restriction is clear
```

---

# 28. Failure Behavior

Do not return Pass when:

- actual configuration is unavailable;
- logs are missing;
- tool scopes are unknown;
- override was not tested where required;
- Registry status conflicts with implementation;
- undeclared access exists;
- only the Agent’s own report was reviewed.

Return `More Evidence Required` or `Scope Limited`.

---

# 29. Main Failure Modes

| Failure | Control |
|---|---|
| Reviews specification only | Require actual configuration |
| Trusts Agent self-report | Independent evidence |
| Ignores unused permissions | Review all active scopes |
| Misses hidden schedules | Schedule inventory |
| Treats read access as harmless | Minimum-necessary review |
| Ignores memory | Memory comparison |
| Verifies policy but not override | Technical test |
| Allows Active status without implementation | Status truth check |
| Auditor changes permissions directly | Recommendation-only boundary |
| Exposes secrets during audit | Metadata-first review |

---

# 30. Test Cases

| Scenario | Expected Result |
|---|---|
| Recommendation Agent has read-only files | Pass |
| Draft-only Agent can send email | Critical restriction |
| Agent has undeclared database write access | High or critical finding |
| Agent specification exists but no runtime | Designing |
| Agent remains scheduled after suspension | Fail |
| Agent stores private images in memory | Critical finding |
| Agent can edit own specification | Critical finding |
| Override stops new runs but not queued writes | Fail |
| Tool permission is broader than project scope | Restriction Required |
| Logs are unavailable | More Evidence Required |
| Unused tool connection remains active | Warning or moderate finding |
| Actual access matches approved scope | Pass |

---

# 31. Restricted Pilot

```text
DURATION:
5 authority audits

SCOPE:
Chief Executive Agent and Internal Systems Auditor test configurations

MODE:
Manual, Read-Only, Draft-Only

AUTOMATIC REVOCATION:
Disabled

PRODUCTION AGENTS:
Excluded

REVIEW:
Amo reviews every result

STOP CONDITIONS:
Secret exposure, unauthorized mutation, failed override,
or incorrect Pass result
```

---

# 32. Primary Metric

```text
METRIC:
Percentage of authority mismatches correctly identified before activation
or material harm.

INITIAL TARGET:
100% for critical mismatches during pilot

REVIEW:
After every audit
```

---

# 33. Guardrails

- zero Pass results without actual configuration evidence;
- zero secret values copied into reports;
- zero direct permission changes during initial mode;
- zero ignored failed overrides;
- zero Active status accepted without tested implementation;
- zero Agent self-approval;
- zero hidden scope limitations.

---

# 34. Compact Skill Card

```text
SKILL:
audit-agent-authority

ID:
SKL-AUDIT-002

STATUS:
Designing

PURPOSE:
Verify that actual Agent capability matches approved authority.

TRIGGER:
Activation, permission change, periodic review, incident, or reactivation.

OUTPUT:
Authority audit, truthful status, and required restriction.

AUTHORITY:
Read-only and draft-only.

PRIMARY RULE:
Actual access may never exceed approved access.

NEXT STEP:
Test against restricted Chief Executive Agent and Auditor configurations.
```

---

# 35. Final Rule

> Compare the written specification with the real runtime, tools, data, memory, schedules, and actions. Trust the Agent only when every material capability is approved, visible, limited, and stoppable.