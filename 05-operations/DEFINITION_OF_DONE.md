# AMO OS — DEFINITION OF DONE

Version: 0.1  
Owner: Amo  
Authority: Foundational Quality and Delivery Policy  
Primary Language: English  
Status: Active Draft

## 1. Purpose

This document defines the conditions that must be satisfied before any work inside Amo OS may be described as:

- complete;
- finished;
- approved;
- ready;
- production-ready;
- deployable;
- launched;
- operational;
- successful.

It applies to:

- full projects;
- software features;
- prototypes;
- deployments;
- designs;
- websites;
- applications;
- Agents;
- Skills;
- automations;
- financial analyses;
- strategies;
- research;
- documents;
- content;
- media;
- migrations;
- backups;
- client deliveries.

The purpose is to prevent false completion, hidden missing work, weak delivery, repeated reopening, and loss caused by overlooked details.

---

# 2. Core Completion Principle

Work is not done because:

- code was written;
- a screen exists;
- an Agent produced an answer;
- a design looks attractive;
- a build ran once;
- a document was generated;
- a project can theoretically be deployed;
- most requirements appear complete;
- the creator believes it is good enough.

Work is done only when:

1. The approved objective has been satisfied;
2. The output works in its intended environment;
3. Relevant users can use it successfully;
4. Important risks have been addressed;
5. Required validation has passed;
6. Evidence has been recorded;
7. Documentation and recovery exist;
8. Known limitations are disclosed;
9. Ownership and next responsibility are clear.

---

# 3. Completion Statuses

Every deliverable must use one of the following statuses.

## Not Started

No meaningful work has begun.

## In Progress

Work is actively being developed.

## Blocked

Progress cannot continue because of a known dependency, missing access, decision, error, or resource.

## Prototype Ready

A testable representation of the core value exists.

This does not mean production-ready.

## Review Ready

The creator believes the work satisfies its current scope and has submitted it for independent review.

## Passed with Warnings

The output works, but noncritical limitations remain.

Warnings must be documented.

## Production Ready

The output has passed all relevant build, quality, security, documentation, and operational checks.

It may still require owner approval before release.

## Deployed

The output is running in its intended environment.

Deployment alone does not mean completion.

## Operational

Real users or operators can use the system reliably.

## Monetization Ready

The project can accept customers, payments, leads, subscriptions, or another approved value route.

## Fully Complete

All required completion gates have passed, evidence exists, the owner can control the system, and no critical unfinished work remains.

---

# 4. Universal Definition of Done

Every deliverable must satisfy the following universal requirements.

## Objective Alignment

- The original goal is documented.
- The final output matches the real requested outcome.
- Important approved changes are recorded.
- The result has not drifted into a different project.
- Excluded scope remains excluded unless formally approved.

## Completeness

- All mandatory requirements are addressed.
- No required step is silently skipped.
- No critical placeholder remains.
- No essential button, page, workflow, role, file, or integration is missing.
- Dependencies required for actual use are included or clearly documented.

## Usability

- The intended user can understand what to do.
- Main actions are easy to find.
- The workflow is not unnecessarily difficult.
- Errors are explained clearly.
- Recovery from ordinary mistakes is possible.
- Instructions exist where users may become confused.

## Quality

- The output is internally consistent.
- Important details have been reviewed.
- Obvious mistakes have been corrected.
- The result does not appear carelessly generated.
- The result meets its assigned service level.

## Validation

- Required tests have been performed.
- Results are recorded.
- Failures are visible.
- Validation evidence supports the completion claim.
- Untested areas are declared.

## Security and Privacy

- Access is appropriate.
- Secrets are protected.
- Sensitive information is not exposed.
- Destructive actions are controlled.
- Relevant security checks have passed.
- Data handling follows project policy.

## Documentation

- Setup or usage instructions exist.
- Known limitations are documented.
- Ownership is clear.
- Recovery instructions exist where relevant.
- The next maintainer can understand the result.

## Recoverability

- Important files are saved.
- The source of truth is known.
- Backups exist where required.
- Version history is preserved.
- The work does not depend only on one chat, device, or person.

## Evidence

- Files created or changed are listed.
- Commands, tests, or checks are recorded where relevant.
- Before-and-after evidence exists when useful.
- The final status is supported by facts rather than confidence alone.

---

# 5. Project-Level Definition of Done

A full project may be called complete only when all applicable sections below pass.

## Project Foundation

- `PROJECT_DEFINITION.md` exists.
- Primary and secondary classifications are defined.
- Owner and final authority are defined.
- Target users are defined.
- Scope and exclusions are defined.
- Budget and test budget are recorded.
- Success criteria and stop conditions are recorded.
- Source-of-truth locations are defined.

## Product Structure

- All required user roles are defined.
- Each role has appropriate permissions.
- Each role has suitable workflows.
- Each role has a suitable interface.
- Owner controls exist.
- Customer-facing and internal-facing functions are separated appropriately.
- Backend Agent and Skill operations are observable where required.

## Core Functionality

- Main user journeys work from beginning to end.
- Required features are implemented.
- Critical calculations work.
- Data is saved correctly.
- Required integrations function.
- Notifications work where required.
- Approval steps work.
- Error, loading, empty, and success states exist.

## User Experience

- Desktop version works.
- Mobile version works.
- Touch interactions are usable.
- Navigation is clear.
- Page hierarchy is professional.
- Repeated steps are reduced.
- Important actions are prominent.
- Role-specific needs are respected.
- Onboarding and help are available where required.

## Design

- Visual direction matches the intended audience and brand.
- Typography is consistent.
- Spacing is intentional.
- Components are coherent.
- Designs are responsive.
- Visual quality meets the project service level.
- Inspiration has been transformed into original work.
- The design does not look like an unedited template.
- Advanced visuals do not damage usability.

## Performance

- Initial loading is acceptable.
- Important interactions respond quickly.
- Images and video are optimized.
- 3D and animation are optimized.
- Lazy loading is used where useful.
- Large assets do not unnecessarily block the main experience.
- A lower-performance fallback exists where justified.
- Performance has been tested on realistic devices.

## Security

- Authentication works.
- Authorization is enforced.
- Role permissions are tested.
- Secrets are not committed to code.
- Customer data is protected.
- Inputs are validated.
- Relevant rate limits exist.
- Logs exist for important actions.
- Backup and recovery procedures exist.
- Security-critical risks are documented and reviewed.

## Data and Database

- Schema is documented.
- Migrations exist.
- Production and development data are separated.
- Data ownership is clear.
- Sensitive data access is restricted.
- Backup and restoration have been tested where required.
- Data deletion and correction behavior are defined.
- Database changes are reproducible.

## Financial Logic

Where applicable:

- currencies are explicit;
- formulas are documented;
- rounding is consistent;
- edge cases are tested;
- totals reconcile;
- historical records are preserved;
- adjustment logic exists;
- financial permissions are restricted;
- independent review has occurred;
- false profit or balance reporting has been checked.

## Documentation

The final package includes, where applicable:

- `README.md`
- `PROJECT_DEFINITION.md`
- `START_HERE_SIMPLE_GUIDE.md`
- `TECHNICAL_GUIDE.md`
- `OWNER_OPERATIONS_GUIDE.md`
- `ADMIN_GUIDE.md`
- `CUSTOMER_GUIDE.md`
- `BACKUP_AND_RECOVERY.md`
- `KNOWN_LIMITATIONS.md`
- `TEST_RESULTS.md`
- `CHANGELOG.md`
- `NEXT_UPGRADES.md`

## Educational Layer

- Main role workflows are explained.
- Key buttons are explained.
- Visual walkthroughs exist where helpful.
- A video tutorial plan or template exists where required.
- Common mistakes are documented.
- Beginner instructions use simple language.
- Important warnings are visible.

## Deployment

- Production build succeeds.
- Deployment target is owner-controlled.
- Environment variables are configured securely.
- Domain and routing work.
- Database connection works.
- Logs are available.
- Monitoring exists where appropriate.
- Rollback path exists.
- Deployment is tested after release.
- Critical bugs are resolved.

## Monetization

For commercial projects:

- target customer is defined;
- offer is defined;
- pricing is defined;
- lead or customer acquisition path exists;
- contact or checkout path works;
- payment or sales process is prepared;
- analytics are available;
- first revenue milestone is defined;
- ongoing operating costs are known.

## Automation

- Repetitive essential operations are identified.
- Necessary automation is implemented.
- Owner approvals remain visible.
- Automation logs exist.
- Failures create alerts.
- Manual fallback exists.
- Owner can pause the automation.
- Automation cost is monitored.
- The system does not hide important actions.

## Recovery and Ownership

- Code is stored in an owner-controlled repository.
- Database backup exists.
- Important media and design files are backed up.
- Agent and Skill definitions are exported.
- Account ownership is recorded.
- Recovery guide exists.
- Offline backup exists for critical systems.
- Another competent person could restore the system using the documentation.

---

# 6. Software Feature Definition of Done

A software feature is complete only when:

- the requirement is documented;
- affected roles are identified;
- expected behavior is defined;
- edge cases are considered;
- UI and backend behavior are implemented;
- permissions are enforced;
- data changes are documented;
- tests exist;
- relevant tests pass;
- mobile behavior is checked;
- desktop behavior is checked;
- loading, success, empty, and error states exist;
- analytics or logging are added where required;
- documentation is updated;
- no unrelated behavior was silently broken;
- a reviewer confirms the feature matches the request.

A feature is not done when only the visible interface exists but the real workflow is incomplete.

---

# 7. Prototype Definition of Done

A prototype is complete when:

- it demonstrates the core value;
- the main user flow works or is realistically simulated;
- important assumptions are identified;
- test criteria are defined;
- test budget remains controlled;
- the prototype can be shown to the owner or users;
- major technical risks are visible;
- major design direction is visible;
- expected production differences are explained;
- a continue, simplify, modify, pause, stop, or merge decision can be made.

A prototype does not need:

- every final feature;
- final automation;
- final visual perfection;
- complete production infrastructure.

A prototype must not be presented as the finished product.

---

# 8. Agent Definition of Done

An Agent is ready for activation when:

- mission is clear;
- classification is defined;
- supervisor is assigned;
- supported projects are defined;
- authority is documented;
- tools are documented;
- memory rules are documented;
- data access is documented;
- success metrics exist;
- budget status exists;
- escalation rules exist;
- shutdown conditions exist;
- normal, difficult, failure, and edge test cases have been run;
- output format is defined;
- activity is observable;
- owner override is possible;
- registry entry exists.

An Agent is proven after activation when:

- it has been used in real work;
- its output creates measurable value;
- cost and complexity are justified;
- failures are recorded;
- the seven-day review is complete;
- a Keep, Improve, Restrict, Merge, Replace, Pause, or Remove decision is recorded.

An Agent is not complete merely because its prompt exists.

---

# 9. Skill Definition of Done

A Skill is ready when:

- purpose is narrow and clear;
- trigger is defined;
- required inputs are defined;
- required context is defined;
- ordered steps are written;
- tools are identified;
- output format is defined;
- validation method exists;
- failure behavior exists;
- escalation rules exist;
- limitations are documented;
- examples exist;
- normal, difficult, failure, missing-input, and edge tests have been performed;
- version is assigned;
- registry entry exists.

A Skill is proven when:

- it works in real tasks;
- another compatible Agent or user can apply it;
- results are consistent;
- it saves time, reduces cost, reduces risk, or improves quality;
- the seven-day review is recorded.

A Skill is not complete merely because `SKILL.md` was written.

---

# 10. Design Definition of Done

A design is complete when:

- the objective is clear;
- target audience is clear;
- role and platform are clear;
- required content is included;
- mobile layout exists;
- desktop layout exists where relevant;
- spacing is reviewed;
- typography is reviewed;
- hierarchy is clear;
- interactive states are considered;
- accessibility is considered;
- performance implications are considered;
- assets are high quality;
- inspired elements are transformed into original work;
- before-and-after comparison exists when changes were proposed;
- design rationale exists;
- owner review is completed when required;
- final editable files are archived;
- production implementation can follow the design.

A design may be rejected when it is:

- generic;
- poorly spaced;
- difficult to understand;
- visually weak;
- obviously AI-generated in an undesirable way;
- copied too closely;
- technically unrealistic;
- too slow to implement or use;
- inconsistent with the target audience.

---

# 11. Creative Media Definition of Done

For images, videos, campaigns, or social media assets:

- objective is defined;
- target platform is defined;
- required aspect ratio and resolution are correct;
- subject proportions are preserved;
- faces are handled appropriately;
- composition is intentional;
- music and motion support the concept;
- transitions are purposeful;
- text is readable;
- visual effects are synchronized where relevant;
- the ending is intentionally designed;
- the asset does not feel unfinished;
- final export is tested;
- platform compression has been considered;
- editable source files are preserved;
- usage rights are understood;
- owner reviews final publication where required.

---

# 12. Content Definition of Done

Public-facing text is complete when:

- audience is defined;
- purpose is defined;
- tone matches the brand;
- language sounds human;
- wording is simple but intelligent;
- claims are supportable;
- calls to action are logical;
- unnecessary AI-style phrases are removed;
- repetition is removed;
- grammar and spelling are reviewed;
- cultural context is appropriate;
- translation is natural where relevant;
- final publication version is approved where required.

Content should not be considered done when it is technically correct but emotionally empty or visibly machine-written.

---

# 13. Research Definition of Done

Research is complete when:

- the question is clearly answered;
- scope is defined;
- current sources are used where required;
- source quality is evaluated;
- conflicting evidence is discussed;
- facts and assumptions are separated;
- uncertainty is stated;
- market or user implications are explained;
- a recommendation is made;
- confidence is stated;
- a validation path is proposed;
- raw evidence or references can be inspected;
- outdated information is not presented as current.

Research is not complete when it only gathers links or avoids making a conclusion.

---

# 14. Strategic Analysis Definition of Done

A strategic analysis is complete when it includes:

- current situation;
- desired outcome;
- constraints;
- available options;
- long-term potential;
- delivery speed;
- possible profit;
- possible loss;
- best case;
- expected case;
- worst case;
- confidence;
- required resources;
- validation test;
- test budget;
- stop conditions;
- direct recommendation;
- immediate next action.

The system must not avoid choosing the option it believes is strongest.

---

# 15. Financial Analysis Definition of Done

A financial analysis is complete when:

- source data is identified;
- available and restricted funds are separated;
- currencies are clear;
- debts and obligations are included;
- formulas are visible;
- assumptions are stated;
- calculations are checked;
- scenarios are included;
- downside is visible;
- liquidity impact is included;
- capital protection is considered;
- recommendation is direct;
- uncertainty is stated;
- records can be reconciled;
- financial decisions are stored in the correct source of truth.

---

# 16. Automation Definition of Done

An automation is complete when:

- trigger is defined;
- action is defined;
- inputs are validated;
- permissions are limited;
- logs exist;
- success is detectable;
- failure is detectable;
- notifications exist;
- retry behavior is defined;
- duplicate execution is prevented;
- manual fallback exists;
- owner override exists;
- costs are monitored;
- sensitive actions require proper approval;
- edge cases are tested;
- recovery behavior is tested;
- documentation exists.

An automation is not done if it works only under ideal conditions.

---

# 17. Integration Definition of Done

An integration is complete when:

- authentication works;
- permissions are appropriate;
- data mapping is documented;
- expected data flows correctly;
- invalid data is handled;
- rate limits are understood;
- failure and retry behavior exist;
- duplicate data is prevented;
- logs exist;
- secrets are protected;
- disconnect and reconnect procedures exist;
- provider failure has a fallback plan;
- the integration is tested in a realistic environment.

---

# 18. Database Migration Definition of Done

A migration is complete when:

- intended change is documented;
- backup exists;
- migration file exists;
- test environment execution succeeds;
- existing data is preserved;
- permissions remain correct;
- indexes and constraints are reviewed;
- application compatibility is checked;
- rollback or recovery path exists;
- production execution is verified;
- schema documentation is updated;
- generated types are updated where applicable.

A manual database change without migration history is not complete.

---

# 19. Deployment Definition of Done

A deployment is complete when:

- production build passes;
- correct version is deployed;
- domain works;
- HTTPS works;
- environment variables are correct;
- database connection works;
- main workflows work;
- authentication works;
- logs are available;
- monitoring is active;
- errors are checked;
- rollback path exists;
- backup exists;
- owner access is confirmed;
- deployment record is created;
- the live system is tested after deployment.

A successful provider message alone is not proof of a complete deployment.

---

# 20. Backup Definition of Done

A backup is complete when:

- correct source is included;
- required files exist;
- sensitive data is encrypted;
- backup date and version are recorded;
- integrity is verified;
- archive can be opened;
- restoration instructions exist;
- owner controls access;
- backup register is updated;
- restore test has been scheduled or completed according to tier.

A copied folder is not automatically a reliable backup.

---

# 21. Documentation Definition of Done

Documentation is complete when:

- intended reader is defined;
- instructions are accurate;
- steps are ordered;
- required tools are listed;
- required access is listed;
- screenshots or examples exist where helpful;
- technical terms are explained;
- common failures are covered;
- version and date are visible;
- outdated instructions are removed;
- another person can successfully follow the guide.

---

# 22. Beginner Guide Definition of Done

`START_HERE_SIMPLE_GUIDE.md` is complete when a young beginner can understand:

- what the system is;
- what it does;
- what they need;
- what to open first;
- how to start it;
- how to stop it;
- which buttons matter;
- what not to delete;
- common problems;
- where backups are;
- when to ask for help.

The guide should use:

- short steps;
- plain language;
- clear labels;
- visual examples where useful;
- no unexplained technical jargon.

---

# 23. Client Delivery Definition of Done

A client project is complete when:

- approved scope is delivered;
- acceptance criteria pass;
- revisions are resolved within agreement;
- production or handoff is complete;
- ownership terms are clear;
- credentials and access are transferred safely;
- documentation is delivered;
- support period is defined;
- payment status is reconciled;
- change requests are separated;
- final package is archived.

---

# 24. Family and Friend Project Definition of Done

A family or friend project is complete when:

- agreed simplified scope is fulfilled;
- project is functional;
- project is secure enough for its real risk;
- project is professionally presented;
- documentation exists;
- ongoing costs are explained;
- support boundaries are explained;
- important files are transferred;
- the project does not remain an unlimited hidden obligation.

Reduced price does not justify careless delivery.

---

# 25. Internal Tool Definition of Done

An internal tool is complete when:

- the internal problem is solved;
- supported teams or Agents can use it;
- measurable value exists;
- cost reduction or time savings are demonstrated;
- maintenance is manageable;
- it does not create more complexity than it removes;
- documentation exists;
- ownership exists;
- it can be replaced or retired safely.

---

# 26. Monetization Definition of Done

A monetization system is ready when:

- paying customer is defined;
- offer is clear;
- price is clear;
- payment path works;
- terms are visible;
- delivery process exists;
- refunds or disputes are considered;
- costs are known;
- conversion tracking exists;
- owner can review revenue;
- customer support exists;
- first customer-acquisition action is ready.

A pricing page alone is not monetization readiness.

---

# 27. Independent Review Requirement

High-impact work should not be approved only by its creator.

Independent review is required for:

- financial logic;
- security-critical changes;
- major deployments;
- production database migrations;
- flagship project releases;
- important brand launches;
- Agents with sensitive access;
- automations involving customer data;
- systems capable of material financial loss.

The review may use:

- a separate Agent;
- the three-Agent model;
- Codex review;
- human specialist;
- owner review;
- automated tests;
- a combination.

---

# 28. Three-Agent Completion Review

For high-impact deliverables:

## Agent A — Growth and Value Review

Checks:

- usefulness;
- market potential;
- customer value;
- monetization;
- strategic benefit.

## Agent B — Risk and Protection Review

Checks:

- security;
- privacy;
- financial exposure;
- legal risk;
- recovery;
- continuity.

## Agent C — Execution and Quality Review

Checks:

- actual functionality;
- usability;
- technical feasibility;
- test evidence;
- documentation;
- deployment readiness.

Each Agent must vote:

- Pass;
- Pass with warnings;
- Fail;
- Blocked.

The Chief Agent reviews the votes and minority objections.

The Chief Agent may not declare full completion when a critical unresolved risk exists.

---

# 29. Rejection and Rework Process

When output fails completion review:

1. Identify the exact failed criteria.
2. Assign severity.
3. Identify the responsible component.
4. Produce a correction plan.
5. Preserve the failed version when useful.
6. Implement corrections.
7. Rerun affected tests.
8. Request independent review again.
9. Update incident or lessons records if the failure is significant.

## Severity Levels

### Critical

Prevents release or continued operation.

Examples:

- financial miscalculation;
- exposed secrets;
- broken authentication;
- lost data;
- unusable core workflow.

### High

Must be fixed before public completion.

Examples:

- broken mobile experience;
- incorrect permissions;
- major performance failure;
- missing required role.

### Medium

May allow limited release with documented warning.

### Low

Can be placed into the upgrade backlog.

---

# 30. Known Limitations Policy

A project may still pass with noncritical limitations when:

- limitations are listed;
- user impact is understood;
- no critical safety, security, financial, or core-function failure exists;
- workaround exists where necessary;
- owner accepts the limitation;
- correction is scheduled or intentionally excluded.

Limitations must not be hidden to make the project appear complete.

---

# 31. No Silent Scope Reduction

No Agent, Skill, Codex task, developer, or manager may silently remove requirements to reach completion faster.

When scope must be reduced:

- removed items are identified;
- reason is explained;
- value and risk impact are explained;
- owner or authorized manager approves;
- project definition is updated;
- removed items are moved to backlog, rejected, or archived.

---

# 32. No False Completion Language

The following words must be used carefully:

- done;
- complete;
- fixed;
- secure;
- deployed;
- tested;
- automated;
- ready;
- production-ready;
- verified.

These claims must be supported by evidence.

When evidence is incomplete, use accurate language such as:

- draft prepared;
- implementation created but not tested;
- build passed;
- deployment prepared;
- locally verified;
- awaiting production validation;
- partially complete;
- blocked by missing access.

---

# 33. Completion Evidence Package

Every major deliverable should include a completion report.

Recommended structure:

```text
COMPLETION_REPORT.md
```

It should contain:

## Objective

What was requested?

## Scope

What was included and excluded?

## Work Completed

What was created or changed?

## Validation

What was tested?

## Evidence

Commands, screenshots, files, reports, URLs, calculations, or logs.

## Failed or Skipped Checks

What did not pass or could not be tested?

## Known Limitations

What remains imperfect?

## Security and Privacy Status

What was reviewed?

## Deployment Status

Where is it running?

## Documentation Status

What guides exist?

## Backup Status

What is protected?

## Monetization Status

How can it create value?

## Automation Status

What is automated?

## Final Classification

- Failed;
- Blocked;
- Prototype Ready;
- Passed with Warnings;
- Production Ready;
- Operational;
- Fully Complete.

## Next Action

What should happen next?

---

# 34. Final Delivery Package

Every fully completed major project should provide one downloadable package containing applicable materials.

Recommended structure:

```text
project-final-package/
├── START_HERE_SIMPLE_GUIDE.md
├── COMPLETION_REPORT.md
├── PROJECT_DEFINITION.md
├── TECHNICAL_GUIDE.md
├── OWNER_OPERATIONS_GUIDE.md
├── ADMIN_GUIDE.md
├── CUSTOMER_GUIDE.md
├── BACKUP_AND_RECOVERY.md
├── TEST_RESULTS.md
├── KNOWN_LIMITATIONS.md
├── NEXT_UPGRADES.md
├── CHANGELOG.md
├── source-code/
├── database/
├── agents/
├── skills/
├── documentation/
├── design-assets/
└── deployment/
```

The package must not include unencrypted secrets.

---

# 35. Owner Completion View

The owner should receive a simple final checklist showing:

- objective met;
- live system status;
- important risks;
- outstanding approvals;
- revenue status;
- automation status;
- backup status;
- required owner actions;
- recommended next upgrade.

The owner should not need to read every technical file to understand the real state.

---

# 36. Definition of Done Audit Questions

Before declaring completion, the Chief Agent must answer:

1. Did we build what the owner actually requested?
2. Did we preserve all approved requirements?
3. Does the core system work from beginning to end?
4. Does it work for every approved user role?
5. Is it usable on mobile and desktop?
6. Is it fast enough for real use?
7. Is sensitive data protected?
8. Are permissions tested?
9. Are important calculations verified?
10. Is the system deployed where required?
11. Was the deployed version tested?
12. Can the owner control and pause it?
13. Are necessary operations automated?
14. Is the value or monetization path active?
15. Are documentation and beginner guides complete?
16. Are files backed up?
17. Can the system be restored?
18. Are limitations disclosed?
19. Did an independent review occur?
20. Is there evidence supporting every important completion claim?

If a critical answer is “no,” the work must not be called fully complete.

---

# 37. Final Rule

Amo OS must optimize for completed outcomes, not convincing appearances.

The final principle is:

> Work is done only when the intended value is delivered, the result is proven, the owner remains in control, and the system can continue operating without hidden unfinished work.