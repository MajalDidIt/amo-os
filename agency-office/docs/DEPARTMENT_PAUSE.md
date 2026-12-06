# Department model-claim pause — live build, Owner acceptance pending

The Owner desk can pause or resume one of the 18 configured departments with
an explicit reason. A pause is a local model-claim gate, not a change to the
organization, seat credentials, or human review authority.

## Behavior

- The Owner-only `department-pause` action writes a section-level state and
  cancels every currently claimed model execution in that section in the same
  SQLite write transaction. Each affected run keeps its artifact, trail and
  cancellation receipt, receives a new revision, and loses the old claim
  digest. A late submission or check using the former revision/ticket fails.
- A worker can still read its scoped inbox and assignment notebook. Observer
  and independent QA review of an existing artifact remain available.
- A new `agent-execution` claim for a paused section fails before a model
  request starts. Other departments remain independently claimable.
- `department-resume` reopens the gate; it does not start a model, reanimate
  a canceled claim, issue a key, or reassign work. A worker must explicitly
  claim the current revision again.
- The Owner `list` response contains all department states. The seat inbox
  includes its home department state. The Owner Lobby hides the control until
  its authenticated list response includes this feature and clears it on
  lock or a denied Owner mutation.

The operation does not prove that the separate Ollama daemon stops its
inference immediately when a client claim is canceled. That remains an open
measurement gate. An ambiguous HTTP response should be reconciled by
refreshing the Owner desk before another attempt; the UI does not retry a
mutation automatically.

## Verification and activation

`test_execution_work.py` covers active-claim cancellation, stale-ticket
rejection, scoped inbox and notebook retention, continued Observer/QA review,
other-floor claimability and explicit resume. `test_department_pause_browser.js`
uses a disposable listener and ledger to cover the Owner UI, denial of a new
claim, mobile width and fail-closed 403 handling. The full Python suite and
existing Owner Lobby regressions must remain green.

On 2026-12-05 the prior Owner process was absent. The normal offline launcher
started build `58ef2ce76298` on `127.0.0.1:8766`; its reported build matched
the source build including `department_control.py`. The locked live page loaded
without JavaScript errors, showed 18 reused council seats, and hid the Owner
control until authentication. The live ledger SHA-256 remained
`3d7cb14597f545acbcb4d5e1bc13d7cc6299a47bf1bb98fa7db656565695864a`.
Before launch, a private, integrity-checked SQLite snapshot was taken at
`../output/amo-office-ledger-before-activation-2026-12-05.sqlite` with backup
SHA-256 `27acd0777138db02b3f15be49f5bcbf3edefd990ac5077c1073e0a0d33700b00`.
The subsequent authority-precedence update restarted the same local-only launcher
on build `86262190ad1c`; live and source IDs matched, and the ledger checksum
remained unchanged.

No live Owner key was read or used in this verification. The authenticated
pause/resume path against the real ledger and Owner acceptance remain
unverified. Capability 93 stays open until those checks; disposable tests do
not change the live ledger, issue keys, or prove immediate Ollama cancellation.
