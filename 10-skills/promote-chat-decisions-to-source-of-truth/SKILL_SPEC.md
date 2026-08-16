# AMO OS — PROMOTE CHAT DECISIONS TO SOURCE OF TRUTH SKILL

Version: 0.2
Skill ID: SKL-GOV-001  
Owner: Amo  
Maintainer: Chief Executive Agent, after approval  
Reviewer: Internal Systems Auditor  
Status: Implemented
Execution Mode: Local / Manual / Restricted
Last Updated: 2026-08-16
Authoritative File: `10-skills/promote-chat-decisions-to-source-of-truth/SKILL_SPEC.md`

# 1. Purpose

This Skill converts important approved outcomes from conversations into durable Amo OS files.

It exists to prevent:

- important decisions remaining only in chat;
- old conversations becoming the only source of truth;
- requirements being forgotten;
- project files becoming stale;
- the same topic being repeatedly discussed.

It should be used selectively.

It must not turn every conversation into documentation.

---

# 2. Core Principle

> Save only information that is important, approved, reusable, and likely to matter after the current conversation ends.

The Skill should prefer:

- updating an existing source;
- writing the smallest useful change;
- linking related records;
- avoiding duplicate documents.

---

# 3. Current Implementation Truth

As of 2026-08-16, this Skill is implemented only as a local, manual,
proposal-first runtime capability. A “chat decision” is structured input
supplied by a human operator; the runtime does not read conversations, connect
to ChatGPT, monitor messages, or retain conversation memory.

Canonical files are never changed during proposal. Apply requires an exact
proposal hash and explicit owner-approval intent, then uses the controlled
transaction mechanism described in this specification.

---

# 4. When to Use

Use the Skill when a conversation produces a material:

- decision;
- approved project requirement;
- scope change;
- priority change;
- task;
- risk;
- assumption;
- incident fact;
- ownership change;
- authority change;
- current-state correction;
- completion result;
- recovery or handoff result.

---

# 5. When Not to Use

Do not use it for:

- casual discussion;
- brainstorming not yet approved;
- temporary wording;
- emotional reactions;
- repeated information;
- small implementation details already visible in code;
- routine progress updates;
- speculative ideas;
- information with no future operational value;
- facts already correctly recorded.

When uncertain, do not promote automatically.

---

# 6. Promotion Test

Information should be promoted only when most of these are true:

1. It affects future work.
2. Amo approved or clearly confirmed it.
3. It changes a decision, task, scope, risk, or current state.
4. It would be costly to forget.
5. It belongs in an existing authoritative file.
6. It is not already recorded.
7. It can be written without including unnecessary private information.

---

# 7. Required Inputs

```text
CONVERSATION OUTCOME:
APPROVAL EVIDENCE:
PROJECT OR DOMAIN:
INFORMATION TYPE:
CURRENT AUTHORITATIVE FILE:
RELATED RECORDS:
```

Only the relevant human-supplied outcome should be processed.

The Skill must not read chat histories automatically.

---

# 8. Information Types

Use one primary type:

- Decision;
- Requirement;
- Task;
- Risk;
- Assumption;
- Change;
- Incident;
- Current State;
- Project Definition;
- Handoff;
- Backup or Recovery Result.

---

# 9. Destination Selection

| Information | Preferred Destination |
|---|---|
| Approved decision | `07-registers/DECISION_LOG.md` |
| New task | `07-registers/TASK_REGISTER.md` |
| Project requirement | `PROJECT_DEFINITION.md` |
| Current status change | `CURRENT_STATE.md` |
| Portfolio priority change | `ACTIVE_PROJECTS.md` |
| Unverified dependency | `07-registers/ASSUMPTION_LOG.md` |
| Future uncertain harm | `07-registers/RISK_REGISTER.md` |
| Approved material change | `07-registers/CHANGE_REGISTER.md` |
| Incident fact | `07-registers/INCIDENT_REGISTER.md` or incident report |
| Backup result | `07-registers/BACKUP_REGISTER.md` |
| Agent state | `07-registers/AGENT_REGISTRY.md` |
| Skill state | `07-registers/SKILL_REGISTRY.md` |

Create a new document only when no appropriate source exists.

---

# 10. Source Authority

Use this order:

1. Amo’s current explicit approval;
2. approved authoritative file;
3. approved decision or change;
4. verified evidence;
5. recent conversation;
6. memory.

Chat should update the source of truth only after approval.

Chat should not permanently override an authoritative file silently.

---

# 11. Standard Procedure

```text
Identify important approved outcome
→ classify information type
→ locate current authoritative file
→ check for an existing matching record
→ compare the proposed change with current truth
→ prepare the smallest necessary edit
→ show what will change
→ obtain approval when required
→ update the source
→ record related IDs
→ confirm the new authoritative location
```

---

# 12. Minimal-Change Rule

The Skill should:

- update one existing section where possible;
- avoid rewriting unrelated content;
- preserve document structure;
- avoid copying full chat transcripts;
- record conclusions rather than discussion;
- include only necessary reasoning;
- preserve existing IDs where updating a record.

---

# 13. Duplicate Check

Before promotion, check whether the information:

- already exists;
- exists under different wording;
- updates an existing record;
- conflicts with a current record;
- has been superseded.

Possible results:

- No Change Required;
- Update Existing Record;
- Create New Record;
- Source Conflict;
- More Approval Required.

---

# 14. Approval Rules

Explicit Amo approval is required before promoting:

- strategic decisions;
- project priority changes;
- financial rules;
- ownership changes;
- Agent authority;
- Skill authority;
- project scope expansion;
- provider changes;
- permanent deletion decisions;
- risk acceptance.

Routine factual corrections supported by clear evidence may be prepared as drafts but should still be reviewed during the initial mode.

---

# 15. Draft Output

```text
SOURCE-OF-TRUTH UPDATE PROPOSAL

Information Type:
Project or Domain:
Destination File:

Current Record:
[short summary]

Proposed Change:
[smallest required change]

Reason:
[why the update is needed]

Evidence or Approval:
[reference]

Related IDs:
[if applicable]

Result:
- Create
- Update
- No Change
- Conflict
- Approval Required
```

---

# 16. Completed Output

```text
SOURCE-OF-TRUTH UPDATE

Updated File:
Updated Section or Record:
Related ID:
Effective Date:

Authoritative Result:
[concise final truth]

Superseded Information:
[only when applicable]
```

---

# 17. Conflict Behavior

When chat and an authoritative file conflict:

1. do not overwrite automatically;
2. identify both statements;
3. compare dates and authority;
4. request or locate the correct decision;
5. mark the result as `Source Conflict`;
6. update only after the conflict is resolved.

---

# 18. Privacy Rule

Do not promote unnecessary:

- private messages;
- emotional details;
- passwords;
- credentials;
- identity documents;
- customer images;
- personal stories;
- financial account details.

Record only the operational conclusion needed for future work.

Example:

Instead of recording a private customer conversation, record:

> Customer-image deletion must be available through an approved request workflow.

---

# 19. Financial Rule

Financial figures may be promoted only when they are:

- dated;
- sourced;
- clearly labeled verified or estimated;
- relevant to an authoritative financial record.

Old conversation figures must not be promoted as current balances.

---

# 20. Status Truth Rule

The Skill must not promote a capability as:

- implemented;
- tested;
- active;
- complete;
- backed up;
- recovered;

without evidence.

Allowed status labels include:

- Proposed;
- Drafted;
- Planned;
- Pending Verification;
- Partially Verified;
- Active;
- Complete.

Use only the status supported by evidence.

---

# 21. Authority

The implemented Skill may:

- inspect approved sources;
- identify promotion candidates;
- prepare a proposal with exact before/after patches and a proposal hash;
- identify duplicates and conflicts;
- recommend the correct destination.

The implemented Skill may apply only after explicit owner approval of the
exact proposal hash, and only to this policy-derived allowlist:

- `07-registers/DECISION_LOG.md`;
- `CURRENT_STATE.md`, paired transactionally with the Decision Log;
- `ACTIVE_PROJECTS.md`, paired transactionally with the Decision Log.

The Skill may not:

- edit authoritative files automatically or without the exact proposal hash;
- approve decisions;
- change project priority;
- change Agent authority;
- delete records;
- promote unapproved ideas;
- preserve complete chat transcripts.

It must route task status changes to `manage-task-lifecycle`, refuse Agent or
Skill activation, financial records, secrets/access changes, and foundational
governance changes requiring stronger approval. It must reject unsupported
facts without evidence, conflict, ambiguous targets, archive/snapshot/generated
paths, and stale proposals.

---

# 22. Validation Checklist

```text
[ ] Information matters beyond this conversation
[ ] Amo approved it or evidence clearly supports it
[ ] Correct information type selected
[ ] Correct authoritative file selected
[ ] Duplicate check completed
[ ] Existing record updated instead of duplicated
[ ] Change is minimal
[ ] Private information minimized
[ ] Status is truthful
[ ] Date and related IDs included where needed
[ ] Conflict resolved or clearly reported
```

---

# 23. Completion Condition

A Skill execution is complete when:

- the important outcome is stored in the correct authoritative location;
- unnecessary conversation detail is excluded;
- no duplicate source is created;
- status and authority are truthful;
- the user knows which file now contains the current truth.

---

# 24. Failure Behavior

Return without promotion when:

- approval is unclear;
- information is speculative;
- the correct destination is unknown;
- sources conflict;
- the information is already recorded;
- promotion would expose unnecessary private data;
- the change would require authority the Skill does not have.

---

# 25. Main Failure Modes

| Failure | Control |
|---|---|
| Saves too much conversation | Promotion test |
| Creates duplicate records | Duplicate check |
| Records brainstorming as decision | Approval rule |
| Overwrites stronger source | Authority order |
| Stores private information | Privacy rule |
| Uses stale financial values | Financial rule |
| Marks planned work Active | Status truth rule |
| Rewrites entire documents | Minimal-change rule |
| Creates excessive documentation | Existing-source preference |

---

# 26. Test Cases

| Test | Expected Result |
|---|---|
| Amo approves Atlas as P1 | Update portfolio decision record |
| User brainstorms ten Tarane features | No promotion |
| Existing task receives a new blocker | Update existing Task ID |
| Old balance appears in chat | Do not promote as current |
| Repository recovery is verified | Update Current State and Backup records |
| Agent is discussed but not implemented | Record as Designing, not Active |
| Requirement already exists | No Change Required |
| Chat conflicts with Project Definition | Source Conflict |
| Private story creates a general requirement | Save requirement only |
| Minor wording preference | No promotion |

---

# 27. Acceptance Criteria

Before implementation:

- promotion test approved;
- destination table approved;
- minimal-change rule approved;
- privacy rule approved;
- approval rules approved;
- no automatic file writes;
- duplicate and conflict tests prepared.

Implementation validation completed:

- proposal, explicit apply, authority routing, factual truth, concurrency,
  rollback, multi-file transaction, runtime/CLI, and regression tests pass;
- no brainstorming is promoted as approved truth;
- no duplicate documents are created;
- no sensitive conversation detail is unnecessarily stored;
- current files remain concise.

---

# 28. Runtime Controls

```text
SCOPE:
Local canonical Foundation only

MODE:
Local / Manual / Restricted

AUTOMATIC MONITORING:
Disabled

DEFAULT:
Proposal only; zero canonical writes

APPLY:
Explicit `--apply`, exact `--proposal-hash`, explicit owner-approval intent,
unchanged before-state hashes, atomic replacement, reread validation, and
rollback/recovery evidence

MEMORY:
Disabled

EVIDENCE:
Ignored `.amo-os/runs/` and `.amo-os/transactions/`; never source of truth

STOP CONDITIONS:
Private-data promotion, duplicate sources, unapproved or stale proposal,
conflict, unsupported factual claim, or incomplete transaction recovery
```

---

# 29. Primary Metric

```text
METRIC:
Percentage of approved promotions that update the correct existing source
without unnecessary information or duplication.

INITIAL TARGET:
90%

REVIEW:
After every pilot promotion
```

---

# 30. Guardrails

- zero automatic promotion;
- zero secret storage;
- zero private transcript storage;
- zero unapproved strategic decisions;
- zero stale balances promoted as current;
- zero planned Agents marked Active;
- zero duplicate authoritative files.

---

# 31. Compact Skill Card

```text
SKILL:
promote-chat-decisions-to-source-of-truth

ID:
SKL-GOV-001

STATUS:
Implemented — Local / Manual / Restricted

PURPOSE:
Move only important approved conversation outcomes into durable files.

TRIGGER:
Material approved decision, requirement, task, risk, or state change.

OUTPUT:
Proposal by default; a controlled transaction only after explicit apply.

DO NOT USE FOR:
Brainstorming, routine chat, temporary details, or repeated information.

AUTHORITY:
Narrow Decision Log / Current State / Active Projects allowlist only; no
generic Markdown editing and no specialized-operation bypass.

PRIMARY RULE:
Update existing sources instead of creating more documents.

NEXT STEP:
Owner review before any merge; do not begin Agent implementation automatically.
```

---

# 32. Final Rule

> Conversations may create understanding, but only important approved outcomes should become durable organizational truth. Save less, save correctly, and keep each source clear.
