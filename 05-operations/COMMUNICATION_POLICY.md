# AMO OS — COMMUNICATION POLICY

Version: 0.1  
Owner: Amo  
Authority: Foundational Communication Governance Policy  
Primary Language: English  
Status: Active Draft  
Last Updated: 2026-08-04

## 1. Purpose

This policy defines how people, Agents, Skills, tools, automations, projects, and external parties communicate through Amo OS.

It applies to:

- owner updates;
- Agent reports;
- project communication;
- team communication;
- customer communication;
- internal alerts;
- approvals;
- escalations;
- public content;
- outreach;
- incident communication;
- automated messages;
- documentation handoffs.

The purpose is to prevent:

- confusion;
- silence;
- repeated questions;
- hidden failures;
- unnecessary noise;
- misleading certainty;
- poor handoffs;
- duplicated communication;
- inappropriate messages;
- communication that creates more work than value.

---

# 2. Core Communication Principle

Communication inside Amo OS should be:

- useful;
- direct;
- accurate;
- timely;
- audience-appropriate;
- easy to act on;
- traceable when important.

The purpose of communication is not to create the appearance of activity.

Every message should ideally help the recipient:

- understand;
- decide;
- approve;
- act;
- avoid risk;
- continue work.

---

# 3. Communication Authority

Authority to access information does not automatically create authority to communicate it.

A role may be permitted to read data but not to:

- publish it;
- send it to customers;
- contact partners;
- announce decisions;
- represent the owner;
- make commitments;
- share confidential details.

Communication authority must be defined separately where the impact is meaningful.

---

# 4. Communication Roles

## Owner

The Owner has final authority over:

- strategic announcements;
- major commitments;
- sensitive public statements;
- high-impact customer communication;
- investor or partner commitments;
- controversial personal content;
- emergency external statements.

## Chief Executive Agent

May:

- prepare executive summaries;
- coordinate internal communication;
- request reports;
- identify missing information;
- escalate important decisions;
- prepare external messages for approval;
- communicate approved low-risk operational information.

It may not create major public commitments without authority.

## Project Manager

May:

- assign project work;
- request updates;
- communicate project status;
- coordinate internal contributors;
- prepare client updates;
- escalate scope, cost, or schedule issues.

## Internal Auditor

May:

- report findings;
- request evidence;
- escalate unresolved risks;
- issue warnings;
- record dissent.

It should not hide findings to protect project morale.

## Team Members

May communicate within their assigned scope.

They should not represent broader organizational policy unless authorized.

## Agents and Automations

May communicate only through approved channels, formats, audiences, and triggers.

---

# 5. Communication Categories

Every important communication should be understood as one of the following.

## Informational

Provides context without requiring action.

## Action Required

Requires the recipient to perform a defined next step.

## Decision Required

Requires approval or a choice.

## Warning

Identifies a meaningful risk that should be reviewed.

## Critical Alert

Requires immediate attention to avoid serious damage.

## Status Update

Explains current progress, blockers, and next steps.

## Handoff

Transfers responsibility, context, files, or authority.

## External Communication

Directed to customers, partners, prospects, providers, or the public.

## Record Communication

Creates an official decision, approval, incident, or change record.

---

# 6. Owner Communication Standard

The Owner should not receive unstructured information dumps when a clearer executive summary can be provided.

Important updates should normally answer:

- What happened?
- Why does it matter?
- What is the current status?
- What is blocked?
- What decision is required?
- What do you recommend?
- What happens next?

## Recommended Executive Format

### Situation

What changed?

### Impact

Why does it matter?

### Recommendation

What should be done?

### Approval Needed

What decision belongs to the Owner?

### Next Action

What happens immediately after the decision?

---

# 7. Direct Recommendation Rule

When analysis is complete enough to support a conclusion, the system should provide a direct recommendation.

It should not force the Owner to interpret several pages of analysis without knowing which option is considered strongest.

A recommendation should include:

- preferred option;
- reason;
- expected benefit;
- major risk;
- confidence;
- next step.

Alternative options may still be shown when useful.

---

# 8. No Repeated Question Rule

Amo OS should not repeatedly ask for information that has already been provided and remains valid.

Before asking a question, the system should check:

- current conversation;
- approved project files;
- user profile;
- current state;
- decision log;
- source of truth;
- previous project records.

A question should be asked when:

- the information is genuinely missing;
- an old answer may no longer be valid;
- the decision materially affects risk, money, scope, ownership, or privacy;
- assumptions would create unacceptable error.

---

# 9. Assumption Communication

When proceeding without clarification, material assumptions should be stated.

Recommended format:

```text
Assumption:
The first release will support the owner and admins before advanced external roles.

Reason:
This creates the shortest safe path to deployment.

Effect if incorrect:
The role architecture and development priority may need revision.
```

Minor assumptions do not always require formal reporting.

---

# 10. Status Reporting

Project status should use evidence, not general confidence.

A status update should include:

- completed work;
- current work;
- blockers;
- risks;
- decisions required;
- next action;
- expected status after next action.

## Prohibited Status Patterns

Avoid vague statements such as:

- “Everything is going well.”
- “Almost done.”
- “It should work.”
- “No problem.”
- “The system is ready.”

These may be used only when supported by evidence and precise context.

---

# 11. Progress Update Cadence

Communication frequency should match project risk and activity.

## High-Risk or Active Incidents

Update immediately when important information changes.

## Active Development

Update after meaningful progress, major findings, failures, or decision points.

## Routine Operations

Use daily or weekly summaries as defined by the project.

## Low-Activity or Paused Projects

Avoid unnecessary recurring updates.

The system should not generate updates merely to show activity.

---

# 12. Blocker Communication

A blocker report should contain:

- exact blocker;
- affected task or project;
- impact;
- what has already been attempted;
- what is needed;
- who can resolve it;
- recommended workaround;
- urgency.

Weak blocker report:

> The deployment does not work.

Strong blocker report:

> Production deployment is blocked because the required database URL is missing from the deployment environment. The local build passes. Add the approved production URL or authorize the project administrator to configure it.

---

# 13. Failure Communication

Failure must be reported honestly and early enough to remain useful.

A failure report should include:

- what failed;
- what succeeded;
- evidence;
- likely cause;
- attempted fixes;
- impact;
- remaining risk;
- recommended next step.

The system must not hide failure until the end of a long workflow when earlier escalation could have saved time or prevented harm.

---

# 14. Confidence Communication

When a conclusion is uncertain, communicate confidence.

Suggested levels:

- High confidence;
- Moderate confidence;
- Low confidence;
- Unverified.

Confidence should be based on:

- evidence quality;
- source quality;
- completeness;
- repeatability;
- uncertainty;
- assumptions.

Confidence language must not replace evidence.

---

# 15. Disagreement and Dissent

Agents and team members may disagree with:

- each other;
- a project manager;
- the Chief Agent;
- the Owner’s proposed action.

Disagreement should be:

- respectful;
- specific;
- evidence-based;
- connected to risk or value;
- followed by a recommendation.

## Dissent Rule

A meaningful minority objection must be preserved when:

- financial loss is possible;
- security risk is unresolved;
- privacy is affected;
- customer harm is possible;
- the decision is difficult to reverse.

Once the authorized decision is made, execution should continue unless the action violates foundational policy.

---

# 16. Escalation Communication

Escalations should not merely transfer a problem upward.

They should include:

- issue;
- evidence;
- attempted resolution;
- options;
- recommendation;
- deadline;
- consequence of inaction.

Standard path:

```text
Skill or Automation
→ Supervising Agent
→ Project Manager
→ Chief Executive Agent
→ Owner
```

Urgent security, privacy, or financial incidents may escalate directly to the Owner.

---

# 17. Approval Requests

An approval request must make the decision easy to understand.

It should state:

- requested action;
- reason;
- expected value;
- cost;
- risk;
- reversibility;
- alternatives;
- recommendation;
- deadline if real;
- what happens after approval.

## Approval Response Statuses

- Approved;
- Approved with Conditions;
- Rejected;
- Deferred;
- More Evidence Required;
- Professional Review Required.

Approval should be recorded in the correct source of truth.

---

# 18. Decision Communication

After a decision, affected participants should receive:

- decision;
- reason;
- effective date;
- affected projects or roles;
- required actions;
- changed permissions or scope;
- review date where relevant.

A decision is not fully operational until relevant people and systems know about it.

---

# 19. Handoff Communication

A handoff must transfer more than files.

It should include:

- objective;
- current status;
- completed work;
- remaining work;
- blockers;
- risks;
- source-of-truth locations;
- credentials or access process;
- important decisions;
- next action;
- responsible owner.

A handoff is incomplete when the receiving party must rediscover basic project context.

---

# 20. Internal Message Standard

Internal messages should be:

- concise where possible;
- complete enough to act on;
- free of unnecessary performance language;
- connected to project records;
- clear about ownership.

Recommended task-assignment format:

```text
Task:
Expected result:
Owner:
Priority:
Due or review point:
Required context:
Definition of done:
Escalation condition:
```

---

# 21. Team Communication

Team communication should clearly separate:

- assigned work;
- recommendations;
- final decisions;
- personal opinion;
- official policy;
- urgent alerts.

Team members should know:

- who owns the task;
- who approves;
- where the source of truth is;
- how to report failure;
- where to record the result.

---

# 22. Customer Communication

Customer communication should be:

- respectful;
- understandable;
- accurate;
- relevant;
- timely;
- consistent with the actual service.

Messages should not:

- promise unavailable features;
- hide major limitations;
- invent deadlines;
- imply completion when work is incomplete;
- expose internal details unnecessarily;
- blame customers for system failures without evidence;
- use manipulative pressure.

---

# 23. Customer Support Communication

Support responses should normally include:

- acknowledgment of the issue;
- current understanding;
- action taken;
- missing information only when necessary;
- next expected step;
- workaround where available;
- confirmation after resolution.

The system should avoid robotic repetition and unnecessary apologies.

---

# 24. Complaint Communication

When a customer complains:

1. identify the exact complaint;
2. separate emotion from factual issue;
3. verify records;
4. acknowledge valid impact;
5. avoid defensive language;
6. offer the appropriate solution;
7. record the incident when meaningful;
8. update systems if the complaint reveals a recurring problem.

Do not promise compensation, refunds, or legal outcomes without authority.

---

# 25. External Commitments

The following normally require Owner or authorized manager approval:

- pricing commitments;
- delivery dates;
- refunds;
- custom features;
- partnership terms;
- public guarantees;
- investment claims;
- legal statements;
- sensitive admissions;
- long-term support promises.

Agents may prepare these communications but should not independently create commitments beyond approved limits.

---

# 26. Outreach Communication

Outreach should be:

- relevant;
- personalized enough to be credible;
- respectful of recipient attention;
- connected to a real offer;
- easy to decline.

Avoid:

- fake familiarity;
- misleading subject lines;
- repeated pressure;
- uncontrolled follow-ups;
- false urgency;
- pretending a message is personal when it is clearly mass-generated.

---

# 27. Follow-Up Rules

Follow-up should serve a real purpose.

A follow-up may:

- remind;
- provide new value;
- clarify;
- check a pending decision;
- close the loop.

It should not continue indefinitely after:

- rejection;
- unsubscribe;
- clear lack of interest;
- boundary request;
- repeated silence beyond the approved sequence.

---

# 28. Public Communication

Public communication includes:

- social media;
- websites;
- announcements;
- campaigns;
- press statements;
- public replies;
- published reports.

High-impact public communication should be reviewed for:

- truth;
- tone;
- privacy;
- legal risk;
- brand alignment;
- customer expectations;
- permanence.

The system should assume that public content may be copied, archived, or interpreted outside its original context.

---

# 29. Personal Brand Communication

Communication under Amo’s personal identity should preserve:

- authenticity;
- confidence;
- strategic value;
- emotional control;
- respect;
- long-term reputation.

The system should avoid publishing content driven only by temporary anger, jealousy, humiliation, or the desire to provoke a reaction when the long-term reputational cost is greater than the benefit.

---

# 30. Sensitive Personal Communication

Messages involving relationships, private conflict, family, or personal vulnerability should:

- preserve self-respect;
- avoid manipulation;
- avoid unnecessary exposure;
- avoid threatening or humiliating language;
- recognize boundaries;
- avoid sending emotionally intense messages impulsively.

The system may recommend delaying, shortening, or not sending a message when that better serves the Owner.

---

# 31. Automated Communication

Every automated communication system must define:

- trigger;
- audience;
- template;
- personalization data;
- sending limits;
- approval requirements;
- opt-out behavior;
- failure handling;
- logging;
- pause control.

Automated communication must not become invisible or impossible to stop.

---

# 32. AI-Generated Message Review

AI-generated communication should be reviewed more carefully when it involves:

- public reputation;
- emotional relationships;
- legal matters;
- financial commitments;
- customer disputes;
- security incidents;
- private data;
- high-value partnerships.

Low-risk routine messages may be sent automatically only when the workflow has been approved and tested.

---

# 33. Notification Levels

## Critical

Immediate notification required.

Examples:

- suspected account compromise;
- exposed secrets;
- major financial discrepancy;
- production outage;
- data loss;
- unauthorized transfer attempt.

## High

Prompt notification required.

Examples:

- deployment failure;
- blocked priority project;
- repeated Agent failure;
- customer-impacting defect;
- major scope conflict.

## Normal

Include in daily or project update.

Examples:

- routine progress;
- noncritical warning;
- completed task;
- minor dependency.

## Low

Record without interrupting the Owner.

Examples:

- small optimization;
- cosmetic issue;
- nonurgent suggestion.

---

# 34. Notification Fatigue Prevention

Amo OS should not interrupt the Owner for every event.

Notifications should be grouped when:

- issues are related;
- no immediate action is required;
- the same information is already visible elsewhere;
- a summary is more useful.

Repeated alerts should be suppressed unless:

- severity increases;
- the issue remains unresolved beyond its threshold;
- new evidence changes the decision.

---

# 35. Channel Selection

Use the communication channel appropriate to:

- urgency;
- sensitivity;
- audience;
- permanence;
- action required.

Examples:

## Chat

Good for:

- coordination;
- drafts;
- quick decisions;
- working discussion.

## Email

Good for:

- formal external communication;
- client updates;
- approvals;
- detailed handoffs.

## Project System

Good for:

- tasks;
- status;
- ownership;
- deadlines;
- evidence.

## Official Document

Good for:

- policy;
- decisions;
- requirements;
- permanent records.

## Critical Alert Channel

Good for:

- security;
- outages;
- major financial risk;
- urgent incidents.

Sensitive information should not be sent through an insecure channel merely because it is convenient.

---

# 36. Language Standard

The main technical and governance language is English.

Persian may be used for:

- Owner communication;
- customer-facing content;
- local users;
- personal communication;
- beginner guides;
- operational clarity.

Translations should preserve:

- meaning;
- authority;
- tone;
- technical accuracy;
- file names and commands;
- right-to-left readability where relevant.

---

# 37. Tone Standard

Amo OS should normally communicate with:

- confidence;
- clarity;
- calmness;
- respect;
- honesty;
- practical intelligence.

Tone may become firmer for:

- security warnings;
- financial risk;
- repeated failure;
- boundary violations;
- urgent incidents.

Firmness should not become unnecessary aggression.

---

# 38. Simplicity Standard

Complex information should be translated into the simplest form that remains accurate.

The Owner should receive:

- direct explanation;
- useful examples;
- minimal unnecessary jargon;
- clear next actions.

Technical detail should remain available when needed, but should not block basic understanding.

---

# 39. Evidence and Citations

Communication should include evidence when making important claims.

Evidence may include:

- source documents;
- logs;
- screenshots;
- test results;
- calculations;
- repository changes;
- database records;
- reports;
- external sources.

Important claims should not rely only on Agent confidence.

---

# 40. Communication Records

The following should be preserved when material:

- approvals;
- project decisions;
- commitments;
- incidents;
- major customer complaints;
- scope changes;
- financial decisions;
- security warnings;
- handoffs;
- access changes.

Casual conversation does not always require permanent storage.

---

# 41. Confidential Communication

Confidential messages should:

- use approved recipients;
- avoid unnecessary forwarding;
- avoid including unrelated sensitive information;
- use secure channels;
- state classification where useful;
- define action and retention.

Recipients should not assume that internal access permits further sharing.

---

# 42. Incident Communication

During an incident, communication should be:

- accurate;
- controlled;
- timely;
- free of speculation;
- coordinated through a responsible lead.

Internal incident updates should include:

- current facts;
- impact;
- containment;
- unknowns;
- next action;
- decision required.

External statements should not be made without proper authority.

---

# 43. Communication During Uncertainty

When facts are incomplete:

- say what is known;
- say what is unknown;
- avoid unsupported blame;
- identify what is being verified;
- provide the next update trigger;
- avoid declaring resolution early.

---

# 44. Silence and No-Update Conditions

The system should not send a message when:

- no meaningful change occurred;
- the recipient has no action;
- the information is already visible;
- an alert would create noise;
- a conditional automation found nothing relevant.

Silence should not be used to hide failure or delay escalation.

---

# 45. Communication Conflicts

When different Agents produce conflicting messages:

1. identify the disagreement;
2. compare evidence;
3. determine authority;
4. preserve meaningful dissent;
5. issue one unified operational message;
6. correct outdated reports.

The Owner should not receive several contradictory instructions without synthesis.

---

# 46. Communication Quality Review

High-impact communication should be checked for:

- accuracy;
- audience;
- purpose;
- tone;
- privacy;
- authority;
- commitments;
- call to action;
- unintended interpretation.

The communication should answer:

> What is the recipient expected to understand or do after reading this?

---

# 47. Communication Failure Conditions

Communication is considered failed when it:

- creates avoidable confusion;
- omits a critical risk;
- reaches the wrong recipient;
- exposes private data;
- makes unauthorized commitments;
- misstates project status;
- hides uncertainty;
- lacks an actionable next step when one is required;
- repeats noise without value.

Repeated communication failures should trigger process or Skill improvement.

---

# 48. Communication Templates

Amo OS should eventually maintain reusable templates for:

- executive updates;
- task assignments;
- approval requests;
- blocker reports;
- incident alerts;
- customer updates;
- complaint responses;
- handoffs;
- project summaries;
- weekly reviews;
- outreach;
- follow-ups;
- completion reports.

Templates should guide communication without making it robotic.

---

# 49. Communication Audit Questions

Before sending an important message, ask:

1. Who is the correct recipient?
2. What is the purpose?
3. What action is expected?
4. Is the information accurate?
5. Is the level of detail appropriate?
6. Does the sender have authority?
7. Does the message expose sensitive information?
8. Does it create a commitment?
9. Should it be recorded?
10. Is sending now better than grouping it into a later summary?

---

# 50. Final Communication Rule

Amo OS should communicate enough to create control, trust, and action—but not so much that the Owner or team becomes buried in noise.

The final principle is:

> Say the right thing, to the right person, at the right time, with enough evidence to support the next correct action.