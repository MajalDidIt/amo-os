# AMO OS — WEEKLY REVIEW PROTOCOL

Version: 0.1  
Owner: Amo  
Authority: Foundational Operating Protocol  
Primary Language: English  
Status: Active Draft  
Last Updated: 2026-08-04

## 1. Purpose

This protocol defines how Amo OS reviews organizational and project performance at least once each week.

It examines:

- portfolio health;
- project progress;
- financial position;
- task execution;
- blockers;
- risks;
- decisions;
- Agent performance;
- Skill performance;
- backups;
- security;
- monetization;
- owner workload;
- next-week priorities.

The purpose is to detect drift before it becomes failure.

---

# 2. Core Weekly Principle

Daily operations focus on completing current work.

The weekly review determines whether the organization is still doing the correct work.

The final rule is:

> Do not measure only how much activity occurred. Determine whether important projects became healthier, safer, closer to deployment, or more valuable.

---

# 3. Relationship to Other Protocols

The operating cycle should follow:

```text
Session Start
→ Daily Operating Cycle
→ Task Execution
→ Session or Daily Summary
→ Weekly Review
→ Updated priorities
→ Next Session Start
```

The weekly review may update:

- `CURRENT_STATE.md`;
- `ACTIVE_PROJECTS.md`;
- task priorities;
- project backlogs;
- risk registers;
- Agent and Skill registries;
- budget records;
- decision logs;
- lessons learned.

---

# 4. Weekly Review Modes

## Standard Review

Used during normal operations.

Reviews all active projects and organizational systems at an executive level.

## Project-Focused Review

Used when one project requires deeper analysis.

Examples:

- Atlas financial review;
- Alireza Universe launch review;
- Carwash delivery review;
- Tarane validation review.

## Financial Review

Used when spending, capital protection, debt, revenue, or project economics require deeper attention.

## Incident Recovery Review

Used after a major security, financial, data, deployment, or customer incident.

## Foundation Review

Used while Amo OS is still being designed and implemented.

It focuses on:

- documents completed;
- policies missing;
- implementation readiness;
- dependencies before verified development-environment setup;
- unnecessary documentation growth.

---

# 5. Review Participants

Depending on current organizational maturity, the review may involve:

- Owner;
- Chief Executive Agent;
- Project Managers;
- Finance and Profitability Agent;
- Internal Auditor;
- Risk Agent;
- Task Operations Agent;
- relevant specialist Agents;
- relevant team members.

Before the Agents exist technically, the review may be conducted by Amo and ChatGPT using the same structure.

---

# 6. Review Inputs

The weekly review should inspect relevant current sources.

Recommended inputs:

- `CURRENT_STATE.md`;
- `ACTIVE_PROJECTS.md`;
- project status files;
- project backlogs;
- delivery-status files;
- task dashboard;
- Owner Action Queue;
- `07-registers/DECISION_LOG.md`;
- `07-registers/RISK_REGISTER.md`;
- `07-registers/ASSUMPTION_LOG.md`;
- `07-registers/AGENT_REGISTRY.md`;
- `07-registers/SKILL_REGISTRY.md`;
- `07-registers/BACKUP_REGISTER.md`;
- `07-registers/HUMAN_OVERRIDE_REGISTER.md`;
- incident records;
- financial ledger;
- project budgets;
- tool and subscription register;
- previous weekly review.

Only authoritative or appropriately verified sources should be used.

---

# 7. Freshness Review

Before evaluating performance, identify:

- stale project statuses;
- unverified financial figures;
- outdated blockers;
- expired assumptions;
- old Agent metrics;
- backups not recently verified;
- decisions awaiting review;
- tasks that have not been updated.

Stale information should be marked clearly.

The review must not create confident conclusions from outdated records.

---

# 8. Weekly Review Workflow

```text
Collect current evidence
→ Check freshness
→ Review critical alerts
→ Review financial health
→ Review active projects
→ Review tasks and blockers
→ Review decisions and assumptions
→ Review risks and incidents
→ Review Agents and Skills
→ Review backups and security
→ Review monetization and value
→ Review Owner workload
→ Identify lessons
→ Rank next-week priorities
→ Record decisions and actions
```

---

# 9. Weekly Executive Summary

The review should begin with a concise executive summary.

Recommended format:

## Overall Status

- Healthy;
- Stable;
- At Risk;
- Critical;
- Insufficient Evidence.

## Most Important Progress

What created the most meaningful value?

## Most Important Problem

What creates the greatest risk or delay?

## Primary Recommendation

What should Amo OS do next week?

## Owner Decision Required

What genuinely requires Amo’s authority?

---

# 10. Portfolio Health Review

For each active project, evaluate:

- current stage;
- strategic value;
- progress;
- financial value;
- risk;
- blockers;
- owner attention required;
- next milestone;
- recommended status.

Possible recommendations:

- Accelerate;
- Continue;
- Simplify;
- Restrict;
- Pause;
- Merge;
- Recover;
- Deploy;
- Validate;
- Close.

---

# 11. Project Health Status

Each active project should receive one status.

## Green — Healthy

- important work is progressing;
- blockers are controlled;
- spending is acceptable;
- next milestone is clear.

## Yellow — At Risk

- progress exists, but meaningful concerns require action;
- blockers, scope, cost, quality, or ownership may threaten delivery.

## Red — Critical

- major milestone is failing;
- financial, security, data, or ownership risk is severe;
- immediate intervention is required.

## Grey — Paused or Insufficient Evidence

- project is intentionally inactive;
- or current evidence is insufficient for evaluation.

---

# 12. Project Review Questions

For each active project, ask:

1. Did the project materially advance?
2. What milestone moved?
3. What remains blocked?
4. Did scope grow?
5. Did costs increase?
6. Did risk increase or decrease?
7. Is the first deployment scope still realistic?
8. Is the value or revenue route clearer?
9. Is the repository and data owner-controlled?
10. What is the strongest next action?

---

# 13. Progress Versus Activity

The weekly review must distinguish:

## Activity

- messages;
- meetings;
- drafts;
- task creation;
- visual changes;
- research;
- discussion.

## Progress

- completed milestone;
- verified feature;
- resolved blocker;
- reconciled financial records;
- validated assumption;
- deployed system;
- acquired user;
- generated revenue;
- reduced risk;
- verified backup.

Activity without milestone movement should trigger a warning.

---

# 14. Financial Review

Review:

- available cash;
- protected capital;
- restricted funds;
- pending funds;
- debts;
- income;
- expenses;
- project spending;
- subscription costs;
- emergency spending;
- forecast changes;
- financial discrepancies.

Every exact figure should come from a current financial source of truth.

---

# 15. Capital Protection Review

Ask:

- Was protected capital used?
- Was any spending unauthorized?
- Are pending funds being treated as available?
- Did a project exceed its test budget?
- Are debts being managed according to priority?
- Did operational risk increase?
- Is liquidity sufficient for the near-term plan?

Any serious capital risk should be escalated.

---

# 16. Project Budget Review

For each project, compare:

- approved budget;
- actual spending;
- committed spending;
- expected remaining cost;
- value produced;
- financial risk;
- continuation recommendation.

Possible outcomes:

- Within Budget;
- Approaching Limit;
- Over Budget;
- Budget Increase Recommended;
- Spending Pause Recommended;
- Insufficient Evidence.

---

# 17. Tool and Subscription Review

Review:

- tools currently used;
- weekly or monthly cost;
- actual usage;
- value produced;
- duplication;
- free alternatives;
- cancellation opportunities;
- renewal dates;
- provider dependence.

A tool should not remain active merely because it was previously purchased.

---

# 18. Task Performance Review

Review:

- completed tasks;
- review-ready tasks;
- blocked tasks;
- stale tasks;
- carryover count;
- cancelled tasks;
- tasks without owners;
- tasks without evidence;
- tasks unrelated to active milestones.

Task volume alone is not a positive result.

---

# 19. Blocked Task Review

For every significant blocked task, identify:

- blocker;
- blocker age;
- responsible resolver;
- attempted solutions;
- impact;
- escalation status;
- next review trigger.

Recommended actions:

- Resolve;
- Escalate;
- Reassign;
- Reduce Scope;
- Defer;
- Cancel;
- Replace Tool;
- Request Owner Decision.

---

# 20. Carryover Review

A task repeatedly carried into new weeks should be reviewed.

Ask:

- Is it too large?
- Is the owner suitable?
- Is the priority genuine?
- Is the dependency unresolved?
- Is the completion condition unclear?
- Should it be split?
- Should it be cancelled?

Repeated carryover without analysis is not acceptable.

---

# 21. Owner Action Queue Review

Review all items requiring Amo.

Classify them as:

- Approve now;
- Reject;
- Delegate;
- Request evidence;
- Defer;
- No longer required.

The Owner Action Queue should remain short.

A growing queue may indicate that Agents or managers have insufficient authority or are escalating unnecessary decisions.

---

# 22. Decision Review

Review:

- decisions made;
- decisions awaiting approval;
- provisional decisions;
- decisions approaching review date;
- decisions whose assumptions changed;
- conflicting decisions.

Each material decision should remain recorded in the Decision Log.

---

# 23. Assumption Review

For each important assumption, determine:

- still valid;
- validated;
- disproven;
- expired;
- requires testing;
- should become a risk;
- should become a decision.

High-impact unverified assumptions should not remain open indefinitely.

---

# 24. Risk Review

Review:

- new risks;
- increased risks;
- reduced risks;
- risks without owners;
- expired mitigations;
- triggered risks;
- incidents connected to known risks.

Each important risk should have:

- probability;
- impact;
- severity;
- owner;
- mitigation;
- trigger;
- review date.

---

# 25. Incident Review

For incidents occurring during the week, review:

- cause;
- impact;
- containment;
- recovery;
- remaining risk;
- communication;
- lessons;
- policy or Skill changes;
- closure status.

Incidents should not be closed merely because visible symptoms stopped.

---

# 26. Security Review

Review where applicable:

- suspicious access;
- exposed credentials;
- permission changes;
- new integrations;
- expired access;
- production vulnerabilities;
- secrets in repositories;
- security alerts;
- unresolved findings;
- override readiness.

Critical issues should interrupt ordinary planning.

---

# 27. Backup and Recovery Review

Review:

- Tier 0 backup status;
- failed backups;
- unverified backups;
- missing project archives;
- restore tests;
- owner access;
- repository mirrors;
- database exports;
- recovery-guide freshness.

Before the verified development-environment setup, this section should track readiness rather than claim actual backup completion.

---

# 28. Agent Performance Review

For each active or experimental Agent, review:

- mission relevance;
- tasks completed;
- success rate;
- failures;
- cost;
- value created;
- questions asked unnecessarily;
- duplicated work;
- escalation quality;
- tool suitability;
- review date.

Possible decisions:

- Keep;
- Improve;
- Expand;
- Restrict;
- Reduce Scope;
- Replace Tools;
- Compare;
- Pause;
- Remove.

---

# 29. Agent Creation Review

The weekly review should identify:

- repeated needs without an Agent;
- responsibilities requiring coordination;
- expensive manual work;
- risk requiring independent oversight;
- temporary opportunities suitable for experimental Agents.

It should also prevent unnecessary Agent creation when a Skill, script, or workflow is sufficient.

---

# 30. Skill Performance Review

For each active or experimental Skill, review:

- usage count;
- success rate;
- output quality;
- time saved;
- failures;
- missing inputs;
- tool problems;
- compatibility;
- duplication;
- update needs.

Possible decisions:

- Keep;
- Improve;
- Expand;
- Split;
- Merge;
- Replace;
- Deprecate;
- Retire.

---

# 31. Skill Creation Review

Identify tasks that:

- repeated;
- succeeded repeatedly;
- failed repeatedly;
- required the same explanation;
- required a checklist;
- produced inconsistent output.

These are candidates for:

- new Skills;
- improved Skills;
- automation;
- templates.

---

# 32. Quality Review

Review:

- failed completion gates;
- repeated rework;
- owner dissatisfaction;
- weak outputs;
- false completion claims;
- missing documentation;
- mobile problems;
- financial errors;
- design inconsistencies.

Quality issues should become:

- tasks;
- lessons;
- tests;
- Skill updates;
- policy changes.

---

# 33. Monetization Review

For commercial projects, review:

- target customer clarity;
- offer;
- pricing;
- acquisition path;
- leads;
- users;
- customer feedback;
- conversion;
- revenue;
- operating cost;
- next validation step.

Projects should not remain indefinitely in development without a path to real-world validation.

---

# 34. Internal Value Review

For internal systems such as Atlas and Amo OS, review:

- time saved;
- errors reduced;
- owner workload reduced;
- cost avoided;
- operational visibility;
- risk reduced;
- reusable capability created.

Internal value should be measured even before external revenue.

---

# 35. Owner Workload Review

Ask:

- What did Amo personally have to do?
- Which actions genuinely required Owner authority?
- What could have been delegated?
- What was repeatedly explained?
- What caused unnecessary cognitive load?
- What should be automated or templated?
- Is the current portfolio sustainable?

The system should reduce Owner workload over time.

---

# 36. Communication Review

Review:

- unnecessary notifications;
- missing alerts;
- repeated questions;
- unclear assignments;
- unsupported confidence;
- customer issues;
- delayed escalation;
- incomplete handoffs.

Communication should become clearer and less noisy each week.

---

# 37. Documentation Review

Check whether important changes were promoted into:

- project definitions;
- current-state files;
- decision logs;
- registries;
- business rules;
- recovery guides;
- lessons learned.

Work trapped only in chat should be identified for promotion.

---

# 38. Source-of-Truth Review

Ask:

- Are official sources clear?
- Do conflicting documents exist?
- Is status current?
- Are old prompts still being used?
- Is important information stored only on one device?
- Are reports consistent with underlying data?
- Are project files versioned?

Conflicts should create corrective tasks.

---

# 39. Lessons Learned Review

Review:

- new failures;
- repeated dissatisfaction;
- successful new methods;
- prevented risks;
- repeated manual work.

For each meaningful lesson, determine whether to update:

- policy;
- Agent;
- Skill;
- template;
- test;
- architecture;
- training;
- documentation.

---

# 40. Stop, Simplify, or Merge Review

Every week, consider whether anything should be:

- stopped;
- simplified;
- merged;
- deferred;
- reduced in scope;
- removed from active work.

This prevents the organization from accumulating permanent complexity.

---

# 41. Next-Week Priority Selection

Select:

- one primary organizational priority;
- up to two secondary priorities;
- project-specific milestones;
- Owner decisions;
- major risks to watch.

The next week should not begin with an unlimited priority list.

---

# 42. Priority Recommendation Format

For each selected priority:

## Priority

What should receive attention?

## Reason

Why now?

## Expected Result

What should change by the next review?

## Owner

Who is responsible?

## Completion Evidence

How will progress be proven?

## Main Risk

What may prevent success?

---

# 43. Weekly Objective Standard

A weekly objective should be:

- specific;
- measurable;
- connected to a milestone;
- realistic;
- valuable.

Weak:

> Continue Amo OS.

Strong:

> Complete the operating protocols and produce the first approved templates for project, task, and weekly review management.

---

# 44. Weekly Review Output

The review should produce:

1. Executive Summary;
2. Portfolio Status;
3. Financial Status;
4. Project Health Table;
5. Critical Blockers;
6. Risks and Incidents;
7. Agent and Skill Decisions;
8. Owner Action Queue;
9. Lessons and Required Improvements;
10. Next-Week Priorities.

---

# 45. Weekly Review Template

```text
AMO OS — WEEKLY REVIEW

Review period:
Prepared by:
Status:

1. Executive summary
Overall health:
Most important progress:
Most important problem:
Primary recommendation:

2. Financial status
Available:
Protected:
Restricted or pending:
Debt:
Weekly spending:
Warnings:

3. Project health
Project:
Status:
Progress:
Blocker:
Risk:
Next milestone:
Recommendation:

4. Task health
Completed:
Blocked:
Stale:
Carryover:
Missing evidence:

5. Decisions and assumptions
Decisions required:
Decisions reviewed:
Assumptions validated:
Assumptions requiring action:

6. Risks and incidents
New:
Increased:
Resolved:
Critical:

7. Agents and Skills
Keep:
Improve:
Create:
Pause or remove:

8. Backups and security
Backup status:
Restore status:
Access warnings:
Security findings:

9. Monetization and value
Revenue:
Leads or users:
Cost avoided:
Validation result:

10. Owner action queue
- ...

11. Lessons learned
- ...

12. Next-week priorities
Primary:
Secondary:
Defer:

Done by next review when:
- ...
```

---

# 46. Weekly Review Record

Each completed review should receive:

- review ID;
- review period;
- date;
- participants;
- status;
- decisions;
- assigned actions;
- next review point.

Recommended ID:

```text
WKR-2026-001
```

The official review should be stored in the operating records.

---

# 47. Weekly Review Statuses

## Completed

All required sections were reviewed and decisions were recorded.

## Completed with Gaps

Review occurred, but some evidence was unavailable.

## Delayed

Review was postponed for a documented reason.

## Skipped

Review did not occur.

Repeatedly skipped reviews should create a governance warning.

---

# 48. Weekly Review Time Control

The review should be as detailed as necessary but not become a full-day administrative process.

Use:

- executive summary first;
- exception-based reporting;
- linked evidence;
- deeper investigation only where risks or failures justify it.

The goal is better decisions, not more reporting.

---

# 49. Review Independence

High-risk areas should receive independent evidence or review.

Examples:

- finance;
- security;
- production deployment;
- customer-data handling;
- Agent performance involving sensitive authority.

The component being reviewed should not be the only source of its performance report.

---

# 50. Weekly Review Failure Conditions

The weekly review has failed when:

- project status remains unclear;
- financial risk is not reviewed;
- blocked work remains hidden;
- activities are mistaken for progress;
- priorities remain unlimited;
- Agent failure is ignored;
- stale data are treated as current;
- decisions are not recorded;
- the next week has no clear objective;
- repeated problems do not create system changes.

---

# 51. Future Weekly Review Agent

A future Weekly Review Agent may:

- collect project statuses;
- identify stale records;
- calculate task metrics;
- detect financial and operational warnings;
- summarize risks;
- evaluate Agent and Skill performance;
- prepare priority recommendations;
- draft the weekly review.

It may not:

- approve its own performance;
- change budgets;
- hide dissent;
- silently alter project priorities;
- declare uncertain information verified;
- remove Owner authority.

---

# 52. Weekly Review Skill

A shared Skill should eventually be created:

`run-weekly-operating-review`

It should:

1. collect authoritative inputs;
2. check freshness;
3. evaluate portfolio health;
4. review finances;
5. review project progress;
6. review tasks and blockers;
7. review decisions, risks, and assumptions;
8. review Agents and Skills;
9. review backups and security;
10. evaluate monetization and internal value;
11. produce recommendations;
12. update approved sources of truth.

---

# 53. Current Foundation Review Example

```text
Overall status:
Healthy foundation progress, but technical implementation has not begun.

Most important progress:
Amo OS now has governance for projects, Agents, Skills, data, memory, communication, emergencies, daily operations, and tasks.

Most important risk:
The documents still exist primarily within conversation history and have not yet been packaged into owner-controlled files.

Primary recommendation:
Complete the remaining operating protocols, then package all approved documents as Amo OS Foundation v1 before beginning more advanced Agent design.

Owner decision required:
None for the next document-building stage.

Next-week primary objective:
Complete operating protocols and begin the central registries.
```

---

# 54. Final Weekly Review Rule

Amo OS should never allow an entire week of activity to pass without determining whether the organization moved toward deployment, value, safety, and independence.

The final principle is:

> Review the truth, challenge drift, protect resources, learn from failure, and begin the next week with fewer priorities and stronger direction.