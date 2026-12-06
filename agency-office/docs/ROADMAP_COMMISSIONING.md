# Commissioning council follow-ups

The Owner can turn an accepted roadmap item into a local, typed work
order. Use the existing Department Studio and independent-review stages
as the single execution workflow. A free-form duplicate task system would
lose the per-department source checks. Automatically starting orders on
roadmap acceptance would skip the Owner's choice of seats and approval of
source facts.

The Head-Chef can propose up to five items from invited departments.
An item may depend on earlier items in that same proposal. The Owner sees
these dependencies before accepting the plan. Accepting still creates
planning records only. Give a follow-up an exact published template,
approved facts, a worker, an independent QA worker and, optionally, a due
date. A department without a published local template remains planning-only.

An item can have one current attempt. A successor with an unfinished
prerequisite is recorded but not available to the worker or any other
seat. The Owner must accept the live, independently reviewed artifact and
confirm the item's acceptance check. Only then can that version satisfy a
dependency. Release queues future work; it neither runs a model nor gives a
new permission. The successor receives a version reference, not the
predecessor's private source packet.

Stop operates on the same ledger as commission. A stopped prerequisite
stays unsatisfied and can be recommissioned; prior attempts are preserved.
The Owner can return a linked deliverable with a reason and a revised
acceptance condition. The accepted roadmap wording stays visible beside the
revision. Due dates are cues based on the Mac's date, never authority.

No background scheduler, external accounts, spending, publishing,
production writes, new privileges, Git changes, or shared credentials.

## Verification plan

1. Prove the Head-Chef can name only previous items from the same
   proposal, and the Owner accepts planning metadata without starting work.
2. Exercise the live SQLite transitions with real scoped seat keys on a
   disposable ledger. Wrong template, concurrent commission, direct claim,
   missing acceptance, stale revision, stopped dependency, revised check,
   and two-prerequisite release are separate acceptance checks.
3. Use the Owner and Head-Chef browser views against a disposable server.
   Verify commissioning, waiting, due-date cue, linked dossiers, exact
   acceptance and visible release. Recheck the separate office and
   keyboard/mobile layout.
4. Run the package and live-serving checks. Keep the existing live ledger
   byte-identical.

## Use it

1. In the Consultant Room, each invited CEO records a position. When
   recording the recommendation, the Head-Chef may select preceding
   roadmap items as prerequisites. The Owner accepts the plan in the
   work dossier.
2. In the Lobby's **Accepted roadmap**, choose **Commission follow-up**.
   Enter the seats and source facts, and optionally a due date. A due date
   does not release or start work.
3. Use **Open linked work** to inspect the floor, responsible seat and
   dossier. At Owner review, use **Accept linked work** only after you
   confirm the current, independently reviewed version. To return it,
   keep a decision note and enter what the acceptance check should say
   next. The original check remains in the history.
4. Refresh the Lobby inbox after a decision in the separate Tower window.
   **Waiting for prerequisites** becomes **Commissioned** only when
   each prerequisite has an accepted artifact. Then the assigned worker
   can claim the job. The dependency list shows its accepted version
   rather than importing another department's source material.

## Implementation evidence

- `test_roadmap_work.py` tests real SQLite transactions, seat permissions,
  exact-version acceptance, stop and recommission, overdue behavior,
  attempt conflicts and model context projection.
- `test_roadmap_browser.js` proved a Research predecessor blocked an
  Operations order; returning artifact v1 left Operations held, accepting
  reviewed v2 released it with the v2 fingerprint, and no model auto-started.
  The pending-decision and held queues were shown separately. Verified
  the 375px commissioning dialog and the desktop/mobile layout.
- A disposable local Qwen run omitted punctuation from the approved failure
  route. The deterministic QA boundary rejected the first draft. The
  runner now copies only the contract's exact-match fields from approved
  facts and asks Qwen to supply the remaining fields. A corrected real
  run passed the exact checks and advanced through independent QA to the
  Section CEO. It was not automatically accepted.

This is a local rehearsal, not production activation. No live seat keys,
business work orders, connector permissions, schedules or paid calls were
created. No Foundation documents were changed.
