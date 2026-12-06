# Office execution-feed disconnect fix

The execution poll previously replaced its status message on failure while
leaving stale Owner dossier controls active. The browser regression test
reproduced this before the fix.

A failed poll now clears private dossier/control content, execution status,
trial state and assignment signals through the existing lock path. A view
epoch also prevents an older ledger response from repopulating that cleared
view. Reopen the Office explicitly to load current work. No mutation is
automatically retried; a lost response does not imply a submitted decision
failed on the server. Inspect current work before deciding what to do next.

Verified in a disposable ledger: feed failure, private-state clearing and
explicit reopen recovery. Full Python suite: 132 passed. This is not yet a
verification of every disconnect path, request timeout or ambiguous write in
the app, so capability 77 remains open. Live work data was not used for the
rehearsal. This checkpoint does not change model routes or seat permissions.

## Lost decision response

The next checkpoint also tests a real Stop committed in the disposable
ledger with its HTTP response deliberately dropped. Network/unreadable-response
failures in the Owner action flow now clear stale controls and report an
unknown decision outcome. Explicit reopen reads the actual Stopped state;
the test counts one write, with no automatic mutation replay. Read failures
use a separate disconnected-read message. Server validation errors retain
their normal corrective message instead of being called a disconnect.

Verified: lost-response recovery, execution-feed disconnect recovery, normal
profile return/correction/QA/Stop browser workflow, and 132 Python tests.
This does not cover every server-error status, request timeout, seat workspace
or peripheral tool UI. Capability 77 remains open.

## HTTP ledger failures

Failed ledger reads now clear stale work for HTTP errors as well as network
failures. The regression test covers 401, 403 and 500, explicit recovery, and
the contrasting real server validation error for an empty brief. Correctable
input errors remain editable. Authentication failures and server errors on
Owner writes also clear stale controls; their result is conservatively
treated as unknown, requiring inspection after reopen rather than replay.

`test_office_http_failure_browser.js` passed in the disposable fixture, as
did the feed-disconnect and committed-Stop/lost-response tests. The full
132-test Python suite passed. These checks do not prove a bounded timeout
for a request that never completes or cover every peripheral action. No
additional capability is checked off solely from this fix.

## Bounded Owner requests

Owner ledger reads/writes and execution-feed polls now have a 15-second
deadline covering response headers and JSON body consumption. Timeout aborts
the browser's request, clears private controls, and requires explicit reopen.
It does not cancel a server transaction or prove that a decision was not
committed. Timed-out writes use the same unknown-outcome guidance as a lost
response; no mutation is retried automatically.

`test_office_request.mjs` uses a real local HTTP server to verify stalled
headers, a stalled JSON body, malformed JSON and retained HTTP status/error.
`test_office_timeout_browser.js` holds an actual ledger fetch, verifies the
timeout clears controls, then verifies explicit reopen recovery. The HTTP,
execution-feed and lost-Stop-response browser regressions also pass.

These deadlines intentionally do not apply to the separately launched local
model-generation probe or every tool, export and seat-workspace request.
Capability 77 remains open for its remaining cross-interface checks.

## Worker seat workspace

Seat inbox, decision and notebook requests now use the same bounded JSON
request helper. Failed inbox reads, authorization failures, server errors,
timeouts and unreadable responses lock the seat and clear its private work.
A transport failure during a submission is reported as an unknown outcome;
the client never replays it. Reenter the seat key and inspect the fresh inbox
before taking another action. Rejected ordinary input remains correctable.

The disposable browser regression `test_seat_disconnect_browser.js` verifies
failed inbox clearing, a real committed handoff with its response dropped,
one write only, and explicit reopen showing the work no longer belongs to
the worker. Existing profile QA and notebook checks are separate regressions.
No live credentials or assignments were used for this test.

Reproduce using the existing disposable browser fixture on port 8767 and
`test_office_disconnect_browser.js`. Its failed-network console message is
intentional. Do not substitute live credentials for the fixed fixture key.
