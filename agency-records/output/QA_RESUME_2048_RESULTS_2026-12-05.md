# QA resume and Stop verification — 2026-12-05

## Result

The original held task reached **Owner review**, through independent QA, Design
CEO, QA CEO, Delivery, Operations and Head Chef. These are advisory model reviews,
not approval to publish or formal human QA. No automatic edits were made.

- Preview: http://127.0.0.1:49335/office.html?floor=20#recorded-office
- Build: `c46c94445db4`
- Run: `omni-cde43598c540446b95614a5dd98db223`
- Original revision at resume: 9. Original rejected request remains counted.
- Nine cumulative requests; eight accepted results. Six new successful calls.
- Draft version: `d2947a9a2da91d5bb48c55621ca44dc47962c3e3bea228e4fb837133ee994c88`
- Original Design draft and two receipts are unchanged; Design/Observer not rerun.
- All four other pre-existing model jobs are byte-identical to the new snapshot.
- QA acceptance 2,048 tokens only for QA on this expressly resumed run.
  Other seats remain 512. The outgoing token request remains unchanged at 512;
  installed gateway behavior strips it, so neither value is a hard upstream cap.
- Signed one-use subscription proof now binds the effective acceptance ceiling.

## Actual model evidence

| Stage | Reported input/output tokens | Seconds | Result |
|---|---:|---:|---|
| Independent QA | 1205 / 492 | 14.663 | All three criteria pass, exact draft quotes |
| Design CEO | 1727 / 154 | 5.894 | Hold; clarify two phrases, require human review |
| QA CEO | 1937 / 185 | 8.639 | Hold; agrees with two clarifications |
| Delivery manager | 2179 / 156 | 23.002 | Hold; independent QA on any revised text |
| Operations manager | 2402 / 168 | 10.194 | Hold; concurs with Delivery |
| Head Chef | 2641 / 152 | 7.281 | Owner should request edits, QA and human review |

Head Chef's requested changes: step 3 should say “Submit your task brief; Design
drafts the response.” Step 4 should say “Each model dispatch requires a fresh
subscription-only check,” without assigning that check to Amo. The unchanged
draft passed the literal criteria; leadership identified clarity improvements.

## Stop check

Run `omni-2af2390035254a2381bde5e87f2bd699`: new Owner-form one-request armed test.
Explicitly labeled automatic after-dispatch cancellation, not a manual click
during inference. The same Engine Stop path was invoked after transport dispatch.

- Request authorized: 09:07:23.091337 UTC.
- Request dispatched: 09:07:23.156451 UTC.
- Armed Stop: 09:07:23.157215 UTC.
- Final: Stopped, one request, zero accepted results, no artifact, no next stages.
- Process-local transport verification: request_dispatched true;
  transport_terminated true; local_thread_alive false.
- Later read reconfirmed no result commits. Upstream execution cancellation and
  quota refunds remain unproven and are not promised.
- This uses the fourth supervised Owner task slot; the existing daily limit was
  not increased. Resuming the held task did not create another source or slot.

## Safety and verification

Fresh read-only OmniRoute UI checks before each of seven new dispatches:
one Codex connection/account, Pro Lite; Allow paid credits false; Extra credits
Off; account tier Default; global mode none; 5h and Weekly Short controls On;
quota pools Available. Weekly usage showed 69%; 5h quantity was unreported.
Selected-connection header, model route, usage and fallback/retry rules were
validated by the existing transport. No settings or keys were changed.
These are subscription-only controls, not an independently reconciled invoice.

API flags: paid_calls_allowed false; media_enabled false. Creator Studio remains
inactive. Live office PID 4097 unchanged; live ledger SHA256 remains:
`3d7cb14597f545acbcb4d5e1bc13d7cc6299a47bf1bb98fa7db656565695864a`.

Private snapshot retained at `.omniroute-v48-runtime/before-qa-resume-2048.sqlite`,
mode 0600. Existing snapshots and archives retained. No Git operations.

Tests: 307 Python tests ran, four opt-in skipped; seven Node suites passed.
RED/GREEN coverage includes resumed identity/receipt preservation, wrong source
or revision, idempotency, ceiling boundaries, proof binding, armed Stop, and
holding immediately if QA correction plus leadership cannot fit the call budget.
Independent review found upstream-limit, task-identity, audit-label and budget
details; these were corrected before real calls. Real UI showed active Stop and
readable QA/CEO/manager/Head Chef cards; final Head Chef card selected.

Source-only archive: `amo-office-qa-resume-2048-review-source.zip`, 264 approved
files plus manifest. Every manifest hash and the dedicated export credential
signatures passed. The broader runtime content-rejection regex also flags normal
source identifiers/assignments and synthetic tests; it is not an export secret
scanner. Signature checks cannot prove the absence of every possible secret.

## Remaining limitations / next decision

Formal human review is pending. No new draft was commissioned: implementing the
two proposed edits and rechecking that new version would require a separately
approved task/budget. No publishing, spending, permissions or media actions.
The Stop result is an armed-dispatch test, not a manual in-flight UI-click result.

Ruling: retained the existing isolated source workspace instead of creating Git
worktrees, consistent with the requested preview boundary. The tradeoff is that
rollback relies on preserved source packages and snapshots rather than commits.
