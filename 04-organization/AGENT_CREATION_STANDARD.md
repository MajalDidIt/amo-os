# AMO OS — AGENT CREATION STANDARD

Version: 0.1  
Owner: Amo  
Authority: Foundational Agent Governance Policy  
Primary Language: English

## 1. Purpose

This document defines when, why, and how Amo OS may create an Agent.

It applies to:

- permanent organizational Agents;
- project-specific Agents;
- temporary Agents;
- experimental Agents;
- review Agents;
- automation Agents;
- customer-facing Agents;
- backend operational Agents;
- management Agents.

The purpose of this standard is to ensure that Agents create real capability rather than unnecessary complexity, cost, dependency, or duplicated work.

---

# 2. Definition of an Agent

An Agent is a goal-directed organizational component capable of:

- receiving an objective;
- examining relevant context;
- making limited decisions;
- choosing among available Skills or tools;
- performing multiple connected steps;
- evaluating results;
- reporting evidence;
- escalating when necessary.

An Agent is not merely:

- a prompt;
- a checklist;
- one repeated action;
- a single script;
- a static document;
- a basic automation trigger.

Those simpler needs should normally be handled by a Skill, workflow, script, template, or ordinary instruction.

---

# 3. Agent Versus Skill

## Use a Skill When

The work:

- follows a repeatable procedure;
- has a clear trigger;
- requires limited independent judgment;
- produces a predictable output;
- can be completed through ordered steps;
- does not need to manage several other capabilities.

Examples:

- review a Supabase migration;
- translate English UI text into natural Persian;
- test mobile responsiveness;
- prepare a project-status report;
- audit an Excel export;
- verify a backup package.

## Use an Agent When

The work:

- requires repeated independent reasoning;
- involves several possible strategies;
- requires choosing tools or Skills;
- changes according to evidence;
- includes ongoing monitoring or coordination;
- requires escalation decisions;
- manages a complete responsibility;
- needs to work across several tasks or systems;
- has measurable long-term performance.

Examples:

- manage a project;
- control project profitability;
- evaluate market opportunities;
- supervise several Skills;
- coordinate customer acquisition;
- review organizational performance;
- manage autonomous project operations.

## Use Codex When

The primary work involves:

- repository inspection;
- software implementation;
- code changes;
- testing;
- debugging;
- migrations;
- pull requests;
- deployment preparation;
- technical documentation.

Codex may act as the engineering execution environment under an Agent’s direction.

## Use a Workflow or Script When

The work is:

- deterministic;
- repetitive;
- low judgment;
- easily tested;
- better solved through automation than reasoning.

---

# 4. Agent Creation Conditions

A new Agent may be created when at least one of the following conditions is met.

## Repeated Need

The same valuable responsibility appears repeatedly and existing components cannot handle it efficiently.

This is the normal justification for a permanent Agent.

## Strong Immediate Opportunity

The Chief Agent identifies a credible opportunity where creating an Agent could materially improve:

- output;
- speed;
- revenue;
- cost;
- automation;
- security;
- quality;
- organizational capability.

The opportunity should normally have at least a reasonable likelihood of producing meaningful value.

## Important Capability Gap

The organization lacks a required function and the gap is causing:

- project delay;
- repeated mistakes;
- financial loss;
- security exposure;
- owner overload;
- low-quality delivery;
- missed revenue.

## Management Complexity

A responsibility now requires:

- several Skills;
- several tools;
- repeated decisions;
- several projects;
- recurring coordination;
- independent evaluation.

## Risk Separation

An independent Agent is needed to challenge or audit another component.

Examples:

- Internal Auditor;
- financial reviewer;
- security reviewer;
- independent quality reviewer.

---

# 5. Immediate Experimental Agent Authority

The Chief Agent may create a temporary experimental Agent without waiting for a repeated need when:

- a strong need or opportunity has been identified;
- the test is reversible;
- risk is controlled;
- cost is limited;
- no prohibited authority is granted;
- success can be measured;
- a review date is defined.

An experimental Agent must not automatically become permanent.

It must pass evaluation first.

---

# 6. No Fixed Agent Limit

There is no fixed maximum number of Agents per project or across Amo OS.

The organization may create as many Agents as genuinely required.

However, each additional Agent creates possible costs:

- coordination;
- duplicated work;
- conflicting decisions;
- tool expenses;
- memory complexity;
- security exposure;
- maintenance;
- review burden;
- slower execution.

Therefore, the absence of a fixed limit does not mean unlimited unjustified creation.

## Complexity Justification Rule

Before adding another Agent to a system with several active Agents, the Chief Agent should explain:

- what capability is missing;
- why existing Agents cannot handle it;
- why a Skill or workflow is insufficient;
- expected value;
- expected coordination cost;
- who supervises it;
- how duplication will be prevented;
- when it will be reviewed.

The goal is not to minimize the number of Agents.

The goal is to maintain the **smallest organization capable of producing the strongest result**.

---

# 7. Mandatory Agent Specification

Every Agent must have a written specification before permanent activation.

The specification must include:

- name;
- mission;
- classification;
- owner;
- supervising Agent;
- supported projects;
- responsibilities;
- inputs;
- outputs;
- tools;
- required Skills;
- memory rules;
- data permissions;
- authority limits;
- success metrics;
- cost model;
- review period;
- escalation conditions;
- shutdown conditions;
- replacement conditions.

Temporary Agents may use a shorter specification, but they must still define mission, authority, metrics, duration, and termination.

---

# 8. Agent Classification

Every Agent must be classified as one of the following.

## Permanent Organizational Agent

Supports the entire Amo OS organization.

Examples:

- Chief Agent;
- Internal Auditor;
- Finance Director.

## Shared Service Agent

Provides one capability across several projects.

Examples:

- localization;
- research;
- documentation;
- security.

## Project-Specific Agent

Works mainly within one project.

Examples:

- Atlas Operations Agent;
- Tarane Marketplace Manager;
- Carwash Reporting Agent.

## Temporary Agent

Created for a limited task, launch, migration, incident, or analysis.

## Experimental Agent

Created to test whether a new capability should exist.

## Review Agent

Independently evaluates the work of another Agent or system.

## Customer-Facing Agent

Interacts with customers, users, leads, or partners.

## Backend Operations Agent

Performs or coordinates internal operational work.

---

# 9. Mission Standard

Every Agent must have one primary mission.

The mission should answer:

- What organizational problem does this Agent own?
- What result is it responsible for?
- Who benefits?
- How will success be recognized?

A mission should not be so broad that the Agent becomes responsible for everything.

Weak mission:

> Help the business.

Strong mission:

> Monitor Atlas financial operations, identify unreconciled transactions, produce daily exception reports, and escalate risks before they create financial loss.

---

# 10. Tool Policy

Every Agent must receive only the tools necessary for its mission.

The specification should define:

- tools it may use freely;
- tools requiring approval;
- read-only tools;
- write-capable tools;
- unavailable tools;
- prohibited operations;
- fallback tools.

## Tool-Minimization Rule

An Agent should not receive access to a tool merely because the tool exists.

Access should be based on:

- mission need;
- data sensitivity;
- risk;
- reversibility;
- accountability.

## Tool Comparison Requirement

When an Agent underperforms, the system should compare:

- current tools;
- tools used by similar Agents;
- available free alternatives;
- paid alternatives;
- internally buildable alternatives;
- whether the real problem is instructions rather than tools.

---

# 11. Memory Policy

Every Agent must have defined memory rules.

The specification must state:

- what it should remember;
- what it may retrieve;
- what is temporary;
- what is project-specific;
- what is confidential;
- what must never be stored;
- when information should expire;
- where the source of truth exists.

An Agent’s memory must not silently replace official project documents or databases.

## Memory Principles

- exact project rules belong in project files;
- code belongs in repositories;
- financial truth belongs in approved ledgers;
- decisions belong in decision logs;
- temporary reasoning should not become permanent fact;
- sensitive credentials must not be stored in Agent memory.

---

# 12. Budget Policy

Every Agent must have a cost status, even when its budget is zero.

Possible cost categories include:

- free;
- included in existing subscription;
- usage-based;
- fixed monthly cost;
- project-funded;
- temporarily funded;
- unapproved cost.

The Chief Agent determines the Agent’s budget according to:

- project budget;
- expected value;
- risk;
- usage;
- available alternatives;
- organizational priority.

## Budget Authority

The Agent may not increase its own budget.

Budget changes must be approved according to the Approval Matrix.

## Cost Reporting

Where possible, track:

- tool cost;
- model or API cost;
- human time saved;
- maintenance time;
- infrastructure cost;
- value created;
- cost avoided.

---

# 13. Success Metrics

Every Agent must have measurable success criteria.

Metrics may include:

- revenue supported;
- cost reduced;
- time saved;
- errors prevented;
- tasks completed;
- project milestones reached;
- quality score;
- user satisfaction;
- response accuracy;
- conversion;
- security incidents prevented;
- owner workload reduced;
- successful automation rate;
- escalation quality.

Metrics must match the Agent’s real purpose.

An Agent should not be judged only by activity volume.

For example, sending more messages does not mean a customer-acquisition Agent is successful if it produces no qualified leads.

---

# 14. Review Period

Every new Agent must receive an initial evaluation during active use.

The normal first review period is:

**within seven days**

The review may happen earlier when:

- risk is high;
- cost is rising quickly;
- serious failure appears;
- the Agent completes its mission;
- enough evidence already exists.

The Agent may receive a longer evaluation period when its output requires more time, but the reason must be documented.

---

# 15. Seven-Day Evaluation

The initial review should assess:

- was the Agent actually used?
- did it solve the intended need?
- did it improve output?
- did it save time?
- did it reduce cost?
- did it prevent mistakes?
- did it create useful evidence?
- did it support revenue?
- did it create new complexity?
- did it duplicate another component?
- were its tools appropriate?
- were its instructions clear?
- was its output reliable?
- should it remain active?

## Possible Decisions

- Keep;
- Improve;
- Expand;
- Restrict;
- Reduce scope;
- Merge;
- Replace tools;
- Replace Agent;
- Pause;
- Remove.

---

# 16. Agent Improvement Path

When an Agent underperforms, use the following order.

## Stage 1 — Diagnose

Identify whether the cause is:

- unclear mission;
- weak instructions;
- missing context;
- poor data;
- unsuitable tools;
- excessive scope;
- insufficient permissions;
- bad integration;
- conflicting responsibilities;
- unrealistic metrics;
- model limitation.

## Stage 2 — Improve Instructions

Update:

- mission;
- steps;
- output format;
- required evidence;
- quality standard;
- escalation rules;
- examples;
- prohibitions.

## Stage 3 — Compare and Improve Tools

Compare the Agent’s toolset with:

- similar Agents;
- alternative plugins;
- Skills;
- scripts;
- external systems;
- internal tools.

Then repair or replace the weak tool path.

## Stage 4 — Reduce or Restructure Scope

If the Agent is responsible for too much:

- narrow the mission;
- divide responsibilities;
- move repeatable tasks into Skills;
- move coding work to Codex;
- move deterministic work into automation.

## Stage 5 — Comparative Test

Test the existing Agent against:

- another Agent;
- another strategy;
- another tool configuration;
- a simpler workflow.

Use the same success criteria.

## Stage 6 — Replace or Remove

If failure continues:

- replace the Agent;
- merge it into another role;
- pause it;
- remove it;
- preserve any useful Skills or knowledge.

---

# 17. Repeated Failure Policy

A suggested default response is:

## First Failure

- diagnose;
- improve instructions;
- retest.

## Second Failure

- supervised execution;
- compare tools;
- narrow scope;
- retest.

## Third Failure

- compare against a replacement Agent or workflow.

## Continued Failure

- replace;
- merge;
- pause;
- remove.

The Chief Agent may act sooner when failure creates:

- security risk;
- financial risk;
- privacy exposure;
- major project delay;
- reputational damage.

---

# 18. Agent Collaboration

Agents must not operate as isolated competitors.

They should share findings through defined project records and structured reports.

Every collaboration should define:

- lead Agent;
- supporting Agent;
- shared objective;
- handoff format;
- source of truth;
- conflict process;
- final decision-maker.

## Duplicate Work Prevention

Before creating or assigning work, the system should check:

- whether another Agent already owns it;
- whether a Skill already exists;
- whether the output already exists;
- whether another project solved the same problem.

---

# 19. Three-Agent Review

For high-impact criteria, up to three Agents may work independently.

They may use different:

- strategies;
- Skills;
- tools;
- sources;
- risk preferences;
- implementation approaches.

Each Agent must provide:

- conclusion;
- evidence;
- assumptions;
- confidence;
- benefits;
- risks;
- proposed next step.

After comparison:

1. disagreements are identified;
2. important claims are tested;
3. each Agent votes;
4. minority objections are preserved;
5. the result goes to the Chief Agent.

The Chief Agent makes the final operational recommendation.

---

# 20. Authority Boundaries

Every Agent must operate within the Amo OS Approval Matrix.

No Agent may independently:

- transfer or withdraw real money;
- place real-money bets;
- expose confidential data;
- permanently delete critical information;
- falsify records;
- publish sensitive public content;
- modify protected financial history;
- bypass security rules;
- increase its own authority.

An Agent may prepare such actions for owner review when permitted.

---

# 21. Security Requirements

Before activation, determine:

- what data the Agent can access;
- whether access is read-only or write-capable;
- whether customer data are involved;
- whether financial data are involved;
- whether secrets are involved;
- how actions are logged;
- how access can be revoked;
- how the Agent is stopped during an incident.

Customer-facing and financial Agents require stronger review.

---

# 22. Human Override

The owner and authorized managers must be able to:

- pause the Agent;
- revoke tools;
- revoke data access;
- reverse supported actions;
- inspect activity;
- change the mission;
- reduce the scope;
- replace the Agent;
- remove the Agent.

No Agent should become impossible to control because another system depends on it.

---

# 23. Shutdown Conditions

Every Agent must define when it should stop operating.

Common shutdown conditions include:

- mission completed;
- project closed;
- repeated failure;
- excessive cost;
- replacement available;
- serious security concern;
- low usage;
- no measurable value;
- duplicated responsibility;
- expired experiment;
- owner decision.

Shutdown must preserve:

- useful outputs;
- decisions;
- logs;
- Skills;
- reusable knowledge;
- recovery information.

---

# 24. Permanent Agent Approval

An experimental or temporary Agent may become permanent when:

- the need is recurring;
- value is demonstrated;
- performance is reliable;
- tools are appropriate;
- costs are justified;
- authority is controlled;
- documentation exists;
- supervision is clear;
- no simpler solution performs equally well.

Permanent status should be recorded in the Agent Registry.

---

# 25. Agent Registry Requirement

Every active Agent must be recorded in `07-registers/AGENT_REGISTRY.md`.

Required fields:

- Agent ID;
- name;
- classification;
- mission;
- supervising Agent;
- supported project;
- status;
- version;
- tools;
- Skills;
- data access;
- budget status;
- activation date;
- review date;
- performance;
- current decision;
- shutdown condition.

Possible statuses:

- Proposed;
- Experimental;
- Active;
- Restricted;
- Improving;
- Paused;
- Replaced;
- Retired.

---

# 26. Agent Creation Workflow

The standard creation workflow is:

```text
Need or opportunity detected
→ Existing capability check
→ Skill/workflow/Codex comparison
→ Agent justification
→ Agent specification
→ Risk and tool review
→ Budget assignment
→ Experimental activation
→ Performance tracking
→ Seven-day review
→ Keep / Improve / Restrict / Replace / Remove
```

---

# 27. Agent Creation Request Format

Every proposed Agent should be introduced with:

## Proposed Agent

Name and classification.

## Problem

What need is currently unmet?

## Why Existing Components Are Insufficient

Why can this not be handled by an existing Agent, Skill, workflow, or Codex?

## Mission

What result will the Agent own?

## Expected Value

Revenue, savings, risk reduction, quality, speed, or strategic benefit.

## Tools and Data

What access is required?

## Cost

Expected creation and operating cost.

## Success Metrics

How will performance be measured?

## Test

What is the smallest useful experiment?

## Review Date

When should the first evaluation occur?

## Shutdown Condition

When should it be removed?

---

# 28. Core Design Principle

Amo OS should not create Agents to make the organization look advanced.

It should create Agents when independent reasoning, coordination, and continuing responsibility create meaningful value.

The correct question is not:

> “Can an Agent do this?”

The correct questions are:

> “Does this responsibility need an Agent?”

> “Will the Agent create more value than complexity?”

> “Can we test that value safely?”

> “Can we remove or replace it when it stops helping?”