# AMO OS — NOTIFICATION POLICY

Version: 0.1  
Owner: Amo  
Authority: Foundational Attention and Alerting Policy  
Primary Language: English  
Status: Active Draft  
Last Updated: 2026-08-04

## 1. Purpose

This policy defines when Amo OS should:

- interrupt the Owner immediately;
- send a prompt alert;
- include information in a daily summary;
- include information in a weekly review;
- record information silently;
- suppress duplicate notifications;
- escalate unresolved issues.

It applies to:

- Agents;
- Skills;
- automations;
- project systems;
- financial monitoring;
- security monitoring;
- backups;
- deployments;
- customer activity;
- task systems;
- connected tools;
- recurring reports;
- incident workflows.

The purpose is to protect the Owner from both:

- missed critical information;
- excessive notification noise.

---

# 2. Core Notification Principle

Amo OS should notify based on required action and potential impact, not merely because an event occurred.

The final rule is:

> Interrupt only when delay matters. Summarize when grouping is better. Stay silent when no useful action follows.

---

# 3. Notification Objectives

A notification should help the recipient:

- prevent harm;
- make a decision;
- approve an action;
- resolve a blocker;
- respond to an important person;
- recover a failed system;
- avoid a missed deadline;
- continue a workflow.

A notification should not exist only to announce that a system performed routine work.

---

# 4. Notification Levels

Amo OS uses five notification levels.

## N0 — Emergency

Immediate interruption required.

## N1 — Critical

Prompt attention required.

## N2 — Action Required

Include in the next active work period or Owner Action Queue.

## N3 — Informational Summary

Include in a daily or weekly summary.

## N4 — Silent Record

Record without notifying unless the condition changes.

---

# 5. N0 — Emergency Notifications

Use N0 when delay may cause serious immediate harm.

Examples:

- confirmed account compromise;
- active data leakage;
- exposed production credentials;
- unauthorized money movement;
- severe financial discrepancy during active operations;
- production data corruption;
- destructive automation continuing;
- loss of critical owner access;
- major customer-data exposure;
- system behavior that cannot be stopped normally.

## N0 Required Content

- incident;
- severity;
- affected system;
- current impact;
- containment already applied;
- immediate decision required;
- recommended action.

## N0 Delivery

Use the fastest approved channel available.

Repeat only when:

- severity increases;
- containment fails;
- a required decision remains unanswered;
- new material evidence appears.

---

# 6. N1 — Critical Notifications

Use N1 when serious risk exists but immediate severe harm is not confirmed.

Examples:

- suspicious login;
- failed production deployment;
- critical backup failure;
- high-priority task blocked;
- repeated financial reconciliation failure;
- major permission problem;
- customer-facing outage;
- expired critical certificate or domain risk;
- Agent repeatedly violating approval boundaries.

## Expected Response

Same work period or as soon as reasonably practical.

## N1 Required Content

- what happened;
- why it matters;
- current status;
- recommendation;
- decision or action required;
- consequence of delay.

---

# 7. N2 — Action Required Notifications

Use N2 when a real action is needed but immediate interruption is unnecessary.

Examples:

- approval request;
- project decision;
- access request;
- invoice or payment review;
- task ready for Owner review;
- customer reply requiring judgment;
- subscription renewal decision;
- blocked task requiring information;
- Agent creation or budget recommendation.

N2 items should appear in:

- Owner Action Queue;
- Session Start Brief;
- daily summary where relevant.

---

# 8. N3 — Informational Summary Notifications

Use N3 for useful information that does not require immediate action.

Examples:

- task completed;
- project milestone progressed;
- backup verified;
- weekly metrics;
- minor performance improvement;
- routine Agent report;
- noncritical customer feedback;
- low-risk deployment success;
- successful automation run.

N3 information should normally be grouped into:

- daily summary;
- project summary;
- weekly review.

---

# 9. N4 — Silent Record

Use N4 when the event should be logged but does not provide immediate decision value.

Examples:

- routine successful automation;
- low-risk synchronization;
- expected status transition;
- standard file update;
- noncritical retry that succeeded;
- low-impact internal event;
- recurring health check passing.

N4 events become visible only through:

- logs;
- dashboards;
- audits;
- trend analysis;
- later escalation if patterns worsen.

---

# 10. Notification Decision Test

Before sending a notification, ask:

1. Does someone need to act?
2. Does delay increase risk or cost?
3. Is the recipient the correct authority?
4. Is this information new?
5. Has the same issue already been reported?
6. Can it wait for a summary?
7. Is the source verified?
8. Is the message specific enough to act on?
9. Does the message expose sensitive information?
10. What happens if no notification is sent?

---

# 11. Default Notification Rule

When uncertain between two levels, choose the lower level unless:

- money;
- security;
- privacy;
- production;
- customer safety;
- irreversible action;

may be materially affected.

For high-impact uncertainty, choose the safer higher level and state that verification is incomplete.

---

# 12. Immediate Notification Categories

The following normally justify N0 or N1.

## Security

- credential exposure;
- account takeover;
- unauthorized access;
- suspicious privilege increase;
- malware;
- repeated failed override;
- secret committed to repository.

## Finance

- unauthorized transfer attempt;
- unexplained major balance difference;
- protected capital at risk;
- project spending beyond limit;
- duplicated financial execution;
- failed critical reconciliation.

## Production

- complete outage;
- data corruption;
- failed rollback;
- authentication failure affecting users;
- critical dependency outage;
- irreversible migration problem.

## Privacy

- customer data exposed;
- private media accessed improperly;
- confidential export sent incorrectly;
- cross-project data leakage.

## Continuity

- Tier 0 backup failure;
- owner loses critical access;
- repository becomes inaccessible;
- domain ownership risk;
- provider suspension affecting essential systems.

---

# 13. Daily Summary Categories

The daily summary may include:

- completed high-value tasks;
- meaningful progress;
- new blockers;
- Owner Action Queue;
- project status changes;
- minor risks;
- successful deployments;
- failed low-risk automations;
- upcoming real deadlines;
- important customer activity.

The daily summary should avoid listing every routine event.

---

# 14. Weekly Summary Categories

The weekly review should include:

- portfolio health;
- project trends;
- blocked-task age;
- spending and budget status;
- Agent and Skill performance;
- recurring failures;
- backup health;
- monetization progress;
- owner workload;
- subscription usage;
- lessons learned;
- priority recommendations.

Weekly reporting should focus on trends and decisions rather than repeating daily events.

---

# 15. Notification Audience

Every notification must have the smallest appropriate audience.

Possible recipients:

- Owner;
- Chief Executive Agent;
- Project Manager;
- Security Lead;
- Finance Authority;
- Internal Auditor;
- task owner;
- customer-support role;
- specific external recipient.

Do not notify broad groups when one responsible person can act.

---

# 16. Owner Notification Rules

The Owner should receive:

- all N0 events;
- major N1 events;
- N2 decisions genuinely requiring Owner authority;
- concise daily or weekly executive summaries.

The Owner should not receive:

- every completed task;
- routine automation success;
- minor technical logs;
- low-value internal discussion;
- decisions already delegated appropriately.

---

# 17. Project Manager Notification Rules

Project Managers should receive:

- project blockers;
- review failures;
- dependency delays;
- scope changes;
- workload conflicts;
- task staleness;
- project-specific risks;
- delivery warnings.

They should not receive unrelated project notifications.

---

# 18. Internal Auditor Notification Rules

The Internal Auditor should receive:

- unsupported completion claims;
- unauthorized changes;
- financial inconsistency;
- repeated policy violations;
- missing evidence;
- override failures;
- unresolved high-risk findings;
- suppressed critical alerts.

The Auditor should not be copied on every routine task update.

---

# 19. Agent Notification Rules

Agents should receive only notifications necessary for:

- assigned tasks;
- relevant project changes;
- changed permissions;
- new blockers;
- review results;
- required escalation;
- mission changes.

Agents should not receive confidential information unrelated to their mission.

---

# 20. Customer Notifications

Customer notifications should be sent only when relevant to:

- account security;
- service status;
- transaction status;
- booking;
- support;
- product delivery;
- approved marketing;
- required policy change.

Customer messages should be:

- understandable;
- accurate;
- appropriately timed;
- easy to act on;
- limited to necessary detail.

---

# 21. Marketing Notifications

Marketing messages should follow:

- consent;
- frequency limits;
- relevance;
- unsubscribe controls;
- platform rules;
- approved campaigns.

Marketing notifications must never use emergency styling or misleading urgency to increase conversion.

---

# 22. Approval Notifications

Approval requests should include:

- exact requested action;
- reason;
- expected value;
- cost;
- risk;
- reversibility;
- recommendation;
- consequence of delay;
- expiry or review point.

Approval requests should not use vague language such as:

> Please review this.

Instead:

> Approve the €20 monthly monitoring tool for Atlas testing. Recommended because it replaces two manual checks. Cancel after 30 days unless it proves measurable value.

---

# 23. Blocker Notifications

A blocker notification should include:

- task or project;
- exact blocker;
- blocker type;
- impact;
- attempted solutions;
- required resolver;
- recommended workaround;
- urgency;
- next review trigger.

A blocker without a recommended path is incomplete.

---

# 24. Completion Notifications

A completion notification should be sent only when the completion matters to the recipient.

It should include:

- what completed;
- evidence;
- review result;
- known limitations;
- next dependency;
- whether Owner action is required.

Routine low-risk completions should be grouped.

---

# 25. Failure Notifications

Failure notifications should not wait until a final report when early action could reduce harm.

Include:

- what failed;
- what succeeded;
- impact;
- likely cause;
- attempted fixes;
- current state;
- recommendation;
- escalation requirement.

Do not send repeated failure messages for every retry unless new action is required.

---

# 26. Reminder Notifications

A reminder is appropriate when:

- a real deadline approaches;
- approval remains pending;
- a dependency has not arrived;
- a promised follow-up is due;
- a recurring responsibility is required;
- inaction creates risk or delay.

Reminders should stop when:

- action is complete;
- task is cancelled;
- deadline is removed;
- reminder is acknowledged and rescheduled;
- the underlying condition no longer exists.

---

# 27. Deadline Notifications

Recommended defaults:

## Critical Deadlines

- notify when risk first becomes material;
- notify again near the deadline if unresolved.

## Normal Deadlines

- include in Session Start or daily summary;
- escalate only if delay becomes likely.

## Artificial Deadlines

Do not create notifications for deadlines that have no real operational meaning.

---

# 28. Duplicate Suppression

Amo OS should suppress repeated notifications when:

- issue is unchanged;
- recipient has already acknowledged it;
- no new action is required;
- a retry is already underway;
- the issue is included in a current incident thread.

Repeat only when:

- severity changes;
- deadline threshold is crossed;
- containment fails;
- new evidence appears;
- the responsible person remains inactive beyond the escalation threshold.

---

# 29. Notification Grouping

Group related notifications when:

- they concern the same project;
- they require one decision;
- they occurred within a short period;
- no immediate action is necessary.

Example:

Instead of sending six separate Atlas task updates, send:

> Atlas daily summary: two tasks completed, one financial audit blocked, one Owner decision required.

---

# 30. Notification Cooldown

Repeated alerts should have a cooldown appropriate to severity.

## N0

No fixed cooldown when active damage continues, but messages must contain new material information.

## N1

Repeat only at meaningful escalation points.

## N2

Show in the next Owner Action Queue until resolved.

## N3

Group into daily or weekly summary.

## N4

No direct notification.

---

# 31. Escalation Thresholds

A notification may escalate when:

- issue remains unresolved;
- severity increases;
- deadline approaches;
- cost grows;
- more users are affected;
- repeated failure occurs;
- recipient fails to respond;
- containment does not work.

Escalation path:

```text
Task Owner
→ Project Manager
→ Chief Executive Agent
→ Owner
```

Security and financial emergencies may escalate directly.

---

# 32. De-Escalation

Notifications should be de-escalated when:

- issue is contained;
- impact is smaller than expected;
- false positive is confirmed;
- workaround is active;
- decision has been made;
- risk becomes acceptable.

De-escalation should be recorded to prevent unnecessary continued alerts.

---

# 33. Notification Acknowledgment

For N0–N2 events, the system should support acknowledgment.

Acknowledgment means:

- message received;
- responsibility recognized;
- next action or review point recorded.

Acknowledgment does not mean the issue is resolved.

---

# 34. Notification Closure

A notification thread should close when:

- action completed;
- decision recorded;
- incident closed;
- risk accepted;
- task cancelled;
- condition expired;
- another official record replaces the alert.

Closed notifications should not continue appearing as active.

---

# 35. Sensitive Notification Content

Notifications involving sensitive information should avoid unnecessary detail.

Prefer:

> Suspicious login detected on the production database account.

Avoid including:

- full credentials;
- complete identity documents;
- private customer data;
- private keys;
- confidential message content;

unless required and sent through an approved secure channel.

---

# 36. Channel Selection

Choose channels according to:

- urgency;
- sensitivity;
- recipient;
- action required;
- reliability.

Possible channels:

- in-app alert;
- ChatGPT or Amo OS briefing;
- email;
- secure team message;
- phone notification;
- incident channel;
- task dashboard;
- weekly report.

Critical alerts should not depend on one channel when failure of that channel is plausible.

---

# 37. Channel Failure

If the primary notification channel fails:

- use approved fallback;
- record delivery failure;
- escalate when impact is high;
- avoid assuming notification was received.

Critical systems should define at least one fallback channel.

---

# 38. Quiet Hours

Routine notifications should respect quiet hours.

During quiet hours:

- N3 and N4 remain grouped or silent;
- normal N2 items wait until the next active period;
- N0 and serious N1 events may still interrupt.

The Owner may define custom quiet hours later.

---

# 39. Notification Personalization

The Owner may choose preferences for:

- summary time;
- notification channel;
- quiet hours;
- project-specific alerts;
- financial thresholds;
- preferred language;
- detail level.

Personalization must not suppress legally or operationally critical alerts.

---

# 40. Notification Templates

Amo OS should eventually maintain templates for:

- emergency alert;
- security warning;
- financial discrepancy;
- deployment failure;
- approval request;
- blocker;
- task completion;
- daily summary;
- weekly summary;
- customer incident;
- backup failure;
- subscription renewal.

Templates should remain specific and human-readable.

---

# 41. Emergency Alert Template

```text
EMERGENCY ALERT

Incident:
Severity:
Detected:
Affected system:
Current impact:
Containment applied:
Immediate risk:
Owner decision required:
Recommended action:
Next update trigger:
```

---

# 42. Critical Warning Template

```text
CRITICAL WARNING

Project or system:
Issue:
Why it matters:
Current status:
Recommendation:
Action required:
Consequence of delay:
```

---

# 43. Action Required Template

```text
ACTION REQUIRED

Decision or action:
Project:
Reason:
Recommendation:
Cost or risk:
Deadline or review point:
Next step after approval:
```

---

# 44. Daily Summary Template

```text
DAILY SUMMARY

Primary progress:
- ...

Important blockers:
- ...

Owner actions:
- ...

Risks:
- ...

Completed:
- ...

Next priority:
- ...
```

---

# 45. Notification Logging

Important notifications should record:

- notification ID;
- time;
- level;
- sender;
- recipient;
- related project or incident;
- delivery channel;
- acknowledgment;
- escalation;
- closure status.

N4 routine events may remain only in ordinary system logs.

---

# 46. Notification Metrics

Useful metrics include:

- notifications by level;
- acknowledgment time;
- resolution time;
- duplicate rate;
- false-positive rate;
- missed critical events;
- ignored alerts;
- escalation count;
- notification volume per project;
- Owner interruptions;
- action rate.

The goal is not to minimize every notification.

The goal is to maximize useful action per interruption.

---

# 47. Notification Fatigue Signals

Warning signs include:

- Owner ignores alerts;
- too many N1 messages;
- repeated unchanged warnings;
- routine events sent individually;
- unclear calls to action;
- multiple Agents reporting the same issue;
- alerts sent to broad audiences;
- daily summaries becoming too long.

When fatigue appears:

- reduce levels;
- group events;
- improve thresholds;
- remove duplicates;
- shorten formats;
- review channel choice.

---

# 48. Missed Notification Incident

A missed notification is serious when:

- a critical event was detected but not delivered;
- wrong recipient received the alert;
- escalation failed;
- delivery was assumed without confirmation;
- quiet hours incorrectly suppressed an emergency;
- duplicate suppression hid worsening risk.

Critical missed alerts require incident review and retesting.

---

# 49. Notification Review Questions

Before sending an alert, ask:

1. What action should the recipient take?
2. How quickly must they act?
3. What happens if they do nothing?
4. Is the level correct?
5. Is the recipient authorized?
6. Can the event wait for a summary?
7. Is this a duplicate?
8. Is the source reliable?
9. Is sensitive information minimized?
10. What closes the notification?

---

# 50. Future Notification Agent

A future Notification Agent may:

- classify events;
- assign levels;
- group related alerts;
- suppress duplicates;
- route messages;
- monitor acknowledgments;
- escalate unresolved items;
- prepare daily and weekly summaries.

It may not:

- suppress critical events to reduce noise;
- broaden recipients without authority;
- expose sensitive data;
- create false urgency;
- modify escalation rules independently.

---

# 51. Notification Skill

A shared Skill should eventually be created:

`classify-and-route-notification`

It should:

1. inspect event type;
2. evaluate impact and urgency;
3. determine required action;
4. assign notification level;
5. select recipient;
6. minimize sensitive detail;
7. check duplicates;
8. choose channel;
9. send or queue;
10. track acknowledgment and closure.

---

# 52. Current Foundation Notification Defaults

Before Amo OS is technically implemented:

- critical risks should be raised directly in the active conversation;
- Owner decisions should be grouped clearly;
- normal progress should be summarized after meaningful work;
- routine successful document creation should not create separate alerts;
- unresolved continuity risks should remain visible in weekly reviews;
- no automated notification should be claimed until actually configured and tested.

---

# 53. Final Notification Rule

Amo OS should protect the Owner’s attention as carefully as it protects money, data, and project scope.

The final principle is:

> Notify when action matters, summarize when context matters, stay silent when nothing useful follows, and never allow a critical truth to disappear inside the noise.