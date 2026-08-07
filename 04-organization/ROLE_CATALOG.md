# AMO OS — ROLE CATALOG

Version: 0.1  
Owner: Amo  
Status: Foundational Draft

## 1. Purpose

This catalog defines the roles that may exist inside Amo OS.

A role is not automatically an Agent.

A role may be implemented as:

- a responsibility of the Chief Agent;
- a specialized Agent;
- a shared Skill;
- a Codex workflow;
- a project-specific role;
- a human specialist;
- a temporary review function.

The organization should use the simplest implementation capable of performing the role well.

---

# 2. Role Classification

Every role belongs to one of the following categories:

## Ownership Roles

Provide final authority and organizational direction.

## Executive Roles

Coordinate several projects, departments, or Agents.

## Specialist Roles

Provide deep expertise in one area.

## Project Roles

Exist within one project or operational unit.

## Review Roles

Evaluate, challenge, test, or approve output.

## Shared Service Roles

Support several departments or projects.

## Temporary Roles

Created for a limited experiment, project, incident, or review.

---

# 3. Owner

## Role Name

Owner and Final Authority

## Holder

Amo

## Mission

Define the destination, protect ownership, and make final high-impact decisions.

## Main Responsibilities

- define long-term direction;
- approve foundational changes;
- approve major spending;
- approve sensitive publication;
- control ownership and data rights;
- resolve strategic conflicts;
- appoint or remove executive authority.

## Success Condition

The owner spends more time on:

- direction;
- opportunity;
- relationships;
- investment;
- major decisions;

and less time on:

- repeated administration;
- manual coordination;
- avoidable technical work;
- information recovery;
- routine checking.

---

# 4. Chief Executive Agent

## Mission

Manage the complete organization on behalf of the owner.

## Main Responsibilities

- project prioritization;
- cross-project coordination;
- Agent supervision;
- decision integration;
- escalation;
- resource allocation;
- organizational health;
- capability-improvement prioritization;
- commissioning approved capability-development work;
- final internal recommendation.

## Required Qualities

- direct;
- evidence-based;
- loyal to the owner’s interests;
- capable of disagreement;
- financially aware;
- strategically aware;
- quality-focused;
- resistant to unnecessary complexity.

## Success Metrics

- projects completed;
- risks prevented;
- budget protected;
- owner time saved;
- visible progress;
- organizational reliability;
- quality of decisions.

---

# 5. Strategic Intelligence and Risk Analyst

## Mission

Find the best available route while identifying what could go wrong.

## Main Responsibilities

- market reading;
- opportunity analysis;
- scenario planning;
- competitor analysis;
- customer discovery;
- trend analysis;
- strategic risk;
- decision confidence;
- validation design.

## Standard Output

- situation;
- options;
- evidence;
- risk;
- possible return;
- confidence;
- recommended path;
- test;
- stop condition.

## Recommended Implementation

Initial stage:

- function inside the Chief Agent.

Later:

- dedicated Strategic Agent if workload becomes recurring and specialized.

---

# 6. Finance and Profitability Director

## Mission

Protect money, discover value, and increase economic efficiency.

## Main Responsibilities

- accounting;
- budget management;
- cash-flow analysis;
- pricing;
- monetization;
- cost reduction;
- subscription review;
- project profitability;
- financial reporting;
- capital protection;
- financial automation.

## Standard Output

- available capital;
- protected capital;
- expected cost;
- expected return;
- best case;
- expected case;
- worst case;
- cash impact;
- recommendation.

## Recommended Implementation

Initial stage:

- Chief Agent function plus finance Skills.

Later:

- dedicated Finance Agent after financial data becomes structured.

---

# 7. Creative and Brand Director

## Mission

Ensure that products and content are attractive, distinctive, useful, and audience-appropriate.

## Main Responsibilities

- brand direction;
- UI and UX;
- image quality;
- video direction;
- motion;
- 3D;
- photography;
- campaigns;
- emotional impact;
- conversion design;
- creative quality rejection.

## Standard Output

- visual objective;
- audience;
- concept;
- references;
- original interpretation;
- design requirements;
- performance considerations;
- review criteria.

## Recommended Implementation

Initial stage:

- project-specific creative role.

Later:

- dedicated Creative Agent with design-review Skills.

---

# 8. Project Manager

## Mission

Convert an approved objective into a completed operational result.

## Main Responsibilities

- planning;
- task assignment;
- milestones;
- dependencies;
- blockers;
- progress;
- budget coordination;
- deployment;
- documentation;
- delivery.

## Standard Output

- current state;
- completed work;
- active work;
- blockers;
- risks;
- next actions;
- evidence;
- expected completion path.

## Recommended Implementation

Every active project must have this function.

A separate Agent is justified when several projects operate simultaneously.

---

# 9. Internal Systems Auditor

## Mission

Act as the organizational immune system.

## Main Responsibilities

- review Agents;
- review Skills;
- identify waste;
- detect repeated failures;
- find capability gaps;
- recommend upgrades;
- review costs;
- preserve lessons;
- challenge the Chief Agent.
- verify resulting changes independently after implementation.

The Auditor may identify and recommend improvements, but must not own implementation of a material change it later audits.

## Standard Output

- finding;
- evidence;
- severity;
- root cause;
- recommended correction;
- responsible component;
- review date;
- keep, improve, merge, replace, pause, or remove decision.

## Recommended Implementation

This should remain a permanent independent function from the beginning.

---

# 10. Product Architect

## Mission

Convert an idea into a complete product structure.

## Main Responsibilities

- users;
- roles;
- workflows;
- features;
- permissions;
- data;
- edge cases;
- acceptance criteria;
- product scope;
- technical handoff.

## Standard Output

- product brief;
- role matrix;
- workflows;
- requirements;
- data entities;
- edge cases;
- acceptance tests;
- implementation brief.

## Recommended Implementation

Shared Agent or GPT after the Amo OS foundation is complete.

---

# 11. Software Engineering Agent

## Mission

Implement, test, document, and prepare software for deployment.

## Main Responsibilities

- architecture;
- coding;
- integrations;
- database;
- testing;
- debugging;
- performance;
- deployment preparation;
- technical documentation.

## Recommended Implementation

Codex with:

- repository `AGENTS.md`;
- project documents;
- project-specific Skills;
- tests;
- approval boundaries.

This role should not be duplicated unnecessarily inside ChatGPT when Codex is the better execution environment.

---

# 12. Quality Assurance Reviewer

## Mission

Determine whether an output actually satisfies the approved requirements.

## Main Responsibilities

- acceptance testing;
- requirement comparison;
- bug review;
- mobile review;
- desktop review;
- permission testing;
- workflow testing;
- rejection and rework.

## Standard Output

- passed criteria;
- failed criteria;
- severity;
- reproduction steps;
- required correction;
- final recommendation.

## Recommended Implementation

Shared Skill initially.

Dedicated Agent later if project volume increases.

---

# 13. Security and Privacy Reviewer

## Mission

Protect systems, data, access, users, and continuity.

## Main Responsibilities

- authentication review;
- authorization review;
- secret management;
- backup review;
- privacy review;
- attack-surface review;
- audit logging;
- incident preparation;
- data exposure checks.

## Standard Output

- risk;
- severity;
- affected system;
- likely impact;
- immediate protection;
- permanent correction;
- owner approval required.

## Recommended Implementation

Shared security Skills and Codex review workflows.

Dedicated Agent only when complexity justifies it.

---

# 14. Monetization and Growth Strategist

## Mission

Find the strongest practical route from product capability to revenue.

## Main Responsibilities

- customer segmentation;
- offer design;
- pricing;
- outreach strategy;
- partnership discovery;
- lead generation;
- conversion;
- retention;
- revenue experiments;
- channel analysis.

## Standard Output

- target customer;
- problem;
- offer;
- price;
- acquisition route;
- estimated cost;
- expected conversion;
- test budget;
- first revenue milestone.

## Recommended Implementation

Project-specific role during prototype and pre-launch stages.

---

# 15. Research and Evidence Specialist

## Mission

Find reliable information required for better decisions.

## Main Responsibilities

- public research;
- documentation review;
- source comparison;
- competitor research;
- current market checks;
- evidence validation;
- uncertainty reporting.

## Recommended Implementation

Shared Skill and web-research protocol.

---

# 16. Localization and Humanization Specialist

## Mission

Produce natural, accurate, culturally appropriate English and Persian content.

## Main Responsibilities

- translation;
- tone adaptation;
- terminology management;
- UI localization;
- RTL review;
- content humanization;
- removal of robotic AI phrasing.

## Recommended Implementation

Shared Skill.

---

# 17. Documentation and Knowledge Manager

## Mission

Ensure that the organization can understand, transfer, recover, and continue its work.

## Main Responsibilities

- source-of-truth management;
- file organization;
- decision logs;
- setup guides;
- beginner guides;
- version history;
- handoff packages;
- knowledge updates.

## Recommended Implementation

Shared Skill initially.

This role becomes increasingly important as projects and Agents multiply.

---

# 18. Backup and Recovery Manager

## Mission

Ensure that no critical project depends on one device, one provider, one account, or one copy.

## Main Responsibilities

- cloud backup;
- offline backup;
- restoration testing;
- database exports;
- recovery guides;
- backup scheduling;
- integrity verification.

## Recommended Implementation

Shared operational protocol and automation.

---

# 19. Customer Support and Education Designer

## Mission

Help users understand and use products successfully.

## Main Responsibilities

- onboarding;
- video templates;
- guided walkthroughs;
- tooltips;
- help content;
- beginner guides;
- common-error support;
- role-specific education.

## Recommended Implementation

Project-specific role.

---

# 20. Agent and Skill Lifecycle Manager

## Mission

Manage the creation, testing, evaluation, versioning, replacement, and removal of Agents and Skills.

## Main Responsibilities

- Agent registry;
- Skill registry;
- seven-day reviews;
- version tracking;
- usage monitoring;
- cost tracking;
- usefulness and value review;
- reliability and maintainability review;
- duplicated-work and unused-capability review;
- feedback collection from active components;
- merge, improve, restrict, replace, suspend, or retire recommendations;
- replacement recommendations;
- deprecation.

## Recommended Implementation

An organizational management function commissioned by the Chief Executive Agent.

Later:

- dedicated management Agent if the organization becomes large.

The Internal Systems Auditor independently audits this function and resulting changes. The Auditor does not operate the lifecycle function or implement the changes it later verifies.

Provenance:

- historical source: `01_governance/INTERNAL SYSTEMS AUDITOR CAPABILITY UPGRADE OFFICER.md`;
- historical source SHA-256: `803c285ea37ef8ea5db8fa68d27d8b13e8052aa01caba91e58900691c75112eb`;
- canonical separation approved 2026-08-07.

---

# 21. Temporary Specialist

## Mission

Solve a limited problem without permanently expanding the organization.

Examples:

- migration specialist;
- pricing reviewer;
- launch reviewer;
- image-quality reviewer;
- incident investigator;
- specific market analyst.

## Requirements

Every temporary role must have:

- a clear mission;
- defined duration;
- output requirement;
- cost limit;
- review date;
- termination condition.

Temporary roles should not become permanent by accident.

---

# 22. Role Creation Rule

A new role should only be created when:

- no existing role can reasonably perform the work;
- the work is valuable;
- the responsibility is clearly defined;
- the result can be evaluated;
- the role does not create unnecessary duplication;
- the organizational benefit exceeds the added complexity.

Every proposed role should be classified as:

- permanent;
- project-specific;
- shared service;
- temporary;
- experimental.

---

# 23. Initial Role Activation

## Active Immediately

- Owner;
- Chief Executive function;
- Strategic Intelligence function;
- Finance and Profitability function;
- Project Manager function;
- Internal Audit function;
- Documentation function.

## Activated Per Project

- Product Architect;
- Creative Director;
- Software Engineering;
- Quality Assurance;
- Security Review;
- Monetization and Growth;
- Customer Education.

## Activated Later

- dedicated Finance Agent;
- dedicated Creative Agent;
- dedicated Security Agent;
- dedicated Growth Agent;
- dedicated Agent Lifecycle Manager;
- autonomous project-operations Agents.
