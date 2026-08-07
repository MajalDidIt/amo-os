# AMO OS — MEMORY CLASSIFICATION

Version: 0.1  
Owner: Amo  
Authority: Foundational Memory and Knowledge Governance Policy  
Primary Language: English  
Status: Active Draft  
Last Updated: 2026-08-04

## 1. Purpose

This policy defines what Amo OS may remember, where information should be stored, how long it should remain available, when it should expire, and what must never be placed in AI memory.

It applies to:

- ChatGPT memory;
- Agent memory;
- project memory;
- temporary conversation context;
- project documents;
- databases;
- decision logs;
- customer records;
- financial records;
- personal preferences;
- operational history;
- research;
- incident records;
- Skills;
- external AI tools.

The purpose is to prevent:

- important information being forgotten;
- temporary details becoming permanent assumptions;
- sensitive data being stored in unsafe places;
- project rules being trapped inside conversations;
- outdated information influencing decisions;
- conflicting memories;
- excessive context;
- unauthorized cross-project data use.

---

# 2. Core Memory Principle

Memory is useful only when it is:

- relevant;
- accurate;
- appropriately stored;
- current enough;
- authorized;
- easy to correct;
- separated by purpose.

The default rule is:

> Stable context may be remembered; operational truth must live in authoritative systems; sensitive information must remain protected; temporary context must expire.

---

# 3. Memory Is Not the Source of Truth

AI memory is a convenience and personalization layer.

It is not the final authority for:

- financial balances;
- project scope;
- business rules;
- contracts;
- current deadlines;
- customer records;
- credentials;
- database state;
- repository state;
- deployment configuration;
- legal obligations;
- production incidents.

When AI memory conflicts with an approved source of truth:

1. the authoritative source wins;
2. outdated memory should be corrected or ignored;
3. important conflict should be recorded;
4. dependent outputs should be reviewed.

---

# 4. Memory Classes

Amo OS uses the following memory classes:

1. Permanent Personal Memory;
2. Long-Term Organizational Memory;
3. Project Memory;
4. Operational Current-State Memory;
5. Session Memory;
6. Temporary Working Memory;
7. Restricted Memory;
8. Prohibited Memory.

Each class has different storage, access, and expiration rules.

---

# 5. Permanent Personal Memory

Permanent Personal Memory contains stable information that materially improves future support.

Examples:

- preferred communication style;
- preference for simple practical explanations;
- desire for direct recommendations;
- long-term values;
- stable working preferences;
- enduring project priorities;
- major accessibility needs;
- stable professional identity;
- long-term strategic goals.

## Permanent Memory Requirements

Information should be stored here only when:

- it is likely to remain useful;
- it has been confirmed by the Owner or repeatedly demonstrated;
- remembering it reduces repeated explanation;
- it does not expose unnecessary sensitive information;
- it can be corrected later.

## Examples Appropriate for Permanent Memory

- Owner prefers simple English and practical execution;
- mobile-first design is often important;
- recommendations should be direct;
- project ownership and recoverability are high priorities;
- protected capital should not be casually consumed.

## Examples Not Appropriate

- today’s cash balance;
- a temporary emotional state;
- one-time travel plans;
- an unconfirmed assumption;
- a single disagreement;
- a temporary deadline.

---

# 6. Long-Term Organizational Memory

Long-Term Organizational Memory contains durable information about how Amo OS operates.

Examples:

- governance principles;
- project-classification rules;
- Approval Matrix;
- Definition of Done;
- Agent creation rules;
- Skill creation rules;
- backup principles;
- quality standards;
- organizational structure.

## Correct Storage

This information should live in approved governance files.

AI memory may retain a summary, but the files remain authoritative.

## Change Rule

When governance changes:

- update the official policy;
- update version;
- record the reason;
- update dependent summaries;
- correct remembered assumptions where needed.

---

# 7. Project Memory

Project Memory contains information specific to one project.

Examples:

- target users;
- approved scope;
- business rules;
- roles;
- workflows;
- architecture;
- design system;
- project risks;
- monetization model;
- milestones;
- known limitations.

## Correct Storage

Project Memory should live in the project folder and approved operational systems.

Recommended files include:

- `PROJECT_DEFINITION.md`
- `BUSINESS_RULES.md`
- `CURRENT_STATE.md`
- `DECISIONS.md`
- `RISKS.md`
- `ARCHITECTURE.md`
- `DELIVERY_STATUS.md`

## Cross-Project Restriction

Project-specific information should not automatically influence another project.

Example:

Atlas identity rules should not silently become rules for Morteza Carwash.

Shared lessons may be promoted only after review and generalization.

---

# 8. Operational Current-State Memory

This class contains changing information needed for current decisions.

Examples:

- active blockers;
- available cash;
- project stage;
- current deployment;
- current priorities;
- open incidents;
- current team availability;
- active subscriptions;
- urgent deadlines.

## Correct Storage

Use:

- `CURRENT_STATE.md`;
- project dashboards;
- approved ledgers;
- issue systems;
- current project records.

## Freshness Requirement

Current-state information should include:

- last updated date;
- owner;
- confidence or verification status;
- next review date where relevant.

## Expiration Rule

Current-state information should be considered stale when:

- its review date passes;
- the related event ends;
- a newer approved record exists;
- the data are no longer verified.

---

# 9. Session Memory

Session Memory includes context needed during one active conversation or work session.

Examples:

- the current request;
- temporary formatting preferences;
- files being discussed;
- active calculation inputs;
- temporary assumptions;
- the current editing objective.

Session Memory may be detailed because it supports immediate execution.

It should not automatically become permanent.

## End-of-Session Handling

At the end of important sessions:

1. identify durable decisions;
2. promote approved information to official files;
3. record unresolved assumptions;
4. update current state;
5. allow temporary details to expire.

---

# 10. Temporary Working Memory

Temporary Working Memory includes scratch information used during analysis.

Examples:

- intermediate calculations;
- draft approaches;
- rejected alternatives;
- temporary file paths;
- test values;
- partial summaries;
- unverified hypotheses.

## Temporary Memory Rules

It should:

- remain limited;
- not be treated as fact;
- expire after the task;
- avoid sensitive information where possible;
- not replace documentation.

Intermediate reasoning does not need permanent preservation unless it contains a valuable decision, lesson, or reusable method.

---

# 11. Restricted Memory

Restricted Memory contains highly sensitive information that may require temporary handling but should not be stored as ordinary AI memory.

Examples:

- private financial details;
- identity information;
- confidential customer information;
- private relationship messages;
- security findings;
- sensitive legal information;
- unpublished contracts;
- private health information;
- confidential employee records.

## Restricted Memory Rules

Restricted information should:

- be used only for the approved task;
- be minimized;
- remain project-isolated;
- avoid unnecessary copying;
- be stored in secure authoritative systems;
- expire from temporary AI context when no longer needed;
- not be included in generalized memory.

---

# 12. Prohibited Memory

The following must never be intentionally stored in AI memory:

- passwords;
- API secrets;
- private keys;
- seed phrases;
- recovery codes;
- full payment-card data;
- banking authentication credentials;
- production tokens;
- unencrypted identity documents;
- raw biometric credentials;
- encryption keys;
- hidden access methods;
- malware credentials;
- authentication cookies;
- confidential secrets without a legitimate protected workflow.

## If Prohibited Information Appears

The system should:

1. avoid repeating it;
2. avoid placing it in documents;
3. advise secure storage or rotation when exposed;
4. use only the minimum needed for the immediate authorized task;
5. remove or revoke it where supported;
6. record exposure as an incident when material.

---

# 13. Personal Preference Memory

Personal preferences may be remembered when they improve future interaction.

Examples:

- preferred language;
- desired level of detail;
- decision style;
- design preferences;
- work-device preferences;
- common output formats;
- tone preferences.

## Preference Confidence

Preferences should be classified as:

- Explicit;
- Strongly Repeated;
- Inferred;
- Temporary.

Explicit preferences have higher authority than inferred preferences.

Temporary preferences should expire after the relevant task.

---

# 14. Personal Emotional Context

Emotional context may be relevant during advice or communication tasks.

However, temporary emotions should not become permanent identity labels.

Do not permanently define the Owner as:

- angry;
- insecure;
- jealous;
- depressed;
- impulsive;
- distrustful;

based on a temporary moment.

It is acceptable to remember stable support preferences, such as wanting direct analysis or respectful communication.

---

# 15. Relationship Memory

Relationship context may be stored only when it materially improves ongoing advice and remains appropriate.

Possible stored information:

- relationship identity;
- stated boundaries;
- communication history relevant to recurring advice;
- Owner’s preferred approach;
- important confirmed context.

Avoid permanently storing:

- every private message;
- unnecessary intimate detail;
- speculation about another person;
- temporary emotional interpretations;
- information irrelevant to future support.

Private relationship context should not be used in unrelated projects.

---

# 16. Financial Memory

Exact financial truth should live in approved financial systems, not AI memory.

AI memory may preserve high-level stable constraints, such as:

- protected operational capital is important;
- a certain debt category is high priority;
- unrestricted spending should be avoided.

It should not be the only storage for:

- exact balances;
- account numbers;
- transactions;
- live debts;
- interest;
- profit;
- available cash.

## Financial Freshness Rule

Every exact financial figure should be treated as time-sensitive unless verified from the current ledger.

---

# 17. Customer Memory

Customer data should remain in approved customer systems.

AI memory must not become a hidden CRM.

Customer-specific information may be used temporarily for:

- support;
- service delivery;
- approved personalization;
- issue resolution.

It should not be generalized or retained beyond legitimate need.

---

# 18. Team Member Memory

Stable professional information may be remembered when relevant:

- role;
- project assignment;
- approved responsibilities;
- communication needs;
- relevant skills.

Avoid storing:

- private personal disputes;
- unnecessary family information;
- unrelated private behavior;
- unverified negative judgments;
- confidential performance information outside approved systems.

---

# 19. Agent Memory

Every Agent must define:

- what it may remember;
- source of truth;
- retention period;
- project boundaries;
- sensitivity limits;
- correction process;
- deletion or expiration behavior.

## Agent Memory Defaults

Agents should normally have:

- narrow project context;
- limited persistent memory;
- no credential memory;
- no unrestricted cross-project memory;
- no ability to redefine remembered facts without evidence.

---

# 20. Shared Agent Memory

Shared memory may contain:

- approved organization policies;
- reusable terminology;
- general lessons;
- approved shared Skills;
- stable project identifiers;
- public or internal non-sensitive context.

It should not contain:

- one project’s confidential records;
- private customer data;
- sensitive financial detail;
- unrelated team information;
- restricted personal context.

---

# 21. Skill Memory

A Skill should usually be stateless.

It may use:

- current inputs;
- approved project context;
- temporary execution state.

A Skill should not create permanent memory unless explicitly designed to update:

- a registry;
- a decision log;
- a project file;
- an incident record;
- another approved source of truth.

Skills must not silently remember user data.

---

# 22. Automation Memory

Automations may retain only the state required for correct operation.

Examples:

- last processed record;
- last successful run;
- retry count;
- notification status;
- deduplication key;
- next scheduled action.

Automation state should be:

- documented;
- inspectable;
- resettable;
- backed up where important;
- separated from private conversational memory.

---

# 23. Research Memory

Research findings should be classified as:

- Verified Fact;
- Supported Finding;
- Inference;
- Assumption;
- Opinion;
- Outdated;
- Rejected.

Research should live in:

- reports;
- project research folders;
- source records;
- decision files.

AI memory should not preserve unverified research as permanent fact.

---

# 24. Decision Memory

Approved decisions belong in the Decision Log.

AI memory may remember that a decision exists, but the official record should contain:

- exact wording;
- date;
- owner;
- rationale;
- scope;
- review date;
- status.

Superseded decisions should not remain active in memory.

---

# 25. Incident Memory

Important incidents should be preserved in incident records.

Durable memory may include:

- incident occurred;
- major cause;
- key prevention lesson;
- affected project;
- new control required.

Avoid retaining unnecessary raw sensitive evidence in generalized memory.

---

# 26. Lessons Learned Memory

Reusable lessons may be promoted when:

- the event has been reviewed;
- the lesson is supported by evidence;
- the wording is general enough;
- it improves future work;
- it does not expose unnecessary private information.

Example:

Good shared lesson:

> Final media exports should be checked for image distortion and creative consistency before delivery.

Bad shared lesson:

> A specific person hated the last ten seconds of one video.

---

# 27. Negative Labels and Reputation

Amo OS must avoid creating permanent negative profiles of:

- customers;
- partners;
- team members;
- friends;
- family;
- prospects.

Negative judgments should be:

- evidence-based;
- limited to relevant conduct;
- time-bound where appropriate;
- stored only in legitimate systems;
- open to correction.

A failed task does not permanently define a person as unreliable.

---

# 28. Memory Promotion

Information may move from temporary context into durable memory only after classification.

Promotion workflow:

```text
Information appears
→ Determine relevance
→ Verify or label uncertainty
→ Identify correct memory class
→ Check sensitivity
→ Obtain approval where required
→ Store in authoritative destination
→ Set review or expiration
```

---

# 29. Memory Demotion

Information should be demoted or removed when:

- it is outdated;
- it is no longer relevant;
- it was incorrect;
- a newer source replaces it;
- retention is no longer justified;
- the Owner requests removal;
- a project closes;
- the information creates unnecessary privacy risk.

Demotion may mean:

- permanent memory to archive;
- current state to history;
- active rule to superseded;
- private context to deletion;
- project memory to closed-project archive.

---

# 30. Expiration Rules

Every non-permanent memory class should have an expiration trigger.

Possible triggers:

- end of session;
- task completion;
- project closure;
- deadline passed;
- decision replaced;
- incident closed;
- customer request completed;
- contract ended;
- review date reached;
- access revoked.

Expiration does not always mean deletion.

It may mean:

- archive;
- anonymize;
- stop active use;
- require revalidation;
- remove from Agent context.

---

# 31. Memory Review Frequency

## Permanent Personal Memory

Review when preferences change or at major organizational review points.

## Organizational Memory

Review with policy updates.

## Project Memory

Review at milestones and before deployment.

## Current-State Memory

Review frequently according to volatility.

## Restricted Memory

Review and expire as soon as operational need ends.

## Prohibited Memory

Must not be retained.

---

# 32. Memory Correction

When remembered information is wrong:

1. identify the incorrect memory;
2. verify the corrected fact;
3. update the authoritative source;
4. update active summaries;
5. remove or supersede the old memory;
6. check whether prior decisions were affected.

The system should not continue using known incorrect context.

---

# 33. Conflicting Memory

When two remembered facts conflict:

1. classify the information type;
2. identify the authoritative source;
3. compare dates and approval;
4. preserve uncertainty if unresolved;
5. avoid silently choosing;
6. escalate when the conflict affects money, privacy, security, or project direction.

---

# 34. Cross-Project Memory Boundaries

Project memory should remain separated unless information is explicitly shared.

Cross-project sharing is appropriate for:

- governance;
- reusable Skills;
- design principles;
- general lessons;
- common infrastructure;
- shared components.

Cross-project sharing is inappropriate for:

- customer data;
- private financial records;
- credentials;
- restricted strategies;
- confidential partner information;
- unrelated personal context.

---

# 35. Provider Memory Boundaries

When using multiple AI providers or tools:

- send only relevant context;
- avoid copying full personal history;
- avoid sending Restricted information;
- record important outputs in owner-controlled files;
- do not depend on provider-specific memory;
- remove stale provider context where possible.

Provider memory should never become the sole location of critical knowledge.

---

# 36. Memory Portability

Important durable context should be exportable in standard formats.

Recommended files:

- `01-constitution/USER_PROFILE.md`
- `01-constitution/GOALS_AND_VISION.md`
- `CURRENT_STATE.md`
- `ACTIVE_PROJECTS.md`
- project definition files;
- decision logs;
- Agent specifications;
- Skill specifications;
- lessons learned.

This allows Amo OS to move between:

- devices;
- AI providers;
- repositories;
- tools;
- future platforms.

---

# 37. Memory Minimization

More memory is not always better.

Excessive memory can create:

- distraction;
- privacy risk;
- stale assumptions;
- contradictory instructions;
- higher cost;
- cross-project contamination;
- false confidence.

The system should retain the smallest amount of context that meaningfully improves future work.

---

# 38. Memory Transparency

The Owner should be able to understand:

- what information is remembered;
- why it is remembered;
- where it is stored;
- how it is used;
- how it can be corrected;
- how it can be removed.

Hidden persistent profiling is not acceptable.

---

# 39. Memory Access Control

Memory access should follow role and project scope.

Examples:

- a finance Agent may access approved financial context;
- a design Agent does not need debt information;
- a customer-support Agent does not need private family history;
- a project Agent should not access unrelated confidential projects.

The Chief Agent may coordinate across projects but must still respect sensitivity boundaries.

---

# 40. Memory in Prompts and Logs

Prompts and logs may unintentionally preserve information.

Before including context, evaluate:

- necessity;
- sensitivity;
- recipient tool;
- retention;
- exposure risk;
- whether redaction is possible.

Logs should avoid storing full sensitive payloads when identifiers or summaries are enough.

---

# 41. Memory and Backups

Memory files and project context should be backed up according to classification.

## Backup Requirements

- governance memory: version-controlled and backed up;
- project memory: project archive and repository;
- financial memory: encrypted financial backup;
- Restricted memory: encrypted and access-controlled;
- Prohibited memory: must not be included.

Backups must not turn temporary sensitive information into permanent retention accidentally.

---

# 42. Memory After Project Closure

When a project closes:

Retain:

- final project definition;
- key decisions;
- architecture;
- ownership;
- completion report;
- lessons;
- recovery guide;
- major financial records;
- final Agent and Skill versions.

Expire or remove:

- temporary access;
- active task state;
- unused test data;
- unnecessary customer copies;
- temporary Agent context;
- obsolete credentials.

---

# 43. Memory Deletion Requests

The Owner may request correction or removal of personal memory.

Customer or user deletion requests should follow:

- applicable rights;
- legal retention;
- contractual obligations;
- financial-history requirements;
- backup policy;
- security requirements.

Deletion should be recorded when material.

---

# 44. Memory Incident Conditions

A memory incident occurs when:

- Restricted data are stored in ordinary AI memory;
- one project’s confidential data leak into another;
- outdated memory causes a harmful decision;
- prohibited secrets are preserved;
- private context is exposed to unauthorized roles;
- memory cannot be corrected;
- deleted data continue to influence outputs.

Memory incidents require:

- containment;
- correction;
- access review;
- incident record;
- prevention update.

---

# 45. Memory Classification Matrix

A central file named:

`02-governance/MEMORY_CLASSIFICATION.md`

should eventually contain:

| Information Type | Memory Class | Authoritative Source | Persistent | Review Period | Allowed Roles | Expiration |
|---|---|---|---:|---|---|---|

Example:

| Information Type | Memory Class | Authoritative Source | Persistent | Review Period | Allowed Roles | Expiration |
|---|---|---|---:|---|---|---|
| Communication preference | Permanent Personal | `01-constitution/USER_PROFILE.md` | Yes | As needed | Owner, Chief Agent | Until changed |
| Current cash balance | Current State | Approved ledger | No | Frequent | Owner, Finance | When updated |
| API key | Prohibited | Secret manager | No | N/A | Approved system only | Never in AI memory |
| Project business rules | Project Memory | `BUSINESS_RULES.md` | Yes | Per milestone | Project roles | Project archive |

---

# 46. Memory Review Questions

Before remembering information, ask:

1. Will this remain useful?
2. Is it stable?
3. Is it verified?
4. Is it sensitive?
5. Does it belong in an authoritative file instead?
6. Could it harm the Owner or another person if exposed?
7. Does another project need it?
8. When should it expire?
9. Can it be corrected?
10. Is remembering it better than asking again later?

---

# 47. Final Memory Rule

Amo OS should remember enough to become more capable over time, but not so much that memory becomes unsafe, stale, invasive, or more authoritative than reality.

The final principle is:

> Remember stable value, document operational truth, isolate sensitive context, expire temporary information, and never store secrets as memory.