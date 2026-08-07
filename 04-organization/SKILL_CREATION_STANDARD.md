# AMO OS — SKILL CREATION STANDARD

Version: 0.1  
Owner: Amo  
Authority: Foundational Skill Governance Policy  
Primary Language: English

## 1. Purpose

This document defines when, why, and how Amo OS may create, test, maintain, share, replace, and retire Skills.

It applies to:

- Codex Skills;
- ChatGPT Skills;
- project-specific Skills;
- shared organizational Skills;
- review Skills;
- translation Skills;
- research Skills;
- security Skills;
- financial Skills;
- design Skills;
- operational Skills;
- documentation Skills.

The purpose is to turn repeated successful work into reliable, reusable organizational capability.

A Skill should reduce the need to explain the same task repeatedly.

---

# 2. Definition of a Skill

A Skill is a structured, reusable procedure for completing a specific type of task.

A Skill should normally contain:

- a clear trigger;
- a defined purpose;
- required inputs;
- ordered steps;
- tools or references;
- output requirements;
- validation checks;
- failure behavior;
- escalation rules;
- examples.

A Skill is not merely:

- a vague prompt;
- a role;
- a general personality;
- an entire department;
- a one-time instruction;
- an uncontrolled collection of notes.

---

# 3. Skill Versus Agent

## Use a Skill When

The task:

- repeats;
- follows a recognizable procedure;
- has a clear beginning and end;
- produces a predictable type of output;
- can be validated;
- does not need continuous independent ownership;
- does not require broad authority.

Examples:

- audit a financial calculation;
- review a mobile interface;
- prepare a repository handoff;
- translate UI copy;
- verify a deployment;
- create a customer onboarding guide;
- inspect a Supabase migration;
- humanize marketing text;
- produce a project-status report.

## Use an Agent When

The responsibility:

- continues over time;
- requires independent strategy;
- manages multiple Skills;
- chooses among several methods;
- monitors changing conditions;
- coordinates several systems;
- owns an ongoing result.

Example:

A `financial-audit` Skill may verify calculations.

A Finance Agent decides:

- when an audit is necessary;
- which accounts to review;
- what risk is serious;
- what should be escalated;
- whether the project remains financially healthy.

---

# 4. Skill Creation Conditions

A new Skill may be created when one or more of the following conditions exist.

## Repeated Task

The same task has appeared more than once or is expected to repeat.

## Repeated Failure

A task repeatedly produces:

- missing steps;
- inconsistent quality;
- errors;
- forgotten requirements;
- wasted time;
- financial risk;
- security problems.

## Knowledge Preservation

Important knowledge currently exists only:

- in one person’s memory;
- in one conversation;
- inside one project;
- inside an undocumented workflow.

## Standardization Need

Several Agents, projects, or people need to perform the same task consistently.

## Tool-Cost Reduction

A Skill could reduce the need for:

- paid software;
- repeated consultant work;
- manual labor;
- unnecessary subscriptions;
- duplicated tools.

## Capability Gap

Existing Skills, tools, or workflows cannot complete the task properly.

## Quality Improvement

A clear procedure could significantly improve:

- design;
- security;
- accuracy;
- speed;
- usability;
- humanization;
- documentation;
- profitability.

---

# 5. Immediate Skill Creation Authority

The Chief Agent, Project Manager, Internal Auditor, or authorized specialist may propose and create a temporary Skill when:

- an active project needs it;
- the expected value is clear;
- the task is repeatable or likely to repeat;
- the Skill can be tested safely;
- creation cost is controlled;
- it does not bypass approval rules.

A temporary Skill may be created before repeated need is fully proven when the expected value is high and the test is inexpensive.

Temporary creation does not automatically grant permanent status.

---

# 6. Shared Versus Project-Specific Skills

## Shared Organizational Skill

Used across several projects.

Examples:

- translation and localization;
- security review;
- decision scoring;
- repository audit;
- project handoff;
- humanized copywriting;
- backup verification;
- completion review.

Shared Skills should avoid project-specific assumptions unless they are loaded from project files.

## Project-Specific Skill

Built for one project’s business rules, architecture, users, or workflow.

Examples:

- Atlas financial reconciliation;
- Tarane tattoo design review;
- Morteza Carwash receipt generation;
- Alireza Universe profile-page audit.

A project-specific Skill may later become shared if its logic proves reusable.

---

# 7. Skill Specification Requirement

Every permanent Skill must have a written specification.

The specification should include:

- Skill name;
- Skill ID;
- version;
- classification;
- owner;
- supervising role;
- purpose;
- trigger;
- supported projects;
- required inputs;
- required context;
- ordered procedure;
- required tools;
- optional tools;
- output format;
- validation;
- failure conditions;
- escalation;
- examples;
- limitations;
- review date;
- retirement conditions.

Temporary Skills may use a reduced specification, but must still define purpose, trigger, steps, output, test, and expiration.

---

# 8. Skill Naming Standard

Skill names should be:

- short;
- descriptive;
- action-oriented;
- easy to search;
- consistent.

Preferred format:

```text
verb-object
```

Examples:

```text
audit-financial-logic
review-mobile-ui
prepare-project-handoff
verify-backup-package
humanize-marketing-copy
inspect-supabase-migration
create-beginner-guide
validate-deployment
```

Avoid vague names such as:

```text
helper
assistant-skill
business-tool
general-review
do-everything
```

---

# 9. Skill Mission Standard

A Skill must have one primary responsibility.

Weak mission:

> Improve the project.

Strong mission:

> Review a role-based web application on mobile and desktop, identify usability and layout failures, and produce a prioritized correction report with screenshots or reproducible evidence where available.

A Skill may contain several steps, but they must all support the same outcome.

---

# 10. Trigger Standard

Every Skill must define when it should be used.

Possible triggers include:

- a database migration is created;
- a financial formula changes;
- a project reaches deployment preparation;
- a public-facing text is drafted;
- an interface is ready for review;
- a repository must move to another computer;
- an Agent fails a quality check;
- a project enters final delivery;
- translation is required;
- a backup package is created.

## Trigger Requirements

A trigger should be:

- specific;
- detectable;
- connected to a real workflow;
- narrow enough to avoid unnecessary execution.

Skills should not run constantly without reason.

---

# 11. Required Inputs

Each Skill must declare what it needs.

Possible inputs:

- repository path;
- project specification;
- files;
- screenshots;
- database schema;
- user roles;
- financial formulas;
- draft text;
- design references;
- deployment URL;
- test account;
- expected output;
- project rules.

The Skill must not silently invent missing critical inputs.

When safe, it should proceed using clearly stated assumptions.

When an assumption could create major error, it must escalate.

---

# 12. Context Loading

Before execution, the Skill should load only the context relevant to the task.

Possible sources:

- project definition;
- business rules;
- quality standard;
- repository instructions;
- decision log;
- current state;
- role permissions;
- design system;
- security policy;
- financial policy.

## Context-Minimization Rule

A Skill should not load the entire organizational knowledge base when only a few files are relevant.

This reduces:

- confusion;
- cost;
- conflicting instructions;
- privacy exposure;
- outdated-context risk.

---

# 13. Procedure Standard

A Skill must provide a clear ordered workflow.

A good procedure should define:

1. What to inspect;
2. What to compare;
3. What actions to perform;
4. What not to change;
5. What evidence to collect;
6. How to validate;
7. What output to create;
8. When to stop or escalate.

The procedure should be detailed enough that another compatible Agent or tool could perform it consistently.

---

# 14. Tool Policy

Each Skill must define:

- required tools;
- optional tools;
- approved alternatives;
- prohibited tools;
- access level;
- fallback behavior.

## Tool Selection Preference

Use, in order:

1. existing free tools;
2. open-source tools;
3. already available connected tools;
4. internal scripts;
5. paid tools when justified.

## Tool Failure

When a required tool fails, the Skill should:

1. identify the failure;
2. try an approved fallback;
3. preserve partial work;
4. report missing capability;
5. avoid claiming completion.

---

# 15. Output Standard

Every Skill must define exactly what it returns.

Possible outputs include:

- a report;
- corrected code;
- a patch;
- a document;
- a checklist;
- a score;
- a generated file;
- a deployment result;
- a test report;
- a risk record;
- a recommendation.

## Required Output Qualities

The output should be:

- usable;
- structured;
- complete for the Skill’s scope;
- evidence-based;
- easy to inspect;
- compatible with the next workflow.

A Skill should not return vague advice when a concrete artifact can be produced.

---

# 16. Validation Standard

Every Skill must define how success is verified.

Validation may include:

- tests;
- build commands;
- visual comparison;
- formula reconciliation;
- acceptance criteria;
- security checks;
- human review;
- file existence;
- deployment status;
- data integrity;
- output comparison.

## Completion Rule

A Skill must not report success when required validation has not passed.

Possible final statuses:

- Passed;
- Passed with warnings;
- Failed;
- Blocked;
- Needs approval;
- Incomplete due to missing input.

---

# 17. Evidence Requirement

Where practical, Skills should provide evidence such as:

- commands run;
- test results;
- before-and-after examples;
- changed files;
- screenshots;
- calculated values;
- source references;
- validation logs;
- remaining warnings.

The organization should prefer evidence over promises.

---

# 18. Failure Behavior

Every Skill must define what happens when it cannot complete the task.

The Skill should:

- preserve completed work;
- state exactly what failed;
- identify the likely cause;
- list attempted alternatives;
- explain risk;
- identify required input or authority;
- recommend the next action.

It must not:

- hide failure;
- invent success;
- silently skip important steps;
- perform unsafe workarounds.

---

# 19. Escalation Rules

A Skill should escalate when:

- required information is missing;
- authority is insufficient;
- cost would exceed limits;
- security risk is detected;
- financial risk is detected;
- project rules conflict;
- destructive action is required;
- confidence is too low;
- another specialist is needed;
- the Skill repeatedly fails.

Escalation path:

```text
Skill
→ Supervising Agent
→ Project Manager
→ Chief Agent
→ Owner
```

---

# 20. Skill Safety Boundaries

No Skill may independently:

- transfer money;
- place real-money bets;
- expose confidential information;
- permanently delete critical data;
- publish sensitive content;
- alter protected financial history;
- bypass authentication;
- increase its own permissions;
- disable audit logging.

A Skill may prepare restricted actions for authorized review.

---

# 21. Skill Testing Standard

Before permanent activation, a Skill should be tested on:

- one normal example;
- one difficult example;
- one failure case;
- one missing-input case;
- one edge case relevant to its mission.

## Test Questions

- Did the trigger work correctly?
- Were the inputs understood?
- Were all mandatory steps followed?
- Was the output useful?
- Was validation performed?
- Did failure behavior work?
- Did it stay within authority?
- Did it create unnecessary work?
- Can another compatible Agent use it?

---

# 22. Seven-Day Review

New Skills should normally receive an initial review within seven days of active usage.

The review should assess:

- number of uses;
- success rate;
- output quality;
- time saved;
- cost saved;
- errors prevented;
- recurring failures;
- project compatibility;
- maintenance burden;
- duplication;
- user or Agent feedback.

Possible decisions:

- Keep;
- Improve;
- Expand;
- Restrict;
- Merge;
- Replace;
- Deprecate;
- Remove.

---

# 23. Skill Improvement Path

When a Skill underperforms:

## Stage 1 — Diagnose

Determine whether the problem is:

- weak trigger;
- unclear purpose;
- missing context;
- incorrect steps;
- poor tool;
- weak validation;
- bad output format;
- outdated project assumptions;
- excessive scope.

## Stage 2 — Improve Instructions

Update:

- trigger;
- required inputs;
- ordered steps;
- examples;
- output;
- validation;
- failure behavior.

## Stage 3 — Improve Tools

Compare:

- alternative tools;
- internal scripts;
- related Skills;
- free and paid options;
- tool access levels.

## Stage 4 — Narrow or Split

If the Skill is too broad:

- reduce scope;
- divide it into smaller Skills;
- move decision-making into an Agent;
- move deterministic steps into scripts.

## Stage 5 — Compare

Test the revised Skill against:

- previous version;
- another Skill;
- manual expert workflow;
- alternative tool path.

## Stage 6 — Replace or Remove

If repeated failures continue:

- replace;
- merge;
- deprecate;
- remove.

---

# 24. Skill Versioning

Every maintained Skill must have a version.

Recommended format:

```text
MAJOR.MINOR.PATCH
```

Example:

```text
1.2.0
```

## Version Meaning

### Major

Breaking change to:

- trigger;
- output;
- workflow;
- compatibility;
- authority.

### Minor

New capability added without breaking normal use.

### Patch

Bug fix, wording improvement, or small validation update.

Every version change should record:

- what changed;
- why;
- affected projects;
- migration requirements;
- test results.

---

# 25. Skill Registry

Every active Skill must appear in `07-registers/SKILL_REGISTRY.md`.

Required fields:

- Skill ID;
- name;
- version;
- classification;
- purpose;
- owner;
- supervising Agent;
- supported projects;
- status;
- triggers;
- required tools;
- cost status;
- activation date;
- last review;
- success rate;
- known limitations;
- next review;
- retirement condition.

Possible statuses:

- Proposed;
- Experimental;
- Active;
- Restricted;
- Improving;
- Deprecated;
- Replaced;
- Retired.

---

# 26. Shared Skill Reuse

Before creating a new Skill, the system must search for:

- an existing shared Skill;
- a related project Skill;
- an available script;
- a current Codex workflow;
- a tool that already solves the task.

If an existing Skill covers most of the need, prefer:

- configuration;
- extension;
- project adapter;
- minor version update;

instead of duplication.

---

# 27. Project Adapters

A shared Skill may use project-specific adapter files.

Example:

```text
review-financial-logic/
├── SKILL.md
├── shared-rules.md
└── adapters/
    ├── atlas.md
    ├── carwash.md
    └── generic-commerce.md
```

This allows common logic to remain shared while project rules stay separate.

---

# 28. Skill Composition

Complex tasks may use several Skills in sequence.

Example:

```text
feature-delivery-agent
→ load-project-context
→ create-feature-spec
→ implement-with-codex
→ run-security-review
→ run-mobile-ui-review
→ verify-completion
→ prepare-delivery-package
```

The supervising Agent is responsible for:

- choosing the Skills;
- ordering them;
- handling conflicts;
- checking the final result.

A Skill should not silently become an entire Agent through uncontrolled growth.

---

# 29. Cost Reduction Function

Amo OS should actively look for opportunities to replace repeated paid work with reusable Skills.

Candidates may include:

- report generation;
- document formatting;
- translation;
- quality review;
- deployment checks;
- data cleanup;
- customer onboarding;
- content humanization;
- design review;
- accounting reconciliation.

Before replacing a paid tool, the system must compare:

- current cost;
- internal build cost;
- maintenance;
- reliability;
- security;
- missing capabilities;
- switching risk.

The organization should reduce cost without creating a weaker or dangerous replacement.

---

# 30. Documentation Requirement

Every Skill must include enough documentation for:

- another Agent to invoke it;
- a human to understand it;
- a maintainer to update it;
- a reviewer to test it;
- the organization to retire it safely.

Documentation should include examples of:

- correct usage;
- incorrect usage;
- expected output;
- known limitations;
- escalation.

---

# 31. Localization Standard

The primary technical language of Skills is English.

When Persian support is required:

- preserve meaning;
- use natural language;
- maintain terminology;
- support right-to-left interfaces;
- avoid mechanical translation;
- preserve commands, file names, and code accurately.

A shared localization Skill should manage this capability.

---

# 32. Skill Retirement

A Skill may be retired when:

- it is no longer used;
- a stronger Skill replaces it;
- the related tool is removed;
- project architecture changes;
- it creates repeated errors;
- maintenance exceeds value;
- it duplicates another capability;
- its purpose no longer exists.

Retirement must preserve:

- final version;
- usage history;
- lessons learned;
- replacement reference;
- migration instructions where needed.

---

# 33. Skill Creation Workflow

```text
Repeated need or capability gap detected
→ Existing Skill and tool search
→ Skill justification
→ Temporary specification
→ Build or draft
→ Test cases
→ Experimental use
→ Evidence collection
→ Seven-day review
→ Keep / Improve / Merge / Replace / Retire
```

---

# 34. Skill Proposal Format

Every proposed Skill should include:

## Proposed Skill

Name and classification.

## Trigger

When should it run?

## Problem

What repeated need or failure does it solve?

## Why Existing Capabilities Are Insufficient

Why can this not be handled by a current Skill, Agent, tool, or workflow?

## Procedure

What main steps will it perform?

## Inputs

What information does it require?

## Output

What will it produce?

## Tools

What access does it need?

## Expected Value

Time saved, cost reduced, risk prevented, quality improved, or revenue supported.

## Validation

How will success be proven?

## Test Cases

What examples will be used?

## Review Date

When will it be evaluated?

## Retirement Condition

When should it be replaced or removed?

---

# 35. Core Skill Principle

Amo OS should convert repeated success into reusable Skills and repeated failure into improved Skills.

The organization should not rely on remembering the same instructions manually.

The correct question is not:

> “Can we write a prompt for this?”

The correct questions are:

> “Is this a repeatable organizational capability?”

> “Can it be defined, tested, validated, and reused?”

> “Will it reduce cost, risk, time, or inconsistency?”

> “Can it remain understandable and replaceable?”