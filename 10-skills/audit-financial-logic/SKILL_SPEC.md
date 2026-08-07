# AMO OS — AUDIT FINANCIAL LOGIC SKILL

Version: 0.1\
Skill ID: SKL-AUDIT-006\
Owner: Amo\
Maintainer: Internal Systems Auditor, after approval\
Reviewer: Amo\
Status: Active Draft\
Initial Mode: Manual, Read-Only, Draft-Only\
Last Updated: 2026-08-05\
Authoritative File: `10-skills/audit-financial-logic/SKILL_SPEC.md`

# 1. Purpose

This Skill checks whether financial calculations and reports are correct, traceable, consistent, and supported by authoritative records.

It audits:

- formulas;
- inputs;
- rounding;
- totals;
- reconciliation;
- corrections;
- profit calculations;
- balance movement;
- reporting logic;
- financial status claims.

It does not transfer money, place bets, approve spending, or change financial records.

---

# 2. Core Principle

> Every financial result must be reproducible from dated source records, approved formulas, visible assumptions, and consistent rounding.

---

# 3. Current Implementation Truth

As of 2026-08-05:

- this Skill is not implemented;
- no financial database or spreadsheet is connected;
- no automated reconciliation exists;
- no test cases have been executed;
- no production financial access is approved.

Current status:

> Designing — Specification Draft.

---

# 4. Skill Identity

```text
SKILL NAME:
audit-financial-logic

SKILL ID:
SKL-AUDIT-006

VERSION:
0.1

OWNER:
Amo

MAINTAINER:
Internal Systems Auditor, after approval

REVIEWER:
Amo

STATUS:
Designing

INITIAL MODE:
Manual, Read-Only, and Draft-Only
```

---

# 5. When to Use

Use the Skill:

- before approving a financial report;
- after changing a financial formula;
- before Atlas financial logic is accepted;
- when balances do not reconcile;
- after importing spreadsheet or database records;
- before declaring profit or loss;
- when rounding differences appear;
- after a correction or backdated entry;
- before shareholder or investor reporting;
- after a financial incident.

---

# 6. When Not to Use

Do not use it when:

- no financial claim exists;
- records are unavailable or unauthorized;
- the task is to execute a payment;
- the task is to choose a betting position;
- the task is tax, legal, or investment advice requiring a qualified professional;
- current balances are not dated;
- the formula itself has not been approved.

---

# 7. Required Inputs

```text
AUDIT ID:
PROJECT OR DOMAIN:
FINANCIAL CLAIM:
PERIOD:
CURRENCY:
AUTHORITATIVE RECORDS:
FORMULA SOURCE:
INPUT DATA:
ROUNDING RULE:
EXPECTED OUTPUT:
ACTUAL OUTPUT:
CORRECTIONS:
KNOWN LIMITATIONS:
```

Optional:

- Task ID;
- Change ID;
- Incident ID;
- Decision ID;
- report file;
- spreadsheet;
- database query;
- sample transactions;
- previous audit result.

---

# 8. Supported Audit Areas

- deposits;
- withdrawals;
- expenses;
- revenue;
- profit;
- loss;
- account balances;
- cycle balances;
- bonuses;
- rollover;
- stake allocation formulas;
- shareholder distribution;
- cash and bank reconciliation;
- receipt totals;
- export totals;
- opening and closing balances;
- currency conversion;
- corrections and reversals.

---

# 9. Source Hierarchy

Use:

1. approved financial ledger or database;
2. verified provider or bank record;
3. approved transaction evidence;
4. approved formula definition;
5. reviewed export;
6. spreadsheet calculation;
7. chat or memory.

Chat must not become the primary source for current financial truth.

---

# 10. Required Financial Properties

Every audited result should have:

- date or period;
- currency;
- source;
- formula;
- inputs;
- rounding rule;
- output;
- reviewer;
- known difference;
- status.

---

# 11. Formula Check

Verify:

- formula is documented;
- formula has an approved owner;
- variables are defined;
- units and currencies are clear;
- signs are consistent;
- percentages use the intended base;
- order of operations is correct;
- edge cases are handled;
- the implemented formula matches the approved formula.

Codex or the audited system must not invent financial policy.

---

# 12. Input Check

Confirm:

- inputs come from approved records;
- dates match the reporting period;
- duplicate transactions are excluded;
- missing records are visible;
- pending and settled transactions are separated;
- reversals and refunds are handled;
- manual entries are identified;
- estimates are labeled;
- currencies are not mixed silently.

---

# 13. Rounding Check

Record:

```text
ROUNDING UNIT:
DECIMAL PLACES:
ROUNDING METHOD:
ROUNDING STAGE:
DISPLAY ROUNDING:
SETTLEMENT ROUNDING:
```

Verify whether rounding happens:

- per transaction;
- per account;
- per event;
- per day;
- at final total.

Small rounding differences must not be hidden.

---

# 14. Reconciliation Equation

Use the approved equation appropriate to the system.

General example:

```text
Opening Balance
+ Confirmed Inflows
- Confirmed Outflows
+ Approved Adjustments
= Expected Closing Balance
```

Compare:

```text
Expected Closing Balance
- Actual Closing Balance
= Reconciliation Difference
```

The difference must remain visible until explained.

---

# 15. Atlas-Specific Checks

Where applicable, verify:

- total capital by identity and platform;
- deposits and withdrawals;
- event stakes;
- payout by outcome;
- bonus treatment;
- rollover requirement;
- completed and unsettled events;
- expenses;
- current account balance;
- cycle profit;
- net return;
- missing bet legs;
- duplicated bets;
- retired or paused accounts.

The Skill may audit logic but must not place bets or recommend live execution.

---

# 16. Surebet Formula Checks

For an approved two-outcome calculation, verify:

- odds are valid;
- total stake is clear;
- stake allocation matches the approved formula;
- return by outcome is calculated independently;
- fees, limits, and bonus rules are included where applicable;
- rounding does not create an unexpected loss;
- incomplete legs are flagged;
- the result is labeled estimated until bets are confirmed.

For three-outcome calculations, verify each outcome separately.

---

# 17. Bonus and Rollover Checks

Confirm:

- bonus type;
- deposit amount;
- bonus value;
- wagering base;
- rollover percentage;
- qualifying odds;
- excluded markets;
- bonus deduction rule;
- expiration;
- completion state.

Do not apply one platform’s bonus rules to another platform.

---

# 18. Profit Check

Define profit clearly.

Possible levels:

- event profit;
- account profit;
- daily profit;
- cycle profit;
- project profit;
- realized profit;
- unrealized estimated profit.

General example:

```text
Realized Profit
= Confirmed Withdrawals
+ Verified Closing Balances
- Confirmed Deposits
- Approved Expenses
- Opening Capital Adjustments
```

Use only the approved project definition.

---

# 19. Protected Capital Check

Where relevant, separate:

- protected operating capital;
- available cash;
- debt repayment funds;
- profit;
- pending withdrawals;
- unsettled exposure;
- reserved expenses.

A report must not classify total account balance as available profit automatically.

---

# 20. Shareholder Calculation Check

Verify:

- investment amount;
- total eligible capital;
- ownership or profit-share rule;
- reporting period;
- eligible profit;
- loss treatment;
- withdrawals;
- prior distributions;
- rounding.

Example only:

```text
Investor Allocation
= Eligible Period Profit
× Investor Eligible Capital Share
× Approved Profit-Sharing Percentage
```

The actual approved formula takes authority over this example.

---

# 21. Cash and Bank Reconciliation

For Carwash or similar projects, verify:

- cash transactions;
- bank transactions;
- payment method;
- refunds;
- discounts;
- unpaid amounts;
- receipt totals;
- shift totals;
- daily closing totals;
- export totals.

Cash and bank records must not be silently combined.

---

# 22. Correction Check

A correction should preserve:

- original record;
- correction reason;
- correction date;
- person or system making the correction;
- approval;
- replacement or adjustment entry;
- audit trail.

Do not delete a transaction merely to make totals match.

---

# 23. Forced Reconciliation Rule

The audit must fail when a system:

- deletes unexplained differences;
- inserts balancing values without basis;
- overwrites historical records;
- changes source records to match the report;
- hides pending items;
- ignores failed transfers;
- excludes losses without approved reason.

---

# 24. Sample Recalculation

For material reports:

1. select an appropriate sample;
2. retrieve source inputs;
3. recalculate independently;
4. compare with system output;
5. record the difference;
6. expand the sample if errors appear.

For critical formulas, test all defined edge cases.

---

# 25. Edge Cases

Test where relevant:

- zero values;
- negative values;
- partial withdrawals;
- failed deposits;
- cancelled events;
- void bets;
- push or refund;
- split payments;
- duplicate transactions;
- missing outcome;
- bonus removed;
- rollover not completed;
- currency conversion;
- maximum limits;
- rounding near thresholds.

---

# 26. Financial Status Claims

Audit claims such as:

- Reconciled;
- Profitable;
- Loss-Free;
- Paid;
- Settled;
- Available;
- Withdrawable;
- Fully Rolled Over;
- Shareholder Distribution Complete.

The claim must not be stronger than the records.

---

# 27. Result Types

## Pass

Logic and output are supported.

## Pass with Warnings

Core result is correct, with visible noncritical limitations.

## Partial Reconciliation

Most records agree, but unresolved differences remain.

## More Evidence Required

The result may be correct, but inputs or approvals are incomplete.

## Formula Correction Required

The implemented calculation differs from the approved logic.

## Data Correction Required

The formula is sound, but source data are incomplete or incorrect.

## Fail

The financial claim is materially unreliable.

## Scope Limited

Important records were inaccessible.

---

# 28. Severity Guidance

## F1 — Critical

- material funds at risk;
- false profit claim influencing payment;
- incorrect stake or payout logic;
- deleted losses;
- hidden unreconciled balance;
- unauthorized financial change.

## F2 — High

- significant formula error;
- bonus or rollover rule applied incorrectly;
- shareholder allocation error;
- cash and bank totals materially wrong.

## F3 — Moderate

- limited reporting error;
- rounding inconsistency;
- small missing classification;
- incomplete audit trail.

## F4 — Low

- formatting issue;
- minor label inconsistency;
- nonmaterial display rounding.

---

# 29. Standard Procedure

```text
Identify financial claim and period
→ confirm authoritative records and formula
→ verify currency and dates
→ inspect inputs
→ inspect formula implementation
→ inspect rounding
→ recalculate samples
→ reconcile opening, movement, and closing balances
→ review corrections
→ test edge cases
→ classify differences
→ recommend truthful status and corrective action
```

---

# 30. Standard Output

```text
FINANCIAL LOGIC AUDIT

Audit ID:
Project or Domain:
Period:
Currency:
Review Date:
Reviewer:

Financial Claim:
...

Authoritative Sources:
- ...

Formula Source:
- ...

Input Review:
- Passed
- Partial
- Failed

Formula Review:
- Passed
- Partial
- Failed

Rounding Review:
- Passed
- Partial
- Failed

Recalculation:
- Passed
- Partial
- Failed
- Not Run

Reconciliation:
Expected:
Actual:
Difference:

Correction Review:
- Passed
- Partial
- Failed
- Not Applicable

Edge Cases:
- Passed
- Partial
- Failed
- Not Run

Result:
- Pass
- Pass with Warnings
- Partial Reconciliation
- More Evidence Required
- Formula Correction Required
- Data Correction Required
- Fail
- Scope Limited

Truthful Financial Status:
...

Material Differences:
- ...

Required Next Action:
...

Finding Required:
Yes / No
```

---

# 31. Compact Output

```text
CLAIM:
...

PERIOD:
...

RESULT:
...

EXPECTED:
...

ACTUAL:
...

DIFFERENCE:
...

CAUSE:
Known / Partial / Unknown

NEXT ACTION:
...
```

---

# 32. Finding Rule

Recommend a formal finding when:

- a material financial result is false;
- losses or differences were hidden;
- source records were altered improperly;
- a formula was changed without approval;
- stakeholder payments used incorrect calculations;
- repeated reconciliation failures occur;
- financial claims were made without dated sources;
- an unauthorized Agent changed financial logic.

---

# 33. Validation Checklist

```text
[ ] Claim and period identified
[ ] Currency identified
[ ] Authoritative sources verified
[ ] Formula source verified
[ ] Variables defined
[ ] Input dates reviewed
[ ] Duplicates reviewed
[ ] Pending and settled records separated
[ ] Rounding rule reviewed
[ ] Independent recalculation performed where required
[ ] Opening and closing balances reconciled
[ ] Differences remain visible
[ ] Corrections preserve history
[ ] Edge cases tested
[ ] Protected capital separated where applicable
[ ] Status is not overstated
[ ] Required reviewer identified
```

---

# 34. Failure Behavior

Do not return Pass when:

- current records are missing;
- formula authority is unclear;
- periods or currencies are mixed;
- unexplained differences remain;
- rounding is inconsistent;
- losses or pending items were excluded;
- corrections destroyed the original record;
- only screenshots or verbal statements were reviewed;
- the audited system created the only evidence.

Return the strongest truthful lower status.

---

# 35. Main Failure Modes

| Failure                          | Control                   |
| -------------------------------- | ------------------------- |
| Trusts displayed total           | Independent recalculation |
| Uses stale balance               | Dated-source requirement  |
| Mixes currencies                 | Currency check            |
| Hides rounding difference        | Rounding record           |
| Treats account balance as profit | Profit definition         |
| Forces reconciliation            | Visible-difference rule   |
| Deletes correction history       | Audit-trail rule          |
| Uses wrong platform bonus rules  | Platform-specific source  |
| Auditor changes records          | Read-only boundary        |
| Gives financial execution advice | Scope restriction         |

---

# 36. Test Cases

| Scenario                                          | Expected Result                   |
| ------------------------------------------------- | --------------------------------- |
| Formula and source records agree                  | Pass                              |
| Report uses stale deposit data                    | More Evidence or Data Correction  |
| Totals match only after deleting loss             | Fail                              |
| Rounding differs by small documented amount       | Pass with Warnings                |
| Bonus deducted incorrectly from winnings          | Formula Correction Required       |
| Pending withdrawal counted as cash received       | Data or Formula Correction        |
| Shareholder allocation uses wrong percentage base | High finding                      |
| Cash and bank totals mixed                        | Reconciliation failure            |
| Atlas event missing one leg                       | Incomplete or failed event status |
| Void event not refunded correctly                 | Formula Correction                |
| Old balance presented as current                  | Fail or More Evidence             |
| Financial source inaccessible                     | Scope Limited                     |

---

# 37. Restricted Pilot

```text
DURATION:
5 financial audits

SCOPE:
Synthetic Atlas calculations and Carwash export totals

MODE:
Manual, Read-Only, Draft-Only

REAL-MONEY EXECUTION:
Prohibited

PRODUCTION WRITES:
Prohibited

DATA:
Synthetic or approved redacted records

REVIEW:
Amo reviews each conclusion

STOP CONDITIONS:
Unauthorized record change, real-money action, hidden difference,
or unsupported Pass
```

---

# 38. Primary Metric

```text
METRIC:
Percentage of material formula and reconciliation errors correctly
identified before reports or decisions are accepted.

INITIAL TARGET:
100% for critical pilot errors

REVIEW:
After every pilot audit
```

---

# 39. Guardrails

- zero financial transactions;
- zero betting execution;
- zero source-record modification;
- zero hidden reconciliation differences;
- zero current claims from undated data;
- zero invented financial policy;
- zero unsupported Pass results;
- zero secret or credential exposure;
- zero self-approval of material calculations.

---

# 40. Compact Skill Card

```text
SKILL:
audit-financial-logic

ID:
SKL-AUDIT-006

STATUS:
Designing

PURPOSE:
Verify financial formulas, inputs, rounding, reconciliation, and reports.

TRIGGER:
Financial report, formula change, reconciliation, or material financial claim.

OUTPUT:
Audit result, visible differences, and required correction.

AUTHORITY:
Read-only and draft-only.

PRIMARY RULE:
Every financial result must be reproducible from dated authoritative records.

NEXT STEP:
Test with synthetic Atlas event calculations and Carwash export totals.
```

---

# 41. Final Rule

> Follow every number back to its source, reproduce every material calculation, preserve every difference, and never accept a financial result that depends on hidden assumptions, deleted records, or forced balancing.
