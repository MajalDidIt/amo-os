# Try the Office without touching production

The rehearsal is at `http://127.0.0.1:8767/`. It runs build
`33dd2b23dbc4` from the verified v36 source ZIP with a fresh disposable
ledger and outbound network blocked. The production Office is on port 8766.
Use **only** the fixture unlock value in `browser_fixture.py` on port 8767.
Don't enter the live Owner key, customer data, or real credentials.

1. **Owner decisions:** Open the Owner desk. Find Mina's draft, its
   independent QA result, and the Head-Chef recommendation. Find Nora's
   council discussion and check that the missing evidence is visible.
2. **Scheduled work:** Find Arin's UTC start. It should read **Waiting for
   start time**. Pause Design with a rehearsal reason, then confirm **Department
   paused**. Resume it and confirm the future date still holds it.
3. **Separate Robot Office:** Open the tower, unlock it independently,
   and filter to **Harbor Pilot**. The different project's Owner decision
   must still exist in the full console. Visit floors 19 and 20 to check
   the council and single Head-Chef identity.
4. **Stop:** Find Sam's practice job and use **Stop run** with a reason.
   Refresh and check the recorded status and reason. This step is safe
   only in the disposable rehearsal.

## What to judge

- Can you find the next Owner decision before exploring the tower?
- Do you understand within a glance what is scheduled, paused or waiting
  for someone else?
- Can you tell the project filter apart from the global decision queue?
- Is the separate Office clear enough that you can locate a seat and a
  specific run without needing a tour of the UI?

Browser verification covered 390px and 1440px lobby layouts, locked access,
the seeded cards, 20 floor addresses, council and Head-Chef counts, project
filter scope, and visible Stop for the practice run. Test decisions were not
committed in the review walkthrough. The screenshot shows that the tower
entry receives stronger visual emphasis than the Owner desk; the Owner's
visual acceptance and full accessibility review remain open.

To relaunch after closing, extract the v36 source ZIP into a new temporary
directory, then run `amo-owner-walkthrough.py` with that directory under the
same local-only rehearsal policy. The script checks the archive's file hashes
before importing it and uses the disposable fixture, never the live ledger.
