# Isolated OmniRoute runner and Creator Studio — design for approval

Status: Owner approved implementation and bounded test in chat, 2026-12-05.

## Outcome and authority

Build an actual, bounded task runner in a separately named candidate derived
from v47. Demonstrate a synthetic English coworker-profile draft, independent
model QA, portfolio consultation and Head Chef recommendation. Test stopping an
in-flight request. Preserve live Office port 8766, its ledger and original ZIPs.
Keep the current v47 preview as a rollback/reference; use a separate runtime
snapshot for this execution candidate. No Git, installs or public deployment.

The user's request authorizes this specific text-model demonstration using
existing subscription quota, but forbids extra credits and paid calls. It does
not remove Owner approvals, permit agents to approve their own work, authorize
new tools, private customer-data transfers, publishing or spending.

## Approaches

Recommended: extend the existing Python server-side credential broker and
assignment/revision/Stop controls. Keep one task runner, not separate independent
agent daemons. Run one bounded HTTP request at a time through the verified SSH
peer, using each role's associated key.

A separate autonomous agent service is not recommended: it would duplicate the
ledger, credentials, stop controls and approval authority. Direct browser-held
provider keys are rejected because they expose credentials and cannot enforce
the required server-side boundaries. No new orchestration product is needed.

## Demonstration route

| Step | Existing seat | Exact route | Result |
| --- | --- | --- | --- |
| Design draft | design/worker-9 | codex/gpt-5.6-luna | Versioned profile from synthetic approved name, role and brief |
| Source check | design/observer | codex/gpt-6.1-terra | Grounded source/format findings |
| Independent QA | qa/worker-9 | codex/gpt-6-luna | Exact-quote findings against the actual artifact |
| Department advice | design/ceo and qa/ceo | codex/gpt-6.1-sol | Separate department recommendations, not Owner approval |
| Portfolio advice | office/portfolio-delivery and office/portfolio-operations | codex/gpt-6.2-sol | Recommendations from their relevant teams' evidence |
| Synthesis | office/head-chef | codex/gpt-6.2-sol | Resolve conflicts, identify holds and present a decision to Owner |

Eight calls for a clean pass. Allow at most one Design correction plus QA
recheck, only for grounded findings; cap the main demonstration at ten calls.
Growth is not affected by this Design/QA task and is not called. A separate
Stop rehearsal is limited to one additional Design request. No automatic
retry after timeout, missing usage, protocol failure, route mismatch or quota
failure. No repeated attempts merely to obtain a passing verdict.

The existing profile runner treats model QA as advisory and says human QA is
required. Preserve that boundary: show the actual model review and manager
handoffs in a visibly marked execution/advisory record, but do not forge a
formal QA approval or bypass the source workflow's human review gates. The
Head Chef may recommend HOLD. Canonical Owner promotion is never automatic.

## Execution and billing controls

1. Owner starts only this approved synthetic task. Bind an internal run ticket
   to source run ID, source revision, exact artifact version, allowed seats,
   routes, data class, call budget and expiration. No request-body flag can
   manufacture approval. No blanket activation of 220 agents.
2. Resolve credentials only in the trusted server/broker. Provider keys never
   enter worker prompts, browser assets, logs, notebooks or artifacts. Keep
   the independent private Owner credential and Office seat credentials.
3. Before execution, verify the live Codex OAuth subscription connection,
   exact approved connection, default service tier, paid-credit opt-in Off,
   quota controls and available quota. No service/policy changes are authorized.
   If billing or routing verification is unavailable/stale, HOLD before dispatch.
4. Request exact provider/model and approved connection only. Reject combos,
   auto routes, arbitrary endpoints, redirects, provider/account fallbacks,
   paid tiers and retries. Verify actual gateway enforcement rather than
   assuming a request header alone provides strict pinning.
5. The installed v3.8.54 source shows explicit paid-credit opt-in and separate
   quota filtering controls. The live UI currently has extra credits Off and
   default tier; that alone is not a permanent guarantee about remote state.
   Implementation must establish a current, auditable fail-closed guard or
   leave the real demonstration blocked, without substituting fake results.
6. Permit only synthetic text. Request bounded input/output and a per-call
   deadline, one call at a time, with a ten-minute overall ticket. Requested
   token limits are not claimed as guaranteed billable-token ceilings until
   confirmed by the actual transport. Record reported tokens/usage honestly.
7. Treat returned model text as untrusted data; validate the expected schema,
   quote grounding, approved facts and response route before committing.
   Models cannot execute code, tools or filesystem actions through this runner.
8. Recheck Stop, pause, ticket expiration and source revision before dispatch,
   between stages and immediately before commit. Revoked or stale work cannot
   advance. Never hold a SQLite write lock while waiting for a model.
9. Stop terminates the owned local request process/transport and cancels future
   stages. Report local cancellation separately from upstream cancellation;
   an upstream server may continue and consume subscription quota after disconnect.

## Visible execution panel

Reuse the Office's existing design system and standalone office window.
Display the actual artifact, version, stage, responsible seat, requested route,
model-reported route, evidence/findings, timing, available usage and error/hold
reason. Distinguish queued, dispatched, running, reviewed, held, stopped and
failed states. Keep an Owner Stop button available throughout. Label offline
fixtures and real gateway outputs differently. Provide final evidence to the
Owner without claiming a passing model identity or quality from catalog labels.

## Creator Studio section

Add one separate section in the isolated Office, using existing Design/Content
seats rather than silently creating new agents or floors. It is a rule/routing
registry in this phase, not authorization to generate media.

Each creator rule has: name, existing seat or Unassigned, task capability,
instructions, approved model reference, permitted inputs, output requirements,
QA reviewer, allowed tools, limits and approval status. Store non-secret
configuration in the isolated ledger; use protected credential references only.
Unknown capability or billing must remain Unknown, not inferred from a name.

Seed metadata for the eight existing dedicated media-image records, keeping
their generation disabled. The protected source inventory is
`/Users/amomajal/.omniroute/keys/media-image-2026-12-05.json`; do not modify it,
export it, display its keys or copy them into the task ledger.

Known route names: codex/gpt-6.1-sol-image, codex/gpt-5.6-sol-image,
codex/gpt-5.6-terra-image, codex/gpt-5.6-luna-image, codex/gpt-image-2.5-flare,
codex/gpt-image-2.5-sunburst, codex/gpt-image-2.6-sunburst, codex/gpt-image-2.
The saved local report records successful PNG generation, not a fresh quality
or billing benchmark. The installed image registry explicitly maps hosted
Sol/Terra/Luna image aliases to a shared image engine; do not treat eight labels
as eight independently proven engines. Choose one primary route per capability,
and do not silently run all eight or allow fallback.

Separate capability states for image generation, image editing, image QA,
storyboarding and video rendering/editing. Image generation does not establish
vision, editing or video ability. No default live route is chosen yet. New
provider/model entries may be registered as Unverified, without importing keys.
Actual credential connection or paid testing requires its own Owner action.

The prior video report records two timeouts and no playable video. Show video
as Not ready/Unverified; do not activate the saved video service or imply it can
edit video. Do not retry those ten-minute jobs or satisfy any share/unlock prompt.
Local editing/rendering tools are a distinct capability and remain unassigned
until selected and tested. No image or video generation is part of this phase.

## Acceptance and tests

- Unit and HTTP tests for forged approval, wrong seat/model/endpoint, stale
  source/version, expired ticket, exhausted call budget, quota/billing guard
  failure, missing/changed credentials, redirect, timeout, malformed output,
  missing usage, grounded QA and late reply after Stop.
- Synthetic offline tests clearly labeled; no test discovery makes real model
  calls or prints real secrets. Run the existing full regression suite.
- Real approved text run: retain exact Design artifact, actual independent QA
  result, department/portfolio recommendations and Head Chef's Owner-facing
  recommendation/hold, with route and usage receipts. A blocked or failed model
  stage must be reported honestly rather than fabricated or silently skipped.
- In-flight Stop rehearsal: verify dispatch occurred, local request termination,
  no later output commitment and no subsequent stage. Upstream termination and
  quota refund are explicitly unproven unless separately observed.
- Browser: show actual current artifact and handoffs, Stop behavior and creator
  rule creation/editing with server-side validation. Creator entries stay inert.
- Verify no credential appears in source, web assets, logs, receipts, ledger
  exports or review ZIP. Keep protected files unmodified.
- Verify live PID/port and ledger fingerprint unchanged:
  `3d7cb14597f545acbcb4d5e1bc13d7cc6299a47bf1bb98fa7db656565695864a`.

## Approval needed

Approve this bounded server-side runner and synthetic subscription-quota
demonstration, plus the inactive Creator Studio registry above. This does not
approve any paid inference, extra-credit setting, media generation, new agent
authority, live deployment or automatic next phase. Design review is required
by the selected Superpowers workflow before implementation.

Sources: current v47 code and connection receipts; current live provider UI;
installed OmniRoute 3.8.54 source; protected media inventory metadata and its
saved local test report. Upstream project identity verified at
https://github.com/cheaper-inference/OmniRoute. Installed source observations
must not be represented as independent proof of the VPS binary's behavior.

## Read-only preflight completed

Independent builder check found no important unanswered planning questions;
Owner approval is still pending. All eight existing image credentials freshly
authenticated GET /v1/models through the verified SSH peer and listed their
assigned image route. This made zero generation calls and saved no credentials.
It does not establish image billing, quality, editing or video capability.
The provider's Edit dialog confirmed paid-credit opt-in Off and Default service
tier; the dialog was canceled without changes. Live Office ledger fingerprint
still matches the baseline above. No runner or creator-section code was changed.
