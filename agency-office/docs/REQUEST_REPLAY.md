# Transactional request replay — local pilot

An optional `request_id` (canonical UUIDv4) binds a supported mutating request
to the authenticated principal and its exact canonical JSON payload. The Office
stores the response receipt in the same SQLite transaction as the write.
Repeating that principal, ID and payload returns the original JSON receipt
without reapplying the operation—even after an assignment moves stages or the
server restarts. Reusing the ID with a changed payload is rejected. Two
simultaneous attempts serialize through the existing SQLite write lock.

| Principal | Supported actions with `request_id` |
| --- | --- |
| Authenticated seat | `agent-decision` |
| Owner | `profile-start`, `work-start`, `tower-start`, `assign`, `trial-start`, `trial-record`, `trial-exclude`, `roadmap-commission`, `stop`, `tower-next`, `tower-return`, `build-profile`, `test-profile`, `handoff`, `close`, `mentor`, `reassign-work`, `cancel-execution` |

The original response echoes `request_id`, and replay returns that same
receipt. A failed operation does not reserve the ID. An unauthenticated or
revoked seat key cannot read a cached receipt. Seat keys are not stored in
receipts; principal is the authenticated seat ID. Owner key issue/rotation,
execution claims, connector grants and other actions are **not** replayable
through this contract: supplying `request_id` to them is rejected. This avoids
durably caching one-time credentials or claim tokens.

The Robot Office Owner forms, seat decision form, roadmap follow-up dialog and
matched-trial ballot generate UUIDv4 IDs for their supported writes. They do
**not** automatically retry after an unknown response. An ambiguous write
keeps its exact payload and ID only in the current tab's memory, blocks fresh
submissions in that surface, and offers **Recover original receipt**. The
button explicitly resends the original request once with the current Owner or
seat credential; the server returns the prior receipt if it committed, or
applies it once if it had not. **Dismiss after inspecting** clears the pending
request locally; it does not change the ledger. The roadmap dialog stays open
until the Owner recovers, dismisses, or chooses **Lock desk and keep recovery**.
Locking hides private fields; the uncertain request can be recovered after
unlocking and refreshing the inbox. The Tester Lab board keeps its recovery
notice across lock/unlock and a board refresh, while hiding private cases when
locked. Closing or reloading the tab still loses this in-memory recovery state.
Generating a *new* ID for
the same commission or ballot is a new request and can duplicate an action.
The client also holds the exact ID while a request is still in flight, so
locking before the response arrives does not discard an ambiguous result.
One Tester Lab write at a time is permitted across its ballot and exclusion
forms. A definitive 4xx response, including a rejected Owner key, is not
presented as an unknown outcome; a transport failure or 5xx remains uncertain.

The receipt table is part of the local ledger and snapshots. It retains
responses, which can include Owner-supplied work-order text, until a future
retention policy is designed; do not treat it as a place for secrets. It is
not an external exactly-once guarantee, and does not make email, publishing,
spending or other external effects safe to retry. Those remain unconnected
and separately approval-gated.

## Verification

`test_request_replay.py` exercises durable Owner and seat receipts, one-run
concurrency, stage changes, closed-run replay, conflicting IDs, failed-attempt
reuse, rejection on credential operations and actual loopback HTTP replay.
`test_replay_client_browser.js` submits one Owner profile and one worker
decision through the real UI on a disposable ledger, repeats their captured
HTTP requests, and checks that one run/version/transition remains.
`test_office_lost_decision_browser.js` and `test_seat_disconnect_browser.js`
commit a write then drop its response, verify no automatic replay, reopen the
workspace and use one explicit same-ID recovery. `test_roadmap_browser.js` and
`test_matched_browser.js` also commit a write, drop the response, verify fresh
submission is blocked, lock and reopen without exposing private work, and
explicitly recover with the original ID before continuing their full workflow.
They also hold the committed response until after the Owner locks, test a
second ballot action is disabled, and verify a real 403 does not show recovery.

Further recovery work remains: safe behavior across page refresh, persistent
retention/cleanup of receipts, and reconciliation with any future external
effects. No silent retry should occur.
