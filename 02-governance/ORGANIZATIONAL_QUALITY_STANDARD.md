# AMO OS — ORGANIZATIONAL QUALITY STANDARD

Version: 0.1  
Primary Language: English  
Secondary Language: Persian  
Owner: Amo

## 1. Core Definition of Quality

A project is not considered complete merely because it works technically.

A high-quality project must be:

- useful;
- user-friendly;
- role-aware;
- visually professional;
- fast;
- secure;
- tested;
- documented;
- deployed;
- maintainable;
- ready for monetization;
- capable of becoming increasingly automated.

Quality must be judged from the perspective of every important user type, not only from the owner’s perspective.

---

# 2. Role-Specific Product Quality

Every product must identify all important user types before design and implementation begin.

Common roles may include:

- Owner;
- Super Admin;
- Admin;
- Manager;
- Employee;
- Task Performer;
- Seller;
- Customer;
- Viewer;
- Partner;
- Investor;
- Agent;
- Skill;
- Backend Service.

Each role must have its own:

- goals;
- permissions;
- dashboard;
- workflows;
- visible information;
- hidden information;
- navigation;
- actions;
- notifications;
- help content;
- security boundaries.

A single interface should not be reused for every role unless the reuse is genuinely appropriate.

Each user experience must be designed around what that user actually needs to do.

## Required Role Evaluation

For every role, verify:

- Can the user immediately understand where they are?
- Can they find their main action quickly?
- Are irrelevant functions hidden?
- Are sensitive functions protected?
- Is the workflow simple?
- Does the interface look professional?
- Are the labels understandable?
- Are the available actions appropriate for the role?
- Can the user complete their task without unnecessary guidance?

---

# 3. Required Product Views

Where relevant, a complete project should include separate experiences for:

## Owner View

The owner should be able to:

- access all important information;
- control permissions;
- inspect finances;
- view system health;
- review Agent and Skill activity;
- approve important actions;
- inspect warnings;
- access audit logs;
- review monetization;
- manage automation;
- override lower-level decisions.

## Customer View

The customer should receive:

- a simple dashboard;
- clear status information;
- useful recommendations;
- easy access to offers or services;
- understandable actions;
- minimum unnecessary complexity;
- clear help and support;
- strong privacy protection.

## Admin and Task-Worker View

Admins and workers should receive:

- task-oriented dashboards;
- clear assignments;
- role-limited access;
- operational tools;
- progress tracking;
- warnings;
- instructions;
- audit history;
- minimal exposure to unrelated information.

## Marketing and Public View

The public-facing experience may include:

- landing pages;
- advertising pages;
- product showcases;
- trust elements;
- strong calls to action;
- responsive design;
- clear differentiation;
- evidence of value;
- conversion-focused journeys.

## Agent and Skill Backend View

Where useful, the system should provide a control area for:

- Agent status;
- Skill activity;
- usage history;
- errors;
- pending approvals;
- cost;
- performance;
- version;
- seven-day evaluation;
- keep, improve, merge, replace, pause, or remove status.

---

# 4. User Experience Standard

Every important workflow must function well on both desktop and mobile.

## Mandatory UX Requirements

- responsive layouts;
- readable content;
- touch-friendly mobile controls;
- logical navigation;
- clear feedback after actions;
- understandable error messages;
- useful empty states;
- visible loading states;
- easy recovery from mistakes;
- no unnecessary steps;
- no confusing role mixing;
- consistent interface patterns;
- professional visual hierarchy.

The system should minimize user boredom, waiting, confusion, and repeated manual work.

---

# 5. Performance Standard

Speed must remain a high priority even when the product uses:

- 3D objects;
- motion;
- animation;
- advanced visual effects;
- video;
- interactive dashboards;
- large datasets.

## Required Performance Practices

The system should use, where appropriate:

- lazy loading;
- asset compression;
- image optimization;
- video optimization;
- code splitting;
- caching;
- reduced initial bundle size;
- progressive loading;
- lightweight fallback experiences;
- reduced animation mode;
- mobile-specific optimization;
- performance monitoring.

Visual complexity must not make the application frustrating or slow.

A simpler fast experience is better than an impressive but unusable experience.

---

# 6. Security and Privacy Standard

Customer, employee, financial, and operational data must be protected using multiple security layers.

## Mandatory Security Requirements

- role-based access control;
- least-privilege permissions;
- strong authentication;
- secure session handling;
- database security rules;
- encryption where appropriate;
- protected secrets;
- audit logs;
- backup procedures;
- recovery procedures;
- access review;
- input validation;
- rate limiting where needed;
- protection against common web attacks;
- security testing before public release.

## Offline Owner Backup

After important updates or according to an approved schedule, the system should create an owner-controlled offline backup.

The backup process must include:

- clear export format;
- encryption;
- version date;
- integrity verification;
- restore instructions;
- safe storage instructions;
- separation from public systems.

Offline backups should not become uncontrolled copies of sensitive information.

Only the owner or specifically authorized roles may access them.

---

# 7. Education and Guided Usage

Every important product should include an education layer.

This may include:

- step-by-step walkthroughs;
- visual guides;
- tooltips;
- interactive onboarding;
- help buttons;
- instructional videos;
- annotated screenshots;
- beginner documentation;
- role-specific tutorials.

## Required Educational Materials

Each major role should receive:

- a quick-start guide;
- a visual explanation of main buttons;
- a main workflow tutorial;
- common-error guidance;
- safety warnings;
- an explanation of permissions;
- a troubleshooting path.

The system should also include:

`START_HERE_SIMPLE_GUIDE.md`

This guide must be understandable to a young beginner.

---

# 8. Creative Freedom and Goal Protection

The first responsibility of design and implementation is to satisfy the approved goals.

Creative Agents may propose:

- additions;
- removals;
- redesigned workflows;
- reduced scope;
- increased scope;
- new visual directions;
- alternative layouts;
- new interaction patterns.

However, every creative deviation must include:

- the original version;
- the proposed version;
- the reason for the change;
- expected benefit;
- cost impact;
- risk impact;
- before-and-after comparison where possible.

The system may recommend changing goals when strong evidence shows that the original goal is inefficient, harmful, too expensive, or weaker than a better alternative.

Major goal changes must be visible to the owner.

---

# 9. Design Quality Standard

A design must first satisfy its functional purpose.

It should then aim to become:

- distinct;
- memorable;
- attractive;
- coherent;
- modern;
- audience-appropriate;
- brand-consistent;
- emotionally effective;
- conversion-aware.

## Required Design Review

Each important design should be checked for:

- composition;
- spacing;
- typography;
- hierarchy;
- consistency;
- responsiveness;
- accessibility;
- realism where relevant;
- visual quality;
- brand suitability;
- interaction quality;
- audience fit;
- loading performance.

## Rejection Conditions

A design may be rejected when it is:

- generic;
- visually weak;
- poorly spaced;
- inconsistent;
- confusing;
- difficult to use;
- slow;
- copied too closely;
- inappropriate for the audience;
- clearly AI-generated in an undesirable way;
- technically correct but emotionally empty.

---

# 10. Market Inspiration and Originality

The system may research successful and relevant products to identify:

- useful workflows;
- common UI patterns;
- conversion strategies;
- trusted layouts;
- effective content structures;
- onboarding patterns;
- monetization models;
- performance solutions;
- accessibility practices.

Inspiration must not become copying.

The organization must not intentionally reproduce protected design, branding, text, media, source code, or distinctive creative expression.

Any inspired element should be:

- reinterpreted;
- redesigned;
- adapted to the project;
- combined with original thinking;
- checked for legal and brand risk.

Changing a small detail is not automatically enough to avoid infringement.

The goal is to understand the principle behind a successful design and create an original implementation.

---

# 11. Wow-Effect Evaluation

A wow effect is not mandatory in every area.

It should be considered where it improves:

- attention;
- memorability;
- trust;
- conversion;
- storytelling;
- product differentiation;
- emotional impact.

Wow effects should not weaken:

- clarity;
- speed;
- accessibility;
- professionalism;
- usability;
- technical stability.

Creative Agents should discuss whether the effect is valuable before implementing it.

---

# 12. Software Completion Standard

A software project is complete only when:

- approved requirements are implemented;
- required roles are supported;
- workflows work correctly;
- important edge cases are handled;
- mobile and desktop versions are tested;
- security is reviewed;
- performance is reviewed;
- financial logic is validated where relevant;
- permissions are tested;
- backups are tested;
- educational content exists;
- documentation exists;
- the product is deployed;
- the deployment runs correctly;
- critical bugs are resolved;
- production readiness is confirmed;
- monetization paths are prepared;
- automation is implemented where justified.

A project is not finished merely because it is “ready to deploy.”

The desired completion state is:

> deployed, working, tested, understandable, controllable, monetizable, and operationally maintainable.

---

# 13. Automation Standard

The long-term product experience should reduce the owner’s repeated workload.

Where practical, the system should allow the owner to operate through:

- checklists;
- approvals;
- notifications;
- high-level decisions;
- exception handling;
- performance reviews.

Agents, Skills, workflows, and automated systems should perform routine work.

Automation must include:

- logs;
- approval boundaries;
- error handling;
- fallback plans;
- human override;
- cost monitoring;
- security limits.

The owner should not become blind to what automation is doing.

---

# 14. Strategic and Financial Analysis Standard

Every important business, market, or financial analysis should include:

- current situation;
- assumptions;
- available evidence;
- market conditions;
- customer opportunities;
- revenue paths;
- cost structure;
- risk analysis;
- best-case scenario;
- expected scenario;
- worst-case scenario;
- probability or confidence level;
- required resources;
- timeline;
- operational complexity;
- legal or compliance concerns;
- final recommendation;
- implementation plan;
- measurable success criteria;
- editable variables.

The recommendation must be direct.

The system should not present several options without explaining which one it believes is best.

---

# 15. Customer and Revenue Discovery

Strategic Agents may research:

- customer segments;
- public business directories;
- stores;
- companies;
- potential partners;
- market offers;
- affiliate opportunities;
- distribution channels;
- public contact paths;
- pricing gaps;
- unmet demand;
- collaboration opportunities.

They may prepare:

- prospect lists;
- outreach plans;
- email drafts;
- partnership proposals;
- offer structures;
- campaign plans;
- step-by-step acquisition workflows.

Automated outreach must respect:

- applicable law;
- platform rules;
- privacy;
- consent requirements;
- anti-spam rules;
- sender reputation;
- owner approval requirements.

The system must not collect, expose, or misuse private data.

---

# 16. Content and Copy Quality

Public-facing text must sound natural, intelligent, and human.

It should be:

- simple;
- classy;
- purposeful;
- audience-aware;
- professional;
- emotionally appropriate;
- logically persuasive.

## Required Content Standards

Avoid:

- repetitive phrasing;
- empty motivational language;
- generic AI expressions;
- unnecessary formality;
- exaggerated claims;
- awkward transitions;
- excessive headings;
- unnatural calls to action;
- robotic wording;
- unsupported promises.

Calls to action must match:

- user intent;
- user awareness;
- offer value;
- page context;
- trust level;
- next logical action.

Content should be reviewed through a humanization pass before publication.

---

# 17. Three-Agent Review Model

For high-impact tasks, up to three independent Agents may analyze the same criterion using different strategies, tools, Skills, or information paths.

Example roles:

- Agent A: conservative and risk-focused;
- Agent B: growth and opportunity-focused;
- Agent C: implementation and evidence-focused.

Each Agent should provide:

- conclusion;
- reasoning;
- evidence;
- risks;
- proposed action;
- confidence;
- disagreement with other options.

## Voting Process

After independent analysis:

1. The three Agents compare conclusions.
2. Any disagreeing Agent explains the disagreement.
3. The other Agents test or challenge the concern.
4. Each Agent casts a final vote.
5. The majority conclusion is documented.
6. Important minority objections are preserved.
7. The result is sent to the Chief Agent.
8. The Chief Agent makes the final operational recommendation.

The Chief Agent is not required to blindly accept the majority.

It may override the vote when:

- the majority ignored a critical risk;
- evidence quality is weak;
- the proposal exceeds budget;
- the proposal conflicts with owner policy;
- the minority identified a serious failure;
- legal, financial, privacy, or security concerns exist.

Any override must be explained.

---

# 18. Quality Rejection and Rework

A Quality Agent may reject another Agent’s output when it fails approved standards.

The rework process should be:

1. Identify the exact failure.
2. Return specific corrections.
3. Allow the original Agent to revise.
4. Send the revision to the other reviewing Agents.
5. Compare the original and corrected versions.
6. Test the disputed area.
7. Vote again.
8. Escalate to the Chief Agent if disagreement remains.

## Repeated Failure Rule

When a component repeatedly fails:

- first failure: revise;
- second failure: supervised revision;
- third failure: compare with a replacement strategy;
- continued failure: restrict, merge, replace, pause, or remove.

Repeated failure should also create an entry in `07-registers/LESSONS_LEARNED.md`.

---

# 19. Final Delivery Package

Every completed project must provide one downloadable package containing all important materials.

Where applicable, it should include:

- source code;
- Agent instructions;
- Skills;
- prompts;
- documents;
- database files;
- migrations;
- configuration examples;
- tests;
- design assets;
- deployment instructions;
- backup instructions;
- security notes;
- user guides;
- owner guide;
- admin guide;
- customer guide;
- educational materials;
- monetization plan;
- known limitations;
- future opportunities;
- change log.

The package must also include:

- `START_HERE_SIMPLE_GUIDE.md`
- `TECHNICAL_GUIDE.md`
- `OWNER_OPERATIONS_GUIDE.md`
- `TEST_RESULTS.md`
- `KNOWN_LIMITATIONS.md`
- `NEXT_UPGRADES.md`

---

# 20. Final Quality Declaration

Before a Chief Agent declares work complete, it must answer:

- Does it satisfy the owner’s real objective?
- Does it work for every approved role?
- Is it usable on mobile and desktop?
- Is it fast enough?
- Is data protected?
- Is it tested?
- Is it deployed?
- Is it ready for real users?
- Is the monetization path ready?
- Is routine work automated where justified?
- Can a beginner understand how to use it?
- Is the complete package downloadable?
- Are limitations disclosed?
- Did independent review occur?
- Is there evidence supporting the completion claim?

If any critical answer is “no,” the project must not be described as fully complete.