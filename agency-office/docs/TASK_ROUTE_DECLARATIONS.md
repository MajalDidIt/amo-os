# Task-level route declarations — local pilot

The Owner can now label a new profile or department work order with a task
difficulty (1 routine, 2 standard, 3 complex, 4 critical), data sensitivity
(public, internal, confidential, financial), and required capabilities. The
same declaration is visible in the Owner dossier, seat inbox and claim receipt.
It is a work-order requirement, **not** a model setting or a provider grant.
Old orders stay `unknown` and retain their existing local-only route.

| Declaration | Current behavior | Review boundary |
| --- | --- | --- |
| Routine / standard, text-only | Bounded local Qwen 4B draft | Existing Observer, independent QA, CEO and Owner gates |
| Complex, text-only | Same bounded local draft; marked substantial-analysis requirement | Treat as a draft, not proof of quality; use independent QA and Owner review |
| Critical or financial | No local model claim | Human work/review remains available; no automatic provider substitution |
| Image understanding/generation, coding, web access or long documents | No local model claim | Current text runner lacks these capabilities; a specific scoped tool or route needs separate design and approval |

Every route reports `cloud_allowed: false`; no cloud key, outbound service or
automatic fallback is configured. A worker cannot override the route or token
limit through the seat API. The official seat runner also refuses a read-only
model draft on a manual-only assignment; this is a route guard for this app,
not a claim that arbitrary programs on the Mac cannot call a local model.
Declared requirements participate in the claim's
input fingerprint. Classification is Owner-supplied; the app does **not** infer
privacy or difficulty from text. If either classification field is omitted,
the work order is rejected rather than being silently reclassified.

The `capability_needs` API array accepts `image_understanding`,
`image_generation`, `coding`, `web_access`, and `long_documents`. The Office
forms expose the same choices; leaving all three classification inputs empty
keeps an order honestly unclassified. The roadmap follow-up API accepts the
same declaration from the Owner dialog. A classified parent prefills the
minimum difficulty, sensitivity, and capabilities; the follow-up can only
make them stricter. Commissioning still queues the order without running a model.

## Local model evidence, 2026-12-04

Repeated the six-case **synthetic** `model_baseline.py` comparison on the
installed models, sequentially through loopback with 4,096 context and
192-output-token ceilings. Qwen3.5 4B Q4 passed 6/6; warm median 0.501 s.
Qwen3.5 9B Q4 passed 5/6; warm median 0.965 s. The failing 9B case was a
structured QA-field mismatch. This is not a broad quality benchmark, a
concurrency test, or a reason to route production work to 9B. The live Office
still runs the existing 4B build; no route was switched.

A later [matched Office evaluation](LOCAL_MODEL_MATCHED_OFFICE_2026-12-04.md)
used three actual typed work-order paths and three versioned Independent QA
fixtures per model. The 4B and 9B models both passed the specified source
checks, while 4B was faster on every typed draft. QA found the deliberate
violations but also produced false-positive explanation details; neither
can approve work autonomously. The QA packet/prompt was refined, with an
optional real-local-model regression. Production routing remains unchanged.

## Acceptance and next evidence

- `test_task_routing.py` covers validation, policy visibility, denied claims,
  a successful local claim, legacy unknown state and fingerprint binding.
- `test_roadmap_work.py` covers a declared roadmap follow-up.
- `test_matched_trials.py` covers both workers receiving identical declared
  requirements and limits, denied model claims and atomic invalid-input
  rejection. A review found and closed this path's original bypass.
- `test_task_routing_browser.js` covers the Owner form, visible policy,
  real HTTP denied claim and legacy profile commissioning on a disposable
  ledger.
- To select a stronger local model, compare matched real work orders by exact
  source/version, typed validity, independent QA findings, elapsed time,
  prompt/output tokens, memory pressure and correction count. A synthetic
  six-case pass is not enough. For any cloud route, decide data eligibility,
  separate provider credentials from seat keys, set a spending ceiling and
  retain a human approval gate before issuing any keys.

This feature does not implement a general multi-model dispatcher, automatic
reasoning-effort setting, external web tools or provider credentials. It adds
an auditable task-level requirement and a fail-closed local execution gate.
