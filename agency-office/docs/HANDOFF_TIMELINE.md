# Read a work handoff without guessing

Open the Robot Office, unlock the Owner panel, then expand **Handoff
timeline** inside a work dossier. The artifact and its independent QA
receipt remain separate: the timeline tells you how work moved, not
whether every claim in it is correct.

Each new trail entry has a server-recorded time, actor, previous/current
stage and current artifact version where one exists. Worker and reviewer
actions use their authenticated seat IDs. An Owner-triggered action is
attributed to Amo even when a legacy description says “CEO assigned.”
Legacy local model workers are labeled as legacy workers, not new seat IDs.
Automatic prerequisite release is labeled “Owner acceptance rule.”

## Reading the clock

- The visible UTC time is the absolute record. “Two minutes ago” is relative
  to the device clock when this view was rendered. Refresh for new events.
- Records remain in append order, including events within the same second.
- “Ahead of this device clock” flags an apparent clock difference rather
  than presenting a negative age as normal.
- Old entries without metadata show **Time not recorded** and **Actor not
  recorded**. Reading or opening them does not backfill dates or guess who
  performed the action. The original text remains available.
- This is a local receipt timestamp, not a trusted external clock, proof of
  model execution, tamper-proof audit log or measurement of time spent working.

The first expansion shows the latest eight records in chronological order.
**Show earlier records** reveals eight more and moves keyboard focus to the
first revealed record. Enter opens the timeline; Tab reaches its controls.
The layout also supports the 390px mobile view.

## Owner checks

1. Compare the actor and artifact version with the QA receipt.
2. Read returns before assuming a later submission was accepted.
3. Use Stop for the current run when needed. A logged Stop is not proof
   that a separate model daemon immediately stopped computing.
4. Erase the Owner key to clear private dossiers and their timelines.

The timeline is Owner-only in this release. Seat inboxes keep their existing
scoped latest-handoff view; no cross-floor history grant is added.

## Repeatable checks

Use the existing project environment to run the full Python unittest suite
and `node test_handoff_timeline.mjs`. Start `browser_fixture.py` on port 8767,
then run `test_handoff_timeline_browser.js` in Playwright. That rehearsal
uses a temporary ledger; never substitute a real Owner key or live port.
The browser test checks actual stored worker/Stop events, visible UTC time,
old unknown timestamps, pagination/focus, narrow layout and lock clearing.
