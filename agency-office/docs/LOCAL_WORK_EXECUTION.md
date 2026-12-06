# Managed local execution

The Owner can set an artifact order's local deadline (5–120 seconds)
and completion-token ceiling (64–4,096). New orders default to 2,048 output
tokens. Existing saved limits are not rewritten; legacy orders without explicit
limits retain their 320-token fallback. Expanded calls above 512 output tokens
use an 8,192-token local context; small/legacy calls keep 4,096. Context is shared
by input and output, so it is not permission to load an entire archive.
The displayed context budget is a ceiling, not measured allocation. A context
selector retains its small budget; if its reservation leaves at most 512 draft
tokens, that draft uses the smaller 4,096 context. Default 2,048-token drafts
retain the expanded window after a selector reservation.
Read-only review advice can return up to 24,000 characters; actual workflow
decision notes remain short and separate. Longer advice never auto-approves or
advances a run. The roster is not a running
process list. **Queued** means the seat has work; **Claim held** means
one worker client holds the exclusive submission lease. Only an
explicit runner invocation starts a model request.

## Run a typed work order

```sh
.venv/bin/python seat_runner.py --inbox
.venv/bin/python seat_runner.py --assignment ASSIGNMENT_ID --submit
```

The runner asks for the seat key without echo, acquires a claim, and
starts a supervised local Qwen request. It gives Ollama the approved
token ceiling, enforces a local time deadline and checks whether its
claim is still authorized while waiting. The completed draft goes to
the Observer, not to approval. Calls without `--submit` are one-shot
advisory drafts. The browser seat workspace also supports manual
artifacts when nobody holds a lease.

The supervised Ollama request subprocess starts with an empty inherited
environment, uses UTF-8 input/output, and disables the Python user site.
The request is sent over stdin; the subprocess needs neither an Owner
session nor a provider key. A real diagnostic child confirmed synthetic
Owner/provider, proxy and Python-path markers are absent. A real local
Qwen call confirmed that a Persian prompt and typed response still work.
This is not a filesystem sandbox or a guarantee about the environment
of the separate Ollama daemon.

## Control and evidence

### Schedule when a typed assignment can start

The Owner can set an optional UTC start in the profile or department
commission form. The Owner API accepts `not_before` on those orders and on
roadmap commissions in `YYYY-MM-DDTHH:MM:SSZ` form. An existing pending order
can be rescheduled with the Owner-only `schedule-work` action, current
revision, and a reason; send `null` to clear the schedule. An active execution
must be canceled before changing its schedule.

The Owner Lobby lists schedule state separately from approval decisions.
The assigned worker may read the brief and notebook before the start but
cannot submit, invoke a tool, append a report, or obtain a model claim.
Prerequisites and department pause still hold scheduled work. The queue
persists in SQLite and is checked when work is requested; the clock and a
resume action never launch a process. This does not enable unattended or
recurring jobs.

- **Cancel execution claim** releases the lease without closing the work
  order. **Reassign worker** or **Reassign QA** moves the current stage to
  a different seat and records why. **Stop run** withdraws the whole
  assignment and records the reason when supplied.
- A new attempt can replace an expired or failed attempt. Old revisions
  and claim secrets cannot commit. One claim wins a concurrent start.
- A completed receipt records the configured model, time on lease, the
  fingerprint of the ledger source packet, runner-reported input and output
  tokens when available, and the committed artifact version. A separate bounded
  context-choice call is included in the totals when it ran; a missing count
  keeps the corresponding total unknown. The usage fields store counts, not
  prompts. These fields are evidence of a submission, not a QA pass or a billing
  attestation. Failed or canceled calls are not covered by completed receipts.
- The supervisor terminates and reaps its own local request process
  when authorization is withdrawn or time is up. Ollama is a separate
  daemon. This does **not** prove that its inference ceased immediately.
- **Verify local generation** sends a short fixed prompt to local Qwen,
  with no assignment data. A model being listed by Ollama is separate
  from observed generation. The generation result is per server launch.

## API

The seat-authenticated `POST /api/agents/v1/execution` takes
`id`, `revision`, and `operation` of `claim`, `check`, or `fail`.
Claim returns a one-time claim secret and the new revision. Check and fail
use that secret; a failure uses a supported category such as `timeout`,
`truncated`, `refused`, or `malformed` (never the raw output).
An execution submission uses the normal decision route, with the
current revision and claim, plus optional `output_tokens`. Only the
shipped runner enforces the fixed local inference route; a seat key cannot
control the behavior of arbitrary binaries on the Mac.

## Evidence

Tested with concurrent SQLite clients, an actually terminated disposable
request process, a browser walkthrough of limits/cancel/reassignment/stop,
and a real local Qwen submission whose output version matched its receipt.
Test keys, jobs and receipts stayed in the disposable ledger.

### Coworker-profile QA advice

The standard advice path compares the pinned name and role exactly before it
consults the model. A mismatch returns the expected and observed values and
explicitly says the other content was not reviewed. It sends no model request
and does not advance, return, or approve the artifact. The independent
reviewer still controls the actual decision.

An opt-in code-level experiment also requires model findings to quote a
verbatim excerpt from a named prose field. Invalid output is unverified;
valid quoting does not guarantee the model's interpretation is correct.
The experimental path is not a CLI default or a production route. Its
calibrated prompt still raised one false issue in a clean English control
over 14 matched Qwen 4B runs. Tester Lab advice remains on its existing
audience-specific path.

### Real Stop measurement — 2026-12-05

On this Mac, with Ollama 0.40.21 and the installed Qwen3.5 4B Q4 model,
the real `seat_runner.py --model-child` generated from a synthetic flower-name
prompt over loopback. A non-canceled control returned 280 tokens in 12.073 s
(12.02 s server duration; cold load included). In the second attempt, the
production supervisor polled a disposable ledger after the actual Owner
`stop` action. No seat or provider keys were issued.

| Measurement | Result |
|---|---|
| Stop committed after request child launch | 1.406 s |
| Child terminated and reaped after Stop commit | 0.004 s, SIGTERM |
| First observation of Ollama request-end log after Stop commit | 0.005 s; HTTP 500, handler duration 1.36 s |
| Stopped claim tried against submission check | Rejected; no artifact committed |

These are one-run observations from this host. Stop cannot be credited with
interrupting a specific GPU operation based on the request-end log. No per-request
GPU telemetry or scheduler-level completion signal was captured; the model may
also remain loaded even after its active request ends. The Stop semantics and
local deadline remain separate from any guarantee of accelerator quiescence.
