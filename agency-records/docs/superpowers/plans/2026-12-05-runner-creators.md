# OmniRoute runner and Creator Studio implementation plan

> Execute inline with Superpowers executing-plans, TDD and final independent
> review. Owner explicitly approved implementation and testing in this chat.

Goal: actual bounded subscription-only advisory handoffs and Stop, plus inert
creator rules in a separate v48 candidate.
Architecture: same Python Office, verified network broker, private isolated
ledger; one request at a time; versioned advisory records never forge formal QA.
Spec: docs/superpowers/specs/2026-12-05-omniroute-runner-creators-design.md.
Tech: Python stdlib HTTP/SQLite/threading/HMAC, existing Keychain broker and JS UI.

## Global constraints

Preserve live8766, v47 source/runtime and ZIPs. No Git, installs, paid calls,
extra credits, media generation or persistent hooks. No provider secret in
prompts, browser, ledger, source ZIP, argv or logs. Fixed synthetic English task.
At most ten main text requests plus one Stop-test request; no client retries.

## Review focus

Forged client approvals cannot issue internal execution tickets.
Stale source revision and Stop cannot accept late replies.
Single-use billing proofs must bind exact job/nonce/seat/model and expire.
Creator config must reject secrets and never grant model/tool authority.
Offline fixtures must not masquerade as real inference evidence.

### Task 1 — private workflow and creator rule records

Files: create omni_task_runner.py, creator_studio.py and focused test files in
output/amo-office-runner-v48-source; retain existing broker and Office controls.

- [ ] Copy v47 source; snapshot its ledger into separate private runtime.
- [ ] Write and run failing tests for source-bound runs, stage order, call
  budgets, wrong/stale revision, Stop/late reply, creator validation/secrets.
- [ ] Implement versioned advisory records and inert validated creator rules.
- [ ] Run focused tests and existing Python suite. No Git commit per Owner.

### Task 2 — verified, cancelable gateway transport

Files: subscription_transport.py, billing_proof.py, test_subscription_transport.py.
Interface: engine calls transport(seat,messages,schema,active,on_dispatched),
returns sanitized content, model, selected connection, usage and elapsed time.

- [ ] Failing tests: no/stale/forged/replayed proof, wrong route, redirect,
  deadline, malformed/missing usage, Stop before send and late reply.
- [ ] Implement fixed /v1/chat/completions over TrustedTunnelConnection, fresh
  keys from server-side resolver, default tier, one connection, no redirects.
- [ ] Implement private signed single-use operator proof, not an HTTP approval
  flag. Live read-only dashboard observations are checked per dispatch by the
  operator; no management credentials are imported or new authority granted.
- [ ] Stop closes owned transport; observe termination separately from upstream.
- [ ] Run focused and full tests.

### Task 3 — Owner UI, endpoints and isolated launcher

Files: runner_preview.py, runner-view.js, creator-view.js; modify candidate
server static allowlist/build identity, office.html and owner export allowlist.

- [ ] Failing HTTP tests for Owner-only start/status/Stop/config, wrong origin,
  replay/stale revisions, no media execution and hidden source/private files.
- [ ] Implement UI for actual artifacts, grounded QA, manager/Head Chef advice,
  route/usage receipts, policy holds, Stop and creator rule CRUD without secrets.
- [ ] Launch49335 on a new private SQLite snapshot; retain49334 unchanged.
- [ ] Test actual browser interactions and full regression suite.

### Task 4 — bounded real demonstration and handoff

- [ ] Independently review code before real calls; fix important findings with
  regression tests, no paid test calls from reviewers or test discovery.
- [ ] For each real dispatch, observe live subscription account/default tier,
  extra credits Off, quota controls and available quota; sign proof for the
  exact pending nonce. If verification fails, hold and report instead of calling.
- [ ] Execute Design/Observer/QA/CEOs/Delivery/Ops/Head Chef, at most one grounded
  correction. Preserve formal human-QA requirement and end at Owner review.
- [ ] Separate one-call Stop rehearsal; verify dispatch, local closure, no
  committed late reply/no subsequent call. Do not promise upstream quota refund.
- [ ] Verify Creator Studio edit UI with inert example, media Off, secret scan,
  source package, live ledger hash/PID unchanged. Record exact limitations.

## Progress / rulings

Owner approved design and direct implementation, with no paid/media calls.
Ruling: no additional generic planning checkpoint; execute the approved scope.
Ruling: live billing verification is operator-observed, per-dispatch and signed
out of band. There is no authenticated read-only policy API available to this
app without importing management authority. Missing proof holds, never falls back.
Ruling: existing header pin is not a hard no-fallback guarantee. Proof requires
the sole active Codex account and response telemetry must match it with zero
fallback/retry counts; additional/unknown accounts hold the run before dispatch.
Ruling: autonomous model recommendations remain advisory; canonical QA/Owner
approvals are not synthesized. No added roles, floors, tools or access grants.

## Final execution evidence

Implemented in the separate v48 source/runtime and loopback49335. Eight real
subscription requests completed the full advisory chain and reached Owner
review; independent QA found no issues on the actual Design version. Separate
one-call Stop rehearsal was stopped after observed HTTP dispatch: local socket
closed, thread terminated, no artifact/receipt committed and no next call.
Creator Studio saved and reloaded one inactive Design/QA rule; media stayed Off.
Independent review findings were fixed and re-reviewed before dispatch.
Final 284 Python tests:280pass,4opt-in skip; six Node checks pass.
Source package254approvedfiles, manifest/credential comparison passed.
Live PID4097/ledger hash and v46/v47 archives unchanged; v47 PID51901 unchanged.
Only v48 restarted for final frontend fixes, with no replay of spent demo slots.

Outcome details and limitations: output/OMNIROUTE_V48_RUNNER_RESULTS.md.
Boundary: no upstream cancellation/refund proof, no independent cash invoice,
no exhaustive malformed-network/deadline fault campaign, no quality/load benchmark.
Fresh operator verification is mandatory before any future separately approved
dispatch. This is not unattended or production-ready execution.
