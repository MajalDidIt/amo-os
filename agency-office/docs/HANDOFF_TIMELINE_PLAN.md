# Recorded handoff timeline — capability 75

Within the approved office rebuild, use the existing Python/SQLite ledger
and no-build JavaScript dossier. No new services, keys or permissions.

Design choice: preserve the plain-text trail and attach server-recorded
metadata to new entries in the same transaction. Reconstructing old times
from artifact timestamps would imply evidence we do not have; replacing the
entire ledger with a new event system adds unnecessary migration risk.

The Owner dossier gets a chronological timeline with actor, stage change,
artifact version where present, relative age and visible absolute UTC time.
Older entries without metadata remain visible as time/actor not recorded.
Long histories show recent entries first with an explicit reveal-earlier
control; relative ages are measured at render, not claimed as live polling.
No additional cross-seat history access is introduced.

Implementation and acceptance:

1. Add failing ledger tests for create, worker, Observer, QA return, corrected
   submission, CEO/council/Head-Chef/Owner, Stop, generic and legacy history.
2. Record metadata where a successful event is appended. Rejected operations
   must not leave a history event. Old records must not be backfilled.
3. Add pure time/order tests and browser checks for rendered event fields,
   unknown old dates, pagination, keyboard access and narrow-screen layout.
4. Run the entire Python suite and existing dossier/browser flows. Verify
   against a disposable ledger; keep the live ledger hash unchanged.
5. Package, safely reload only when idle, verify served build and live locked
   view. Mark capability 75 only after its evidence is complete.

This is a local audit aid, not a tamper-proof log, clock synchronization
service, worker uptime metric, execution timer or new approval grant.
