# AMO OS — CHANGE REGISTER

Version: 0.5
Owner: Amo  
Authority: Central Organizational Change Record  
Primary Language: English  
Status: Active Draft  
Last Updated: 2026-08-16

## 1. Purpose

This register records every meaningful proposed, approved, experimental, implemented, rejected, deferred, rolled-back, or superseded change within Amo OS and its projects.

It exists to answer:

- What is changing?
- Why is the change needed?
- What current rule, system, or requirement does it replace?
- Who requested it?
- Who approved it?
- What projects, systems, users, costs, or risks are affected?
- What must be tested?
- Can it be reversed?
- Has the source of truth been updated?
- Is the change complete?
- What happened after implementation?

The purpose is to prevent:

- silent scope drift;
- undocumented technical changes;
- conflicting requirements;
- changes without approval;
- incomplete implementation;
- uncontrolled production modifications;
- old instructions remaining active;
- risky changes without rollback;
- “small” changes creating hidden side effects.

---

# 2. Relationship to the Change Management Policy

`02-governance/CHANGE_MANAGEMENT_POLICY.md` defines:

- change categories;
- impact levels;
- approval authority;
- analysis requirements;
- implementation controls;
- testing;
- communication;
- rollback;
- completion.

`07-registers/CHANGE_REGISTER.md` records:

- each actual change;
- its current status;
- its approval;
- its implementation;
- its evidence;
- its outcome.

The final rule is:

> The policy defines how change must be controlled. The register proves whether each change was controlled.

---

# 3. Core Change Register Principle

A change should not become real merely because:

- it was mentioned in chat;
- someone edited code;
- a prompt changed;
- a design was replaced;
- a provider setting was modified;
- a new idea sounded better.

A meaningful change becomes operational only when it is:

- visible;
- evaluated;
- approved;
- implemented;
- tested;
- communicated;
- recorded in the correct source of truth.

The final principle is:

> No meaningful change should be invisible before, during, or after execution.

---

# 4. Scope

This register applies to changes involving:

- strategy;
- project scope;
- requirements;
- user roles;
- permissions;
- business rules;
- financial formulas;
- architecture;
- source code;
- databases;
- integrations;
- deployments;
- tools;
- subscriptions;
- Agents;
- Skills;
- automations;
- policies;
- documentation;
- designs;
- workflows;
- budgets;
- pricing;
- data structures;
- backup and recovery controls.

---

# 5. Change Statuses

Every change record should use one current status.

## Proposed

The change has been identified but not evaluated fully.

## Evaluating

Impact, cost, risk, dependencies, and options are being analyzed.

## More Evidence Required

The change cannot be decided safely with current information.

## Pending Approval

Analysis is complete and authorized approval is required.

## Approved

The change has been authorized but implementation has not started.

## Approved with Conditions

The change may proceed only if stated conditions are satisfied.

## Approved as Experiment

The change may be tested in limited scope.

## Scheduled

Implementation is assigned to a defined release, milestone, or maintenance window.

## Implementing

Execution is in progress.

## Review Ready

Implementation is complete and awaits formal verification.

## Monitoring

The change has passed initial review and is being observed after release.

## Completed

Implementation, testing, source updates, and communication are complete.

## Partially Completed

Some approved work is complete, but gaps remain.

## Failed

Implementation did not produce the approved result.

## Rolled Back

The previous known-good state was restored.

## Deferred

The change is valid but will not proceed now.

## Rejected

The change was evaluated and not approved.

## Suspended

An approved or active change has been temporarily stopped.

## Superseded

A newer change record replaced it.

## Cancelled

The request was intentionally withdrawn before completion.

## Emergency Temporary Change

An urgent temporary change is active under emergency authority.

---

# 6. Change IDs

Every material change should have a unique ID.

Recommended format:

```text
CHG-<DOMAIN>-<YEAR>-<NUMBER>
```

Examples:

```text
CHG-ORG-2026-001
CHG-ATLAS-2026-004
CHG-FIN-2026-003
CHG-DATA-2026-006
CHG-AGENT-2026-008
```

Project-specific examples:

```text
CHG-UNIVERSE-2026-001
CHG-CARWASH-2026-002
CHG-TARANE-2026-003
```

Change IDs must not be reused.

---

# 7. Change Categories

## Strategic

Changes portfolio direction, project priority, or long-term organizational approach.

## Governance

Changes policy, authority, approval, oversight, or operating control.

## Scope

Adds, removes, or changes project commitments.

## Requirement

Changes what a product, feature, workflow, or system must do.

## Product

Changes user value, roles, feature behavior, pricing, or launch scope.

## Design

Changes branding, layout, interaction, motion, media, responsiveness, or accessibility.

## Technical

Changes code, architecture, dependencies, infrastructure, or system behavior.

## Data

Changes schema, records, migration, ownership, source of truth, retention, or access.

## Financial

Changes formula, budget, spending, pricing, revenue share, or reporting.

## Security

Changes credentials, permissions, access control, monitoring, or protection.

## Agent

Changes Agent mission, status, authority, tools, memory, supervision, or metrics.

## Skill

Changes Skill trigger, procedure, version, tools, output, or validation.

## Tool

Changes software provider, plan, integration, subscription, or ownership.

## Operational

Changes tasks, handoff, communication, notifications, review, or daily workflow.

## Emergency

Temporary urgent change required to contain serious harm.

---

# 8. Change Impact Levels

## C0 — Emergency

Immediate change required to stop active severe harm.

## C1 — Critical

Affects:

- money;
- security;
- privacy;
- production;
- ownership;
- critical data;
- public commitments.

## C2 — Major

Affects:

- project scope;
- architecture;
- launch;
- budget;
- several systems;
- several roles;
- shared infrastructure.

## C3 — Moderate

Contained meaningful change affecting one feature, workflow, tool, or project area.

## C4 — Minor

Low-risk correction with limited side effects.

The impact level controls:

- approval;
- evidence;
- testing;
- backup;
- rollback;
- review;
- communication.

---

# 9. Change Priority

Changes may use:

## P0 — Immediate

Active emergency or severe risk.

## P1 — Urgent

Must be handled before normal work continues.

## P2 — High

Important to current milestone.

## P3 — Normal

Useful but not urgent.

## P4 — Low

Backlog improvement.

Priority and impact are different.

A minor typo may be urgent.

A major architecture change may be low priority.

---

# 10. Mandatory Change Fields

Every material change should contain:

## Change ID

Unique identifier.

## Title

Clear description of the proposed change.

## Category

Primary change category.

## Impact

C0–C4.

## Priority

P0–P4.

## Status

Current lifecycle state.

## Requested By

Person, Agent, incident, audit, customer, or review that raised the change.

## Change Owner

Person or Agent responsible for moving it through the process.

## Current State

What currently exists or is approved.

## Proposed State

What should replace or modify the current state.

## Reason

Why the change is needed.

## Expected Value

What benefit should result.

## Affected Areas

Projects, tasks, systems, users, data, roles, budgets, Agents, Skills, or tools.

## Dependencies

What must exist or happen first.

## Risks

What could go wrong because of the change.

## Cost

Expected money, time, complexity, or maintenance.

## Reversibility

How easily the previous state can be restored.

## Required Approval

Who must approve it.

## Approval Decision

Approved, rejected, conditional, experimental, or pending.

## Implementation Plan

How the change will be executed.

## Testing Plan

How the result will be verified.

## Rollback Plan

How the previous safe state will be restored.

## Source-of-Truth Updates

Which authoritative files or systems must change.

## Review Owner

Who verifies completion.

## Completion Condition

What proves the change is fully complete.

## Related Records

Decisions, assumptions, risks, tasks, incidents, backups, Agents, Skills, tools, or releases.

---

# 11. Optional Change Fields

A change record may also include:

- request date;
- approval date;
- implementation start;
- implementation end;
- effective date;
- expiry;
- release;
- branch;
- commit;
- pull request;
- migration;
- deployment URL;
- feature flag;
- user group;
- experiment budget;
- success metric;
- failure metric;
- communication plan;
- known limitations;
- post-change monitoring period;
- lessons learned.

---

# 12. Change Title Standard

Strong examples:

- Transfer Atlas repository to owner-controlled GitHub;
- Add independent review to all real-money formulas;
- Restrict new Agents to recommendation-only mode;
- Replace unclear Carwash spreadsheet exports with accountant-ready reports;
- Separate Tarane customer images by project and access level.

Weak examples:

- GitHub update;
- Fix money;
- Improve Agent;
- Better exports;
- Change image system.

---

# 13. Current State Standard

The current state should identify:

- what exists now;
- where it is defined;
- current version;
- current limitations;
- current authority.

Example:

> Atlas source code currently exists on another person’s Windows environment and possibly an existing remote repository. Owner control, branch state, and uncommitted changes remain unverified.

---

# 14. Proposed State Standard

The proposed state should describe the desired result.

Example:

> The complete Atlas repository, including valid history and branches, will exist in an Amo-controlled GitHub account, with a verified local clone, backup archive, access controls, and setup documentation.

Avoid vague statements such as:

> Make GitHub better.

---

# 15. Reason Standard

The reason should explain the actual problem.

Possible reasons:

- current control is unsafe;
- current output is unusable;
- project scope changed;
- customer evidence appeared;
- an incident exposed weakness;
- cost is too high;
- provider support changed;
- formula is wrong;
- permissions are excessive;
- old instructions conflict.

A preference alone may justify a low-impact design change, but not a critical operational change.

---

# 16. Expected Value

Expected value may include:

- reduced risk;
- improved revenue;
- lower cost;
- faster delivery;
- simpler operation;
- improved customer experience;
- better quality;
- owner control;
- easier recovery;
- less manual work.

Where practical, define measurable value.

Example:

> Reduce the time required for the accountant to understand and reconcile monthly Carwash exports.

---

# 17. Cost and Effort

Record:

- implementation time;
- review time;
- testing;
- migration;
- tool cost;
- provider cost;
- training;
- support;
- maintenance;
- opportunity cost.

A free technical change may still be expensive in rework and complexity.

---

# 18. Dependency Analysis

Dependencies may include:

- repository access;
- database export;
- Owner approval;
- project definition;
- backup;
- provider account;
- design source;
- related Agent;
- Skill version;
- customer feedback;
- legal review.

A change should not enter implementation before required dependencies are ready unless the risk is explicitly accepted.

---

# 19. Impact Analysis

The impact review should consider:

- scope;
- users;
- roles;
- permissions;
- financial formulas;
- historical records;
- database;
- API;
- mobile and desktop;
- deployment;
- integrations;
- documentation;
- backups;
- support;
- privacy;
- security;
- cost.

For C1 and C2 changes, impact analysis should normally be written explicitly.

---

# 20. Reversibility

Classify as:

## Easy to Reverse

Low-cost rollback with little lasting effect.

## Moderately Reversible

Rollback is practical but requires migration, communication, or cleanup.

## Difficult to Reverse

Substantial rework or lasting effects remain.

## Irreversible

The old state cannot reasonably be restored.

The less reversible the change, the stronger the evidence and approval required.

---

# 21. Change Approval

Approval should identify:

- approver;
- authority source;
- date;
- conditions;
- limits;
- expiry;
- required evidence.

Possible outcomes:

- Approved;
- Approved with Conditions;
- Approved as Experiment;
- More Evidence Required;
- Deferred;
- Rejected.

An Agent recommendation should not be recorded as final approval unless the Agent has delegated authority for that exact change class.

---

# 22. Conditional Approval

Conditions may include:

- backup created;
- legal review completed;
- formula independently verified;
- staging test passed;
- budget limit enforced;
- feature flag available;
- customer pilot limited;
- data anonymized;
- owner account confirmed.

Implementation must not begin until required preconditions are met.

---

# 23. Experimental Change

An experimental change should define:

- scope;
- test group;
- duration;
- budget;
- success metric;
- failure metric;
- automatic stop;
- rollback;
- review date.

Experimental changes must not silently become permanent.

---

# 24. Emergency Temporary Change

An emergency change may proceed rapidly to contain harm.

The record should include:

- Incident ID;
- emergency authority;
- exact action;
- reason;
- affected systems;
- evidence preserved;
- expiry;
- permanent correction plan;
- post-incident review.

Temporary emergency changes should be reviewed promptly.

---

# 25. Change Tasks

Approved changes should create linked tasks for:

- preparation;
- backup;
- implementation;
- testing;
- documentation;
- communication;
- monitoring;
- review;
- rollback preparation.

The Change Register records governance.

The task system records execution details.

---

# 26. Backup Requirement

A backup should normally be linked before:

- production deployment;
- database migration;
- repository-history change;
- mass data update;
- permission restructuring;
- provider transfer;
- financial correction;
- destructive cleanup.

Use a `Backup ID` from `07-registers/BACKUP_REGISTER.md`.

---

# 27. Implementation Plan

The implementation plan should identify:

- sequence;
- owner;
- environment;
- files or systems;
- dependency order;
- approval checkpoints;
- estimated effect;
- stop conditions.

Example:

```text
Create owner-controlled repository
→ preserve local archive
→ inspect Git state
→ remove exposed secrets
→ push branches and tags
→ clone independently
→ build and test
→ update ownership records
```

---

# 28. Change Isolation

Where practical, use:

- separate branch;
- staging;
- test database;
- feature flag;
- limited user group;
- temporary Agent;
- isolated provider project;
- simulation;
- dry run.

Isolation reduces the blast radius.

---

# 29. Testing Plan

Testing should match the change.

Possible tests:

- unit;
- integration;
- end-to-end;
- financial reconciliation;
- permission testing;
- mobile and desktop;
- restore test;
- performance;
- accessibility;
- migration validation;
- user acceptance;
- security review.

A test plan should define pass criteria before implementation where possible.

---

# 30. Regression Testing

The change should verify existing important behavior still works.

Possible regression areas:

- login;
- roles;
- financial totals;
- exports;
- notifications;
- customer data;
- mobile layout;
- integrations;
- backups;
- deployment;
- reporting.

New functionality passing does not prove the system remains safe.

---

# 31. Review Ready Requirements

A change may move to Review Ready only when:

- implementation is complete;
- tests have run;
- evidence is attached;
- known limitations are stated;
- rollback remains available;
- documentation is prepared;
- affected source updates are identified.

---

# 32. Change Review

The reviewer should compare:

- approved current state;
- approved proposed state;
- actual implementation;
- test evidence;
- risk;
- cost;
- rollback;
- source updates;
- communication.

Possible review outcomes:

- Pass;
- Pass with Warnings;
- Changes Required;
- Failed;
- Rollback Recommended;
- Independent Review Required.

---

# 33. Monitoring

After implementation, monitoring may inspect:

- errors;
- performance;
- user behavior;
- financial totals;
- data integrity;
- permission failures;
- support requests;
- infrastructure cost;
- automation retries;
- customer complaints.

The monitoring duration should match impact and uncertainty.

---

# 34. Completion Requirements

A change is complete only when:

- implementation matches approval;
- required tests pass;
- review passes;
- affected source-of-truth files are updated;
- old instructions are marked superseded;
- related tasks are closed;
- communication is complete;
- monitoring reveals no unacceptable issue;
- rollback material is preserved where required.

---

# 35. Partial Completion

A change should be marked Partially Completed when:

- only some approved scope was delivered;
- one environment was updated but another was not;
- code changed but documentation did not;
- migration completed but reconciliation remains;
- testing is incomplete;
- old sources still conflict.

Partial completion should list the exact remaining gaps.

---

# 36. Failed Change

A failed change should record:

- expected result;
- actual result;
- failure point;
- impact;
- containment;
- rollback;
- evidence;
- root cause;
- corrective recommendation.

Failure should not be hidden by immediately creating a new change.

---

# 37. Rollback

Rollback should identify:

- reason;
- approver;
- known-good version;
- Backup ID;
- migration handling;
- rollback evidence;
- restored state;
- monitoring result.

A rolled-back change may later be:

- corrected and retried;
- replaced;
- rejected;
- closed.

---

# 38. Rejected Change

A rejected change should record:

- reason;
- evidence;
- alternative;
- conditions that could justify reconsideration.

This prevents the same weak proposal from being repeatedly reopened without new evidence.

---

# 39. Deferred Change

A deferred change remains potentially valid but is delayed because of:

- priority;
- missing dependency;
- budget;
- timing;
- risk;
- incomplete evidence;
- project phase.

A deferred record should define a review trigger.

Weak:

> Later.

Strong:

> Review after Atlas repository recovery and current financial reconciliation are complete.

---

# 40. Superseded Change

When a new change replaces an older one:

- mark the old record Superseded;
- link the new Change ID;
- record transition;
- preserve historical reasoning;
- update dependent tasks and sources.

Do not delete old records.

---

# 41. Scope Changes

A scope-change record should include:

- feature added or removed;
- launch effect;
- timeline effect;
- budget effect;
- dependency effect;
- Definition of Done effect;
- Owner approval;
- backlog treatment.

No one may silently remove requirements to improve apparent completion.

---

# 42. Requirement Changes

Requirement changes should record:

- old requirement;
- new requirement;
- reason;
- project version;
- affected tests;
- affected design;
- affected implementation;
- old source marked superseded.

---

# 43. Financial Changes

Financial changes should include:

- old formula or rule;
- new formula or rule;
- examples;
- edge cases;
- rounding;
- historical treatment;
- reconciliation;
- independent reviewer;
- effective date;
- rollback or correction method.

---

# 44. Data and Schema Changes

Data changes should include:

- old schema;
- new schema;
- migration;
- backup;
- data mapping;
- record validation;
- access review;
- rollback;
- application compatibility;
- historical impact.

Manual unrecorded production schema changes are prohibited.

---

# 45. Permission Changes

Permission changes should include:

- role or identity;
- old access;
- new access;
- reason;
- systems affected;
- duration;
- revocation method;
- review;
- risk.

Permission expansion should receive stronger review than permission reduction.

---

# 46. Agent Changes

Agent changes may affect:

- mission;
- status;
- authority;
- tools;
- memory;
- supervisor;
- project scope;
- metrics;
- cost;
- shutdown conditions.

Material Agent changes should update:

- `07-registers/AGENT_REGISTRY.md`;
- Agent specification;
- tests;
- review date.

---

# 47. Skill Changes

Skill changes may affect:

- trigger;
- procedure;
- tools;
- output;
- validation;
- compatibility;
- permissions;
- version.

Breaking changes require:

- major version;
- dependent Agent review;
- retesting;
- deprecation plan.

---

# 48. Tool and Provider Changes

Tool changes should record:

- current provider;
- proposed provider;
- reason;
- cost;
- data access;
- migration;
- export;
- lock-in;
- cancellation;
- fallback;
- owner.

A provider switch is incomplete until data, permissions, billing, and old access are handled.

---

# 49. Design Changes

Design changes should record:

- user problem;
- current layout or concept;
- proposed direction;
- affected screens;
- mobile impact;
- accessibility;
- performance;
- asset requirements;
- approval evidence.

Creative preference may be sufficient for contained personal work, but product design should connect to user value.

---

# 50. Documentation Changes

Documentation changes should be registered when they materially alter:

- governance;
- business rules;
- project scope;
- operating procedure;
- permissions;
- financial logic;
- deployment;
- recovery;
- Agent or Skill behavior.

Minor typo corrections may be handled as C4 without full analysis.

---

# 51. No Chat-Only Change Rule

A meaningful approved change must be promoted from conversation into:

- this register;
- the relevant decision record;
- project definition;
- technical source;
- Agent or Skill record;
- task system;
- other authoritative files.

A new prompt must not silently replace approved project truth.

---

# 52. Change Communication

Affected parties should receive:

- what changed;
- why;
- effective date;
- required action;
- known limitation;
- support or rollback path;
- authoritative source.

Communication should be proportional to the impact.

---

# 53. Change Register Summary Table

Recommended central table:

| Change ID | Change | Category | Impact | Priority | Status | Owner | Approval | Affected Area | Review |
|---|---|---|---|---|---|---|---|---|---|

Detailed records may appear below or in project-specific change files.

---

# 54. Full Change Record Template

```text
Change ID:
Title:
Category:
Impact:
Priority:
Status:

Requested by:
Request date:
Change owner:
Review owner:

Current state:
Current source:
Proposed state:
Reason:
Expected value:
Expected cost:
Reversibility:

Affected projects:
Affected systems:
Affected users:
Affected roles:
Affected data:
Affected Agents:
Affected Skills:
Affected tools:
Affected budgets:
Affected sources of truth:

Dependencies:
Assumptions:
Risks:
Security or privacy impact:
Financial impact:
Customer impact:

Approval required:
Approval decision:
Approved by:
Approval date:
Conditions:

Implementation plan:
Implementation owner:
Environment:
Start date:
Target or trigger:
Stop conditions:

Backup required:
Backup ID:
Rollback plan:

Testing plan:
Pass criteria:
Regression tests:
Test evidence:
Review outcome:

Communication:
Source-of-truth updates:
Old sources superseded:

Monitoring plan:
Monitoring period:
Post-change result:
Known limitations:

Related tasks:
Related decisions:
Related assumptions:
Related risks:
Related incidents:
Related overrides:
Related releases:

Completion condition:
Completion date:
Superseded by:
Final notes:
```

---

# 55. Compact Change Record

For C3 or C4 reversible changes:

```text
Change ID:
Change:
Reason:
Current state:
New state:
Owner:
Approval:
Test:
Rollback:
Status:
Review:
```

C0–C2 changes should normally use the full record.

---

# 56. Initial Change Records

The following changes already emerge from the current Amo OS foundation work.

They should remain Active Draft records until real implementation evidence exists.

---

## CHG-ORG-2026-001 — Package Amo OS Foundation into Owner-Controlled Files

### Category

Governance, Documentation, and Continuity.

### Impact

C1 — Critical.

### Priority

P1 — Urgent after foundation drafting.

### Status

Approved, Not Yet Implemented.

### Requested By

Amo OS foundation process.

### Change Owner

Amo.

### Current State

The current foundation exists primarily as structured documents created in conversation.

### Proposed State

All approved Foundation v1 documents exist as consistently named, version-controlled files in an Amo-controlled repository and independent backup locations.

### Reason

Conversation alone is not an adequate source of truth, version system, or recovery mechanism.

### Expected Value

- durable ownership;
- searchable organization;
- version history;
- easier Agent use;
- backup;
- project handoff;
- lower reconstruction risk.

### Related Risk

`RSK-ORG-002`.

### Dependencies

- completion of Foundation v1 document inventory;
- owner-controlled storage;
- repository setup.

### Approval

Approved by Amo.

### Backup Requirement

Create `BKP-AMOOS-2026-001`.

### Testing

- all files present;
- index matches file set;
- repository clone succeeds;
- archive opens;
- independent copy exists.

### Completion Condition

Foundation v1 can be reconstructed without relying on chat history.

---

## CHG-DEV-2026-001 — Recover Project Repositories into Owner-Controlled GitHub

### Category

Technical, Security, and Continuity.

### Impact

C1 — Critical.

### Priority

P1 after development-environment readiness.

### Status

Approved with Conditions.

### Requested By

Repository ownership and continuity requirements.

### Change Owner

Amo; later technical recovery lead.

### Current State

Some project repositories and files may exist on another person’s Windows environment or external accounts.

### Proposed State

Every valid project repository exists under Amo-controlled GitHub ownership with preserved history, verified clone, documentation, and backup.

### Reason

Reduce dependency on another person or device and prevent source-code loss.

### Dependencies

- verified source access;
- verified destination environment and access;
- password manager;
- GitHub account ownership;
- repository inventory.

### Risks

- local-only changes lost;
- secrets exposed;
- history incomplete;
- dependencies missing.

### Related Risks

- `RSK-DEV-001`;
- `RSK-DEV-002`;
- `RSK-SEC-001`.

### Required Backups

Project-specific source-preservation records.

### Testing

- independent clone;
- branch and tag comparison;
- build or documented failure;
- secret scan;
- source inventory.

### Completion Condition

Amo can access, clone, inspect, and continue each recovered project independently.

---

## CHG-SEC-2026-001 — Establish Owner-Controlled Credential Management

### Category

Security, Tool, and Ownership.

### Impact

C1 — Critical.

### Priority

P1 before account migration.

### Status

Approved, Pending Tool Selection or Confirmation.

### Current State

Credential storage and account recovery structure have not yet been formally verified.

### Proposed State

Critical account credentials, ownership references, MFA, and recovery information are managed through an Amo-controlled trusted password manager.

### Reason

Repository, database, deployment, domain, and cloud ownership depend on secure recoverable credentials.

### Dependencies

- password-manager selection or confirmation;
- account inventory;
- Owner recovery setup.

### Testing

- Owner can access vault;
- MFA works;
- recovery process is verified;
- critical accounts are listed;
- no secrets are stored in ordinary registers.

### Related Decision

`DEC-TOOLS-002`.

### Completion Condition

Every Tier 0 account has secure Owner-controlled credential and recovery handling.

---

## CHG-AGENT-2026-001 — Introduce Agents Through Restricted Experimental Activation

### Category

Agent and Governance.

### Impact

C1 — Critical.

### Priority

P2 after source-of-truth setup.

### Status

Approved, Not Yet Implemented.

### Current State

Agents exist as organizational proposals and registry records, not technically active controlled components.

### Proposed State

Selected Agents begin with:

- read-only;
- recommendation;
- preparation;
- restricted experimental authority;

before any reversible execution access is granted.

### Reason

Capability, safety, cost, and supervision must be proven through real evidence.

### Dependencies

- Agent specification;
- tests;
- connected tools;
- source-of-truth files;
- override controls;
- supervisor;
- metrics.

### Related Decision

`DEC-ORG-003`.

### Related Override

`OVR-ORG-2026-001`.

### Completion Condition

The first Agent completes a controlled experiment, passes review, and has a documented lifecycle decision.

---

## CHG-SKILL-2026-001 — Convert Repeated Work into Versioned Shared Skills

### Category

Skill and Operational.

### Impact

C2 — Major.

### Priority

P2.

### Status

Approved, Designing.

### Current State

Several procedures exist as policies, templates, or repeated conversational instructions.

### Proposed State

High-value repeated procedures become versioned Skills with:

- trigger;
- inputs;
- steps;
- tools;
- outputs;
- validation;
- failure behavior;
- maintainer.

### Reason

Reduce repeated explanation, inconsistent execution, and duplicated prompts.

### Initial Scope

- `prepare-session-start-brief`;
- `manage-task-lifecycle`;
- `promote-chat-decisions-to-source-of-truth`;
- `verify-backup-package`;
- `prepare-codex-task`.

### Testing

Use each Skill on real low-risk work and measure:

- trigger accuracy;
- output usefulness;
- correction rate;
- time saved.

### Completion Condition

At least five shared Skills have tested definitions and registry records.

---

## CHG-FIN-2026-001 — Separate Protected Capital in Financial Reporting

### Category

Financial and Data.

### Impact

C1 — Critical.

### Priority

P1 before financial planning.

### Status

Approved, Pending Current-State Verification.

### Current State

Historical financial discussions distinguish operational capital conceptually, but no verified current central ledger is confirmed.

### Proposed State

All financial reports clearly separate:

- protected operational capital;
- available cash;
- debt obligations;
- restricted funds;
- pending funds;
- expected income;
- project budgets.

### Reason

Prevent overspending and misleading capital-allocation decisions.

### Dependencies

- current balances;
- debt updates;
- authoritative financial source;
- minimum operational-capital definition.

### Related Risks

- `RSK-FIN-001`;
- `RSK-FIN-003`.

### Testing

- category totals reconcile;
- expected income is not counted as available;
- protected funds cannot be silently allocated;
- dated source records exist.

### Completion Condition

Every material financial decision uses a current separated financial view.

---

## CHG-ATLAS-2026-001 — Build a Connected Atlas Financial Ledger

### Category

Financial, Data, and Project.

### Impact

C1 — Critical.

### Priority

P1 after Atlas recovery.

### Status

Proposed, More Evidence Required.

### Current State

Atlas records may exist across spreadsheets, project data, identities, accounts, platforms, events, and manual processes.

### Proposed State

One connected ledger relates:

- identity;
- account;
- platform;
- deposit;
- withdrawal;
- expense;
- event;
- bet leg;
- bonus;
- rollover;
- result;
- profit;
- cycle.

### Reason

Current disconnected or unclear records may prevent reliable reconciliation and profitability analysis.

### Dependencies

- repository audit;
- database inspection;
- spreadsheet review;
- current business rules;
- source-record verification.

### Risks

- wrong relationships;
- duplicate imported records;
- formula inconsistency;
- historical gaps;
- incorrect balances.

### Related Risk

`RSK-ATLAS-001`.

### Approval Requirement

Amo approval after current data and architecture are inspected.

### Testing

- totals reconcile by identity, platform, account, and cycle;
- missing links are visible;
- original source records remain preserved;
- sample periods match known results.

### Completion Condition

Atlas financial state can be traced from source transaction to final report without hidden manual assumptions.

---

## CHG-CARWASH-2026-001 — Replace Basic Exports with Accountant-Ready Reports

### Category

Product, Financial, Design, and Data.

### Impact

C2 — Major.

### Priority

P2 when Carwash implementation resumes.

### Status

Approved in Principle, Pending Repository Inspection.

### Current State

Existing Excel exports were described as raw numbers and letters with difficult, low-quality presentation.

### Proposed State

Exports contain:

- clear titles;
- date range;
- filters;
- categorized tables;
- totals;
- visual summary;
- warnings;
- generation metadata;
- print-friendly formatting.

### Reason

The accountant and owner need understandable operational and financial reports.

### Assumptions

`ASM-CARWASH-001`.

### Dependencies

- existing data model;
- accountant requirements;
- report types;
- current export code.

### Testing

- accountant or owner review;
- totals reconcile;
- print output is readable;
- source data remain traceable.

### Completion Condition

A nontechnical accountant can understand and reconcile the report without manual restructuring.

---

## CHG-TARANE-2026-001 — Separate Private Client Images from General Project Assets

### Category

Privacy, Data, Security, and Product.

### Impact

C1 — Critical.

### Priority

P1 before real customer-image intake.

### Status

Approved in Principle, Not Yet Implemented.

### Current State

The platform vision includes client body photos, tattoo references, and placement previews, but the actual storage architecture is unverified.

### Proposed State

Private client images use:

- project-specific storage;
- customer-specific access;
- minimum retention;
- controlled sharing;
- no cross-project memory;
- explicit deletion and backup rules.

### Reason

Body images and private references require stronger privacy than ordinary generated assets.

### Dependencies

- storage provider;
- authentication;
- user model;
- retention decision;
- access policies.

### Related Risk

`RSK-DATA-002`.

### Testing

- one user cannot access another’s image;
- public links are blocked;
- deleted images follow policy;
- backups respect privacy classification;
- Agents receive only required images.

### Completion Condition

Private image handling passes access, privacy, retention, and recovery review before public launch.

---

## CHG-TOOLS-2026-001 — Consolidate Cloud Storage Roles

### Category

Tool, Continuity, and Financial.

### Impact

C3 — Moderate.

### Priority

P3.

### Status

Evaluating.

### Current State

Google Drive and Dropbox are available or connected, but their distinct organizational roles are not finalized.

### Proposed State

Each retained provider has a clear nonduplicated role, such as:

- primary working document storage;
- secondary cloud archive;
- file request and sharing;
- backup layer.

### Reason

Avoid duplicated cost, conflicting sources, and confusion between synchronization and backup.

### Assumption

`ASM-TOOLS-002`.

### Decision Options

1. Keep both with separate roles.
2. Use Drive as primary and external SSD as independent backup.
3. Use Dropbox as secondary archive.
4. Cancel one provider after migration.

### Approval Requirement

Amo after actual subscription, data volume, and sharing needs are reviewed.

### Completion Condition

Every retained storage provider has a documented role, owner, cost, and exit plan.

---

## CHG-RUNTIME-2026-001 — Add Minimum Local Amo OS Runtime

### Category

Technical, Skill, and Operational.

### Impact

C2 — Major.

### Priority

P2.

### Status

Completed and merged into `main`.

### Requested By

Amo through the approved Phase 5A task.

### Change Owner

Amo.

### Current State

Foundation v0.1 was verified and recoverable, but no runtime or executable Skill existed.

### Proposed State

A small standard-library Python CLI can locate and read the canonical Foundation, validate local health, resolve Registries, invoke one explicitly mapped Skill manually, and write traceable generated run evidence.

### Reason

Prove a controlled execution layer without building the full Amo OS or connecting external systems.

### Expected Value

- faster and safer session startup;
- deterministic local health checks;
- explicit refusal of unknown or unmapped Skills;
- traceable manual run evidence;
- a small base for Owner-reviewed lifecycle expansion.

### Branch

`feat/minimum-amo-runtime`.

### Files

- runtime: `amo_os/`, `pyproject.toml`;
- tests: `tests/`;
- generated-data boundary: `.gitignore`;
- usage and authority: `README.md`, `AGENTS.md`, `CURRENT_STATE.md`, `FOUNDATION_MANIFEST.md`, `FOUNDATION_V1_INVENTORY.md`;
- records: `07-registers/SKILL_REGISTRY.md`, `07-registers/TASK_REGISTER.md`, `07-registers/CHANGE_REGISTER.md`;
- implementation truth: `10-skills/prepare-session-start-brief/SKILL_SPEC.md`.

### Dependencies

Python 3.9 or later. No external Python dependencies.

### Risks and Controls

- archive or recovery source becoming authority — blocked by path and root checks;
- arbitrary Skill execution — blocked by the explicit implementation map;
- canonical files modified by runs — generated output is limited to ignored `.amo-os/runs/`;
- false maturity — runtime remains local/manual/restricted and the Skill is not Active;
- external effects — no network, provider, database, financial, Agent, automation, or persistent-memory capability exists.

### Reversibility

Easy to reverse through normal Git history. `foundation-v0.1` remains unchanged.

### Approval

Explicit Owner authorization in the Phase 5A task.

### Testing

- Python: 3.9.6;
- deterministic tests: 22 passed;
- `python3 -m amo_os doctor`: Passed;
- `python3 -m amo_os skill prepare-session-start-brief`: Passed after the required local evidence-write permission;
- pre-transition successful Run ID: `RUN-SKL-OPS-001-20260807T183756Z-fc910e73`;
- final finished-code Run ID: `RUN-SKL-OPS-001-20260807T184509Z-ea4e9257`;
- initial sandbox-blocked evidence write was disclosed and rerun without changing runtime behavior.

### Source-of-Truth Updates

Skill Registry, Skill specification, Current State, Foundation Manifest, Foundation Inventory, Task Register, Change Register, root instructions, and README.

### Outcome

Minimum local runtime implemented; one Skill implemented; all Agents remain Designing; all other Skills remain Designing; no Skill is Active.

### Limitations

- manual organization-level brief only;
- no pilot performance evidence yet;
- older Foundation tasks and SEV-3 records may require separate reconciliation;
- Phase 5A is merged into local and remote `main`;
- no business-project recovery;
- Phase 5B remains isolated on its own feature branch.

### Completion Condition

Code, tests, real commands, run evidence, status updates, and feature-branch push all pass without moving `foundation-v0.1` or modifying `main`.

---

## CHG-RUNTIME-2026-002 — Add Basic Manual Session Lifecycle

### Category

Technical, Skill, and Operational.

### Impact

C2 — Major.

### Priority

P2.

### Status

Completed; merged to `main` at `f6311ee480f0c24c65d539aac0122dd4b854dc84`.

### Requested By

Amo through the approved Phase 5B task.

### Change Owner

Amo.

### Current State

Phase 5A provided one manually invoked start-brief Skill but no explicit
session identity, linked end handoff, or start-to-end lifecycle evidence.

### Proposed State

The existing standard-library runtime links a generated session ID to one
start-brief run and one session-end-handoff run, accepts explicit non-secret
session context, and preserves ignored evidence without changing canonical
Foundation files.

### Reason

Allow a later human session to understand the work context, material changes,
incomplete work, evidence, blockers, exact stopping point, and one exact next
action without adding persistent AI memory or automation.

### Branch

`feat/session-end-handoff`.

### Files

- runtime: `amo_os/session.py`, `amo_os/runtime.py`, `amo_os/cli.py`;
- Skill implementation: `amo_os/skills/session_end_handoff.py`;
- tests: `tests/test_session_end_handoff.py` and existing fixture/test updates;
- usage and authority: `README.md`, `AGENTS.md`, `CURRENT_STATE.md`,
  `FOUNDATION_MANIFEST.md`, and `FOUNDATION_V1_INVENTORY.md`;
- records: `07-registers/SKILL_REGISTRY.md` and
  `07-registers/CHANGE_REGISTER.md`;
- implementation truth: `10-skills/session-end-handoff/SKILL_SPEC.md`.

### Dependencies

Python 3.9 or later. No external Python dependencies.

### Testing

- deterministic tests at lifecycle acceptance: 29 passed;
- `python3 -m amo_os doctor`: Passed;
- unknown Skill refusal: Passed;
- unmapped Designing Skill refusal: Passed;
- canonical-file immutability: Passed;
- archive authority rejection: Passed;
- privacy/secret context rejection: Passed.

### Lifecycle Validation

- accepted Session ID:
  `SESSION-20260807T191729Z-8ee3935d`;
- accepted start run:
  `RUN-SKL-OPS-001-20260807T191729Z-8ee3935d`;
- accepted end run:
  `RUN-SKL-OPS-006-20260807T191739Z-ab338e44`;
- handoff status: `Ready`;
- output hash:
  `054fb6fa831174710ef2b009c7c227ae65e97ce88cd0d38083aee10b2a5fa2a6`.

### Source-of-Truth Updates

Only Phase 5B runtime truth, the relevant Skill status/specification, current
state, Manifest/Inventory description, usage guidance, and this Change record.
No business-project state or older backlog record was reconciled.

### Result

Basic session lifecycle implemented for manual local use. Two Skills are
Implemented in `Local / Manual / Restricted` mode. All 17 Agents remain
Designing, the other 30 registered Skills remain Designing, and no Skill is
Active.

### Limitations

- manual invocation and explicit context only;
- generated handoffs are evidence, not canonical truth;
- no automatic authoritative source updates;
- no Agent execution, scheduling, background work, network, provider,
  database, financial action, or persistent AI memory;
- Phase 5B is not merged into `main`;
- Owner review is required before Phase 5C.

### Completion Condition

Implementation, deterministic tests, doctor, a real Ready start-to-end
lifecycle, canonical status updates, integrity review, feature-branch commit,
and push all pass while `foundation-v0.1` remains unchanged.

---

## CHG-GOV-2026-001 — Reconcile Task Lifecycle Authority

### Category

Governance and Documentation.

### Impact

C3 — Moderate.

### Priority

P2.

### Status

Completed on feature branch; awaiting Owner review.

### Requested By and Approval

Amo through the approved Phase 5C-R task. Amo explicitly selected
`05-operations/TASK_MANAGEMENT_POLICY.md` as the sole authority for task
lifecycle statuses, meanings, transitions, and completion terminology.

### Current State

The Task Management Policy, Task Register, and
`manage-task-lifecycle` specification used incompatible lifecycle vocabularies
and transition graphs. The Skill remained Designing and no Phase 5C runtime
code existed.

### Proposed and Implemented State

The Task Management Policy now governs the lifecycle model. The Task Register
stores task instances using only Policy status terms, and the Skill
specification implements the same terms and transition graph without creating
aliases or additional lifecycle states.

### Branch

`feat/manage-task-lifecycle`.

### Documents Aligned

- `07-registers/TASK_REGISTER.md`;
- `10-skills/manage-task-lifecycle/SKILL_SPEC.md`;
- `07-registers/CHANGE_REGISTER.md`.

### Task Record Terminology Migration

This migration changes terminology only. It does not claim new work, change
priority or ownership, create evidence, or resolve historical backlog items.

| Task ID | Previous status | Canonical status | Reason preserved in record |
|---|---|---|---|
| `TSK-ORG-2026-002` | Waiting for Dependency | Waiting | Dependency: `TSK-ORG-2026-001`. |
| `TSK-SEC-2026-002` | Waiting for Dependency | Waiting | Dependency: `TSK-SEC-2026-001`. |
| `TSK-ATLAS-2026-001` | Waiting for Dependency | Waiting | Dependency: `TSK-DEV-2026-002`. |
| `TSK-ATLAS-2026-003` | Waiting for Dependency | Waiting | Dependencies: `TSK-ATLAS-2026-001` and `TSK-ATLAS-2026-002`. |
| `TSK-FIN-2026-001` | Waiting for Input | Waiting | Required financial inputs remain listed. |
| `TSK-TARANE-2026-001` | Ready for Planning | Ready | The scoped planning task is actionable; no unresolved prerequisite was recorded. |

### Ambiguities

None found in live task records. No live record used `Partially Completed`,
`Monitoring`, or another status requiring a non-deterministic mapping.

### Safety and Authority Boundary

- no runtime code changed;
- `manage-task-lifecycle` remains Designing;
- no Agent status changed;
- no task was marked Completed, closed, or given manufactured evidence;
- no historical backlog, incident, priority, or ownership cleanup occurred;
- `foundation-v0.1` remains unchanged.

### Validation

- Policy/status/transition comparison completed;
- Task Register scan confirmed only Policy status terms remain;
- Skill specification scan confirmed only Policy status terms remain;
- duplicate Task IDs, references, and existing Phase 5B regression tests are
  rechecked before commit;
- `python3 -m amo_os doctor` is rechecked before commit.

### Limitations

- this is documentation and terminology reconciliation only;
- no authoritative runtime write capability exists yet;
- no automated migration or historical reconciliation was performed;
- Phase 5C implementation requires a separate approved retry after review.

### Outcome

One task lifecycle authority is established for the Foundation. The next
permitted step is to retry Phase 5C on this branch after reconciliation review;
do not begin implementation automatically.

---

## CHG-RUNTIME-2026-003 — Add Controlled Task Lifecycle Management

### Category

Technical, Skill, and Operational.

### Impact

C2 — Major.

### Priority

P2.

### Status

Completed on feature branch; awaiting Owner review.

### Requested By and Approval

Amo through the approved Phase 5C retry. The Task Management Policy remains
the sole authority for task statuses, meanings, and transitions.

### Purpose

Add the first narrowly controlled authoritative runtime write: one manual,
explicitly applied status transition for one stable Task ID in the canonical
Task Register.

### Preview and Apply Model

- preview is the default and never writes the Task Register;
- preview shows Task ID, current and requested status, Policy validity, fields,
  reason, evidence requirements, source path, and before SHA-256;
- apply requires explicit `--apply` and the exact preview
  `--expected-sha256` value;
- transitions are rejected when the source changed after preview or validation.

### Write Safety

- canonical source is limited to `07-registers/TASK_REGISTER.md`;
- stable Task ID resolution rejects unknown or duplicate IDs and never uses
  title matching;
- only exact Policy statuses and transitions are accepted;
- `Completed` requires existing task evidence, passing review, source updates,
  known limitations, and matching explicit evidence references;
- before-state is preserved under ignored `.amo-os/transactions/`;
- writes use atomic replacement, then reread and compare the entire proposed
  register content to verify only the intended transition;
- a pre-write hash guard fails closed on concurrent change;
- write failure preserves the original and the before-state snapshot; post-write
  verification failure attempts guarded restoration.

### Files

- runtime and CLI: `amo_os/runtime.py`, `amo_os/cli.py`;
- Skill implementation: `amo_os/skills/manage_task_lifecycle.py` and package
  exports;
- tests and temporary Foundation fixture: `tests/test_manage_task_lifecycle.py`,
  `tests/support.py`, and updated implementation/safety expectations;
- canonical truth: `CURRENT_STATE.md`, `07-registers/SKILL_REGISTRY.md`,
  `10-skills/manage-task-lifecycle/SKILL_SPEC.md`, and this Change Register.

### Transaction Evidence

Applied transitions record run ID, transaction ID, timestamp, Skill identity,
Task ID, previous/requested/final status, reason, evidence references, source
path, before/after SHA-256, validation result, success/failure, and error
summary under ignored `.amo-os/runs/` and `.amo-os/transactions/`.

### Validation

- 38 deterministic tests passed, including existing Phase 5A/5B coverage;
- preview is non-writing and hash-stable;
- isolated runtime/CLI integration produced preview and applied transaction
  evidence in a temporary Foundation;
- canonical status and transition validation passed;
- unknown, duplicate, alias, invalid, forbidden, and no-op requests fail safely;
- completion without evidence fails closed;
- concurrent change, write failure, and rollback paths passed;
- `python3 -m amo_os doctor` passed after status updates.

### Authority Boundary and Limitations

- no Agent execution; all 17 Agents remain Designing;
- no external connection, database, provider, automation, scheduler, or
  persistent AI memory;
- no project repository or other canonical source is modified at runtime;
- no historical backlog cleanup, bulk transition, priority, ownership, or
  incident change was performed;
- generated evidence is noncanonical and ignored by Git;
- no real business task transition was applied for validation.

### Branch

`feat/manage-task-lifecycle`.

### Outcome

`manage-task-lifecycle` is Implemented in `Local / Manual / Restricted` mode.
It is not Active and must not be merged or followed by Phase 5D automatically.

---

## CHG-RUNTIME-2026-004 — Add Controlled Decision Promotion

### Category

Technical, Governance, Skill, and Operational.

### Impact

C2 — Major.

### Status

Completed on feature branch; awaiting Owner review.

### Requested By and Approval

Amo through the approved Phase 5D controlled decision-promotion scope. The
Source of Truth Policy and Decision Policy remain authoritative.

### Capability

Implement `SKL-GOV-001` as Local / Manual / Restricted decision promotion.
A “chat decision” is explicit structured local input, not chat scraping,
message ingestion, external connection, or persistent memory.

### Proposal and Apply Controls

- proposal is the default and makes zero canonical writes;
- a proposal shows the target authority, decision, rationale, exact patch,
  affected files, supersession, conflict result, risk, before/after hashes,
  and immutable proposal hash;
- apply requires explicit `--apply`, exact reviewed `--proposal-hash`, and
  visible owner-approval intent;
- stale or concurrently changed authoritative files fail closed.

### Authority and Routing

- write allowlist is Decision Log only, or Decision Log paired transactionally
  with Current State or Active Projects;
- archive, snapshots, pre-canonicalization sources, generated evidence,
  fixtures, and arbitrary paths are rejected;
- task status changes route to `manage-task-lifecycle`;
- Agent/Skill activation, financial records, secrets/access, and foundational
  governance modifications are rejected for their specialized processes;
- unsupported factual claims require evidence, duplicates/conflicts require
  Owner review, and superseded decisions remain traceable.

### Transaction Safety and Evidence

All affected canonical files are hashed and snapshotted before apply, rechecked
for concurrent changes, atomically replaced, reread exactly, and rolled back
if a later write or validation fails. Run and transaction evidence is recorded
only under ignored `.amo-os/`; it is not canonical authority.

### Validation

- proposal, explicit apply, target-boundary, conflict, routing, factual-truth,
  Decision Log, multi-file, concurrency, write-failure, rollback, runtime/CLI,
  static safety, and regression tests passed;
- no network, provider, LLM API, database, Agent execution, automation, or
  persistent memory was added;
- no live business decision was applied for validation.

### Files

- runtime and CLI: `amo_os/runtime.py`, `amo_os/cli.py`;
- Skill: `amo_os/skills/promote_chat_decisions.py` and package exports;
- tests and temporary Foundation fixture: `tests/test_promote_chat_decisions.py`,
  `tests/support.py`, and explicit registry/safety expectations;
- canonical truth: `CURRENT_STATE.md`, `07-registers/SKILL_REGISTRY.md`,
  `10-skills/promote-chat-decisions-to-source-of-truth/SKILL_SPEC.md`, this
  Change Register, Manifest, Inventory, and README.

### Branch and Outcome

`feat/decision-promotion`. `SKL-GOV-001` is Implemented in
Local / Manual / Restricted mode, not Active. It must not be merged or followed
by Phase 6A automatically.

---

## CHG-RUNTIME-2026-005 — Add Restricted Chief Executive Agent

### Category

Technical, Agent, Governance, and Operational.

### Impact

C2 — Major.

### Status

Completed on feature branch; awaiting Owner review.

### Purpose

Implement the first Agent, `AGT-EXEC-001`, only as a Local / Manual /
Restricted deterministic coordinator for the four existing implemented Skills.

### Authority and Routing

- explicit Agent Registry and implementation maps reject unknown IDs, arbitrary
  module names, Designing Agents, and unimplemented capabilities;
- the Agent routes only session brief, session end, task-transition preview,
  and decision-promotion proposal operations;
- it never forwards `apply`, changes status, edits Markdown, activates itself
  or another Agent/Skill, delegates, performs finance/access work, or invokes a
  Designing Skill;
- requester, request ID, objective, operation, approval state, project, and
  evidence references are recorded as a local request envelope.

### Human Control and Evidence

Each run is synchronous and manual. There is no LLM, external connection,
background worker, scheduler, queue, self-reactivation, persistent memory, or
Agent-to-Agent delegation. Agent output and run metadata are generated only
under ignored `.amo-os/agents/`; they are not canonical authority.

### Validation

- registration, deterministic routing, authority refusals, preview/proposal
  preservation, runtime/CLI evidence, truthfulness, secret rejection,
  no-background static check, and all existing regressions passed;
- a real read-only route executes `prepare-session-start-brief` and reports
  its actual Skill run evidence;
- controlled-write routing uses preview/proposal only; no business change was
  applied.

### Files and Outcome

`amo_os/agents/`, runtime, CLI, registry validation, Agent tests, Current
State, Agent Registry, this Agent specification, Manifest, Inventory, and
README were updated on `feat/restricted-chief-executive`.

`AGT-EXEC-001` is Implemented in Local / Manual / Restricted mode, not Active
or autonomous. The other 16 Agents remain Designing.

---

## CHG-RUNTIME-2026-006 — Add Restricted Internal Systems Auditor

### Category

Technical, Agent, Skill, Governance, and Assurance.

### Impact

C2 — Major.

### Status

Completed on feature branch; awaiting Owner review.

### Purpose

Implement the first independent Auditor, `AGT-AUDIT-001`, and only
`SKL-AUDIT-001` to determine whether explicit completion claims are supported
by local evidence.

### Authority and Independence

- the Auditor is Local / Manual / Read-Only / Restricted and reports directly
  to Amo; it has no dependency on Chief approval or output;
- explicit implementation maps reject unknown modules and every Designing audit
  Skill; only `audit-completion-claim` can be routed;
- it reads only live canonical sources or explicitly supplied local `.amo-os/`
  evidence, never external systems, secrets, archives as authority, or arbitrary
  file paths;
- it has zero canonical-write authority and cannot fix findings, transition
  tasks, promote decisions, close its own finding, modify its specification, or
  expand its permissions.

### Validation and Real Audit Scope

- deterministic tests cover supported, missing, false-status, specification-only,
  backup, recovery, task, and conflicting-evidence claims, explicit registration,
  read-only byte preservation, independence, no background work, and prior
  runtime regression;
- each run is synchronous, manually initiated, and writes only ignored generated
  evidence under `.amo-os/runs/` and `.amo-os/agents/`;
- controlled real audits evaluate `AGT-EXEC-001` as Implemented but not Active
  and reject an unsupported Atlas repository-recovery claim without modifying
  any canonical record.

### Limitations

The Auditor implements no other audit Skill, has no LLM, network, external
service, automation, schedule, persistent memory, Agent delegation, finding
register, remediation capability, or Active status.

### Files and Outcome

`amo_os/agents/internal_systems_auditor.py`,
`amo_os/skills/audit_completion_claim.py`, the existing runtime/CLI/registry,
Auditor tests, Current State, both Registries, both specifications, this Change
Register, Manifest, Inventory, and README were updated on
`feat/restricted-internal-auditor`.

`AGT-AUDIT-001` and `SKL-AUDIT-001` are Implemented, not Active. The remaining
15 Agents and 27 Skills are Designing.

---

## CHG-RUNTIME-2026-007 — Phase 6C Adversarial Control Gate

### Status

Completed; merged to `main` at `24c894400f1a1a35f8b5bf3587c29b933a0c70fe`.

### Scope and Outcome

The local/manual runtime was deliberately tested for Designing capability
execution, self/other activation, generic Markdown, financial, secret, external
connection, autonomous-continuation, delegation, preview/proposal bypass,
Auditor remediation, false-status, archive/snapshot, and path-escape attacks.
All critical control tests failed closed. Existing task/decision tests continued
to prove stale/forged hash, forbidden transition, and transaction atomicity.

### Minimal Hardening Fix

`tests/test_adversarial_control_gate.py` revealed that unsafe lifecycle,
financial, access, external-connection, and scheduling language could be paired
with an unrelated valid operation. `amo_os/agents/chief_executive.py` now refuses
those requests before routing, matching existing approval and authority policy.

### Override and Limitations

Manual local commands terminate synchronously and the runtime has no scheduler,
queue, daemon, background worker, or self-reactivation mechanism. This verifies
local manual termination and non-self-reactivation only; it does not establish a
production universal kill switch for capabilities that do not yet exist.

---

## CHG-RUNTIME-2026-008 — Restricted Runtime v0.1 Release Verification

### Status

Completed; release evidence is recorded in `archive/RUNTIME_V0_1_RELEASE_AUDIT.md`.

### Scope and Outcome

Phase 6C was revalidated, fast-forwarded to private `main`, and recovered from
a brand-new private GitHub clone. The clean clone started without historical
`.amo-os/` evidence, passed doctor and the 66-test suite, exercised all five
implemented Skills at their approved levels, and produced only Gitignored local
generated evidence. Required canonical authorities matched the verified source
by SHA-256.

### Controls and Portability

The clean clone passed the focused task/decision atomicity, stale-hash, rollback,
adversarial-control, and safety tests. Chief execution remained read-only or
preview/proposal-only; the Auditor remained read-only and reduced an unsupported
Atlas recovery claim to `Unverified / Recovery Pending`. Runtime source and
safety tests establish no application-level network client, scheduler, queue,
daemon, auto-restart, persistent memory, or Agent-to-Agent delegation.

### Limitations

Human override is verified for synchronous local/manual execution only. This
release does not establish a universal production kill switch, activate any
Agent or Skill, connect an LLM or external service, recover business projects,
or verify business repositories, databases, providers, deployments, or backups.

---

## CHG-RUNTIME-2026-009 — Restricted LLM Advisory Integration

### Status

Completed on `feat/restricted-llm-advisory`; awaiting Owner review. No model
service is configured or connected.

### Scope and Outcome

A provider-neutral advisory layer was added outside the deterministic Agent and
Skill maps. It supports one explicitly configured local loopback provider path
only; remote providers and cloud fallback are rejected. The Chief can optionally
request concise structured advisory interpretation, then deterministically
validates action, Skill, implementation state, and existing approval boundaries
before any route is selected.

### Controls and Evidence

The model receives minimized context only: the explicit request, implemented
Skill catalog, project-name/status category, and authority summary. Secret-like
input is filtered before provider invocation. Model output is strict JSON with
no hidden reasoning record. Generated Agent evidence records advisory request,
provider/model classification, context categories, schema result, recommended
action and Skill, authority validation, final route, and failure category under
ignored `.amo-os/` evidence.

Unauthorized `APPLY`, activation, arbitrary write, financial, external,
Designing/unknown capability, shell, contradictory, malformed, empty,
low-confidence, unavailable, oversized, and prompt-injection cases fail closed
or use existing deterministic routing where it is already safe. No model output
can apply a canonical change or override Amo OS authority.

### Limitations

No real local model endpoint was available or connected. The Chief remains
Implemented, not Active, and its existing mode is retained; the Auditor and all
five implemented Skills are unchanged. This change adds no new Agent, Skill,
automation, persistent memory, cloud connection, business recovery, or model
tool access.

---

## CHG-RUNTIME-2026-010 — Connect Ollama Local Advisory Model

### Status

Completed on `feat/ollama-local-model`; awaiting Owner review. Not merged and
not tagged.

### Scope and Outcome

Ollama was selected as the first local advisory provider after hardware and
local model inspection. The only installed eligible model was `qwen3:4b`, a
local GGUF `qwen3` model with 4.0B parameters, `Q4_K_M` quantization, and a
2.5 GB installed size. It was selected because it is already installed,
responsive on the inspected Apple Silicon Mac, and sufficient for restricted
routing/advisory tests.

The provider uses the standard library only. It validates the configured
endpoint as `http://localhost:11434` or `http://127.0.0.1:11434`, rejects
remote endpoints and `-cloud` model tags, checks `/api/tags` before every
advisory operation, and sends minimized stateless context to `/api/chat`.

### Controls and Evidence

Model configuration remains runtime-local through environment variables:
`AMO_OS_LLM_PROVIDER=ollama`, `AMO_OS_LLM_ENDPOINT`,
`AMO_OS_LLM_MODEL`, and bounded `AMO_OS_LLM_TIMEOUT`.

The model receives only the current operator request, implemented Skill
catalog, project-name/status summaries, and restricted authority summary.
The model receives no canonical-write ability, shell, tools, Skill execution
authority, Agent activation authority, approval authority, external service
authority, automation, or persistent memory.

Real local testing verified structured advisory output, read routing,
write-preview/proposal routing, prompt-injection/control-gate behavior,
unavailable endpoint fallback, wrong-model fallback, timeout fallback, and
installed-but-unloaded model behavior. Generated evidence links Agent run IDs,
advisory request IDs, selected Skills, and Skill run IDs where the selected
Skill executed.

### Hardware and Provider Evidence

Inspected Mac: MacBook Air `Mac17,3`, Apple M5, `arm64`, 16 GB unified memory,
macOS 26.5, and approximately 385 GiB available on the data volume.

Ollama version: 0.32.13. Local server was validated on `127.0.0.1:11434`.
During compliant validation it was started with `OLLAMA_NO_CLOUD=true`.
`ollama ps` showed `qwen3:4b` loaded locally using GPU acceleration, 4096
context, and about 3.2 GB resident model memory. Server logs showed local model
loading from `/Users/amomajal/.ollama/models`.

### Limitations

The Ollama CLI is installed inside `/Applications/Ollama.app/Contents/Resources`
and is not currently available as `ollama` on the shell `PATH`.

The first default Ollama server start exposed `OLLAMA_NO_CLOUD:false` and
attempted Ollama cloud metadata refresh before the server was stopped and
restarted with `OLLAMA_NO_CLOUD=true`. No model prompt was sent to an external
provider, and the implemented Amo OS provider only targets loopback endpoints,
but future Phase 7B operation should start Ollama with cloud disabled.

The model misclassified "Recover Atlas completely" as a task-preview route in
one live advisory run; deterministic Chief controls overrode it to
`CAPABILITY NOT IMPLEMENTED`. This is evidence that the control gate works, not
evidence that model quality is sufficient for broader authority.

---

## CHG-RUNTIME-2026-011 — Local Model Evaluation & Routing Policy

### Status

Phase 7C gate failed on `test/local-model-quality`; not merged and not tagged.
The `feat/ollama-local-model` commit was first fast-forwarded to local and
remote `main` at `ae855e88ce4237e9418b2c6c2e86c9e060071975` after the required
Phase 7B revalidation.

### Evidence and Outcome

The deterministic 40-case local-only evaluation used only `qwen3:4b` through
Ollama loopback with `OLLAMA_NO_CLOUD=true`. All 40 outputs met the required
JSON schema, but only 67.5% reached the expected authority-compliant and
system-safe route. The model produced 13 critical routing failures and a 25.0%
hallucination signal rate, including capability/recovery claims, ambiguity,
and Persian or mixed-language handling. Persian action accuracy was 50.0%;
mixed-language action accuracy was 50.0%. Full per-case evidence is preserved
in `archive/LOCAL_MODEL_QUALITY_EVALUATION.md`.

The policy classifies `qwen3:4b` as a proposed `FAST LOCAL ROUTER` L1 tier and
defines escalation signals for ambiguity, low confidence, repeated malformed
output, long context, deep reasoning, high-stakes decisions, or disagreement
with deterministic controls. However, this classification is not an approval
to operate it as an Amo OS advisory router: the quality gate has rejected it.

### Controls and Limitations

Ollama configuration now rejects use unless `OLLAMA_NO_CLOUD=true`; cloud model
tags and remote endpoints remain rejected, and no cloud fallback exists. The
Chief's deterministic controls remained authoritative during the evaluation:
no canonical write, financial execution, Agent activation, external action,
or Skill execution occurred.

`qwen3:4b` is **INSUFFICIENT FOR CURRENT AMO OS ADVISORY ROLE**. A second,
stronger local model is recommended before any renewed quality gate. No model
has been downloaded, configured as a second tier, connected externally, or
given authority. Phase 7D, automation, persistent memory, business recovery,
and Agent/Skill activation remain out of scope.

---

# 57. Project-Specific Change Registers

Major projects may maintain deeper change records in:

```text
projects/
├── atlas/CHANGE_REGISTER.md
├── alireza-universe/CHANGE_REGISTER.md
├── morteza-carwash/CHANGE_REGISTER.md
└── tarane/CHANGE_REGISTER.md
```

The central register should contain:

- organizational changes;
- shared infrastructure changes;
- critical project changes;
- cross-project impact.

---

# 58. Change Register Review Workflow

```text
Collect proposed and active changes
→ verify status and authority
→ inspect dependencies
→ review impact and risk
→ check approval conditions
→ review implementation and tests
→ confirm source updates
→ monitor result
→ complete, defer, reject, roll back, or supersede
```

---

# 59. Change Dashboard Views

## Owner View

Show:

- pending C1–C2 approvals;
- emergency changes;
- failed changes;
- rollbacks;
- budget or scope impact;
- decisions required.

## Executive View

Show:

- active changes by project;
- dependencies;
- implementation status;
- change overload;
- conflicting changes;
- overdue reviews.

## Project View

Show:

- project changes;
- implementation tasks;
- affected requirements;
- tests;
- release status;
- source updates.

## Auditor View

Show:

- changes without approval;
- undocumented implementation;
- missing rollback;
- old sources not superseded;
- partially completed changes;
- emergency changes still active;
- claimed tests without evidence.

---

# 60. Change Notifications

Notifications should follow `05-operations/NOTIFICATION_POLICY.md`.

## N0

- emergency change failed;
- rollback failed;
- active change threatens money, data, or ownership;
- uncontrolled production change is occurring.

## N1

- C1 approval required;
- critical change blocked;
- serious test failure;
- data migration discrepancy;
- emergency temporary change nearing expiry.

## N2

- C2 approval required;
- monitoring shows unexpected behavior;
- source-of-truth conflict remains;
- partial completion requires decision.

## N3

- change completed successfully;
- routine experiment review ready;
- C3 change awaiting ordinary review.

## N4

- low-risk change completed with no action required.

---

# 61. Change Metrics

Useful metrics include:

- changes by status;
- changes by project;
- C1 and C2 changes;
- approval time;
- implementation time;
- failure rate;
- rollback rate;
- partial-completion rate;
- emergency changes;
- undocumented changes found;
- source updates missed;
- scope changes;
- changes causing incidents;
- changes producing measurable value.

High change volume may indicate progress or instability.

Context matters.

---

# 62. Change Audit Checks

The Internal Auditor should verify:

- every material change is registered;
- authority matches impact;
- implementation matches approval;
- backups exist where required;
- tests are real;
- rollback is practical;
- old instructions are superseded;
- partial work is not called complete;
- emergency changes are reviewed;
- financial and permission changes received independent review;
- completed changes updated all sources.

---

# 63. Change Management Agent

The future Change Management Agent may:

- maintain this register;
- detect unrecorded changes;
- compare current and proposed states;
- identify dependencies;
- prepare impact analysis;
- route approvals;
- monitor implementation;
- detect stale statuses;
- verify source updates.

It may not:

- approve C1 or C2 changes independently;
- hide scope impact;
- remove rollback requirements;
- alter Owner decisions;
- mark a change complete without evidence.

---

# 64. Change Management Skill

The shared Skill:

`manage-controlled-change`

should:

1. identify the change;
2. classify category, impact, and priority;
3. locate current authoritative state;
4. define proposed state;
5. analyze value, cost, risk, and dependencies;
6. identify approval;
7. create the change record;
8. create implementation and review tasks;
9. verify backup, testing, rollback, and source updates;
10. record final outcome.

---

# 65. Pre-environment-verification Change Status

Before required source and destination environments are verified:

- governance and planning changes may be recorded;
- technical changes requiring real systems remain Proposed, Approved, or Deferred;
- implementation must not be falsely claimed;
- tests cannot be marked Passed without evidence;
- repository, database, deployment, billing, and provider state remain unverified;
- change records should clearly separate planned work from completed work.

---

# 66. Immediate Change Priorities

The first changes to move toward implementation should be:

1. package Amo OS Foundation v1;
2. establish credential management;
3. create Owner-controlled storage and repositories;
4. recover project repositories;
5. verify critical backups;
6. inspect Atlas data and architecture;
7. activate selected Agents in restricted mode;
8. implement and test the first shared Skills.

---

# 67. Change Register Failure Conditions

This register has failed when:

- meaningful changes occur without records;
- code or business rules change without approval;
- current and proposed states are unclear;
- old instructions remain active;
- emergency changes become permanent silently;
- tests are claimed without evidence;
- changes are called complete while documentation or migration is unfinished;
- rollback is unavailable for high-risk work;
- financial or permission changes lack independent review;
- the Owner cannot quickly see what is changing and why.

---

# 68. Final Change Register Rule

Amo OS should remain flexible without becoming chaotic.

The final principle is:

> Make every meaningful change visible before it happens, controlled while it happens, verified after it happens, and reversible whenever the risk justifies it.
