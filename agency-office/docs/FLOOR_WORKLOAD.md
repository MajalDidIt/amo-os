# Recorded workload on the building directory

Unlock the Owner Office to see each floor's assigned-case count. The tower's
front band is green for assigned cases and amber for a held execution claim.
The text directory repeats the meaning, so color or WebGL is not required.
Locked or disconnected work is unknown, never reported as zero.

Counts follow current server-calculated seat membership. A Design case in
independent QA counts on QA, not as Design work. Council cases count once on
floor 19, not once per invited CEO. Head-Chef cases count on floor 20. Held
prerequisites appear as waiting on their originating department. Closed and
Stopped work is excluded. These are case counts, not worker attendance,
staff capacity, billable time, or proof that a model is currently computing.

Refresh the work ledger for new cases and handoffs. Existing execution polls
can update recorded claims/stages; this is not a continuous full-ledger feed.
No floor is labeled reserved merely because it has no work: the current
configuration assigns all 18 department floors and both meeting floors.
Reserved-floor configuration remains unfinished, so target 61 remains open.

Verified by `test_floor_workload.mjs`: locked state, scoped QA, council
deduplication, Head-Chef, waiting, Stop and claim distinctions. Disposable
browser `test_floor_workload_browser.js` verifies actual authenticated
Design/Observer handoff to QA, Stop removal and lock clearing. The full
132-test Python suite passes. No live assignments or keys were created.
