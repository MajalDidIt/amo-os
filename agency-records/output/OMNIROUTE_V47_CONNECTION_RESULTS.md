# OmniRoute v47 — isolated connection results

Verified 2026-12-05. Connection/authentication layer completed; model execution
remains deliberately disabled. No operational OmniRoute task runner or model
quality pass is claimed.

Preview: http://127.0.0.1:49334/office.html?floor=20#omniroute-routing

Build: `42ad958f7a4c`. The kept-open review tab is privately unlocked.

## Manager credentials created

| Seat | Gateway name | Gateway record ID |
| --- | --- | --- |
| office/portfolio-delivery | [private identifier] | 00d76329-c4d6-40a1-acd8-31581e86cfbf |
| office/portfolio-growth | AgencyPortfolioGrowthGPT62Sol | 01a7b497-249f-42cb-911c-26e2d29d0500 |
| office/portfolio-operations | [private identifier] | 08c6e275-1039-4d25-8844-d299bbc5f730 |

All three are separate credentials. Their saved policies restrict execution to
`codex/gpt-6.2-sol`, enforce that model for chat, permit only chat/messages and
read-only model listing, deny combos/auto-combos, restrict to the existing Codex
subscription connection, disable management, and configure one active sticky
session. The session limit is configured, not load-benchmarked. Dollar quotas
were not enabled; preview model calls are denied instead. Values were transferred
directly from the creation UI to login Keychain and verified in memory. No raw
credential value is in this report, routing receipts, source or source ZIP.

A reusable restricted policy snapshot was saved to create the three consistently.
No original key was regenerated, reallocated, deleted or modified. Four existing
spare agency keys were not used.

## Seat connectivity

| Role | Unique bindings |
| --- | ---: |
| Workers | 180 |
| Observers | 18 |
| Floor CEOs | 18 |
| Head Chef | 1 |
| Portfolio managers | 3 |
| Total | 220 |

All 220 unique bindings authenticated against the live VPS gateway and listed
their assigned route. This is catalog GET evidence, not generated model output.
The final build's batch passed 220/220 through the verified SSH peer. Every
authenticated worker inbox now includes only that worker's sanitized binding;
trying to select another seat through query parameters does not change it.

Routes: 90 worker bindings to `codex/gpt-5.6-luna`, 90 to `codex/gpt-6-luna`,
18 observers to `codex/gpt-6.1-terra`, 18 CEOs to `codex/gpt-6.1-sol`, Head Chef
and three managers to `codex/gpt-6.2-sol`. The original protected workbook is
unchanged, SHA-256 `7e5a7e2387581e6fd945d7aa1038f4bfcd26d68656ed175fcd3a881dc850fce1`.
The earlier 217-seat preflight files remain historical; the current evidence is
`omniroute-v47-connection-evidence.json`.

## Billing / spending boundary

The live Codex provider uses OAuth and is marked Pro Lite. Extra credits were
rechecked in the live UI and remain Off. The dashboard's model-dollar totals are
configured accounting estimates, not evidence of an actual per-token invoice.
More seat keys do not create more upstream subscription capacity. Exact invoice
price and a current five-hour remaining quota were not verified.

This work made zero provider inference calls. There is no inference-enabling
endpoint or UI; even a valid Owner request with `approved: true` is rejected.
No paid fallback, extra-credit purchase, global provider policy change or live
Office deployment occurred. The future first task needs explicit scope/quota
approval and a separately verified execution path; bindings alone do not start
220 agents or establish model quality.

## Security review and validation

Independent review found issues before handoff; one fix pass added regression
coverage and corrected them:

- The real preview now uses a separate Keychain-backed private Owner credential.
  The shipped demo Owner key is rejected by the running credential-backed preview.
- Before any bearer header is sent, the broker verifies the SSH binary, UID,
  strict-host-checking argument, exact approved forward, VPS endpoint and accepted
  peer socket. A replacement local listener is denied. No redirects or proxy
  environment fallback are permitted.
- Workbook privacy and identity are checked on safely opened bytes; those same
  bytes are parsed. Manager values are freshly read from their Keychain slots and
  checked against private enrollment fingerprints, including across restart.
- Protocol failures replace stale success with sanitized per-seat failure.
  Batches are single-flight, concurrency four, with a bounded start window and
  cooldown. UI results say last verified and display check times/billing caveats.
- Ordinary test discovery uses synthetic secrets. The private source check is
  opt-in and reports only a boolean/redacted failure, never an actual key operand.

Verification results:

- Python: 262 tests discovered; 258 passed, 4 skipped, no failures/errors. Skips:
  three existing opt-in Qwen quality evaluations and the private inventory check.
- Private 220-binding inventory and secret-exclusion check: separately opted in,
  passed. Keychain synthetic put/verify/delete-test round trip: passed.
- Six existing Node test files passed; new JavaScript syntax check passed.
- Actual browser: rendered 220/220 dated checks, manager-route filtering, private
  Owner unlock, and Stop run passed. The panel's initial response-helper mismatch
  was reproduced and fixed before final verification.
- Queued practice run `10c08b7f8a5646169f6142b50291d3a1` is Stopped only in the
  new v47 isolated copy; the original preview retains Worker state. No model was
  running during this UI Stop check. Existing sandbox/process tests cover child
  termination; no new upstream cancellation claim is made.
- Gateway source, Keychain helper and routing files are not HTTP-downloadable.
  A forged inference approval is rejected. Real credential scan of the redacted
  evidence and decompressed source archive passed.

The first full test attempt used bundled Python and exposed missing Office
tokenizer/STT dependencies plus a missing source-export allowlist entry. The
allowlist was fixed, and the final full run used the existing Office environment.
Its missing read-only openpyxl import uses the existing approved bundled reader;
no dependency was installed. If that bundle moves, loading fails closed.

## Preservation and artifacts

- Live Office remains PID 4097, port 8766. Its ledger SHA-256 is unchanged:
  `3d7cb14597f545acbcb4d5e1bc13d7cc6299a47bf1bb98fa7db656565695864a`.
- Original isolated preview remains PID 38187, port 49333, with its source ledger
  unchanged by this work. v47 uses a separate SQLite backup in a private runtime.
- Original v46 ZIP unchanged:
  `27f5b7107f2234b9853304159329ec22896c690cf0625085158df1e929d93af6`.
- New review source ZIP: `amo-office-omniroute-v47-review-source.zip`, 241 approved
  source files plus hash manifest. Manifest verified; no runtime, workbook,
  ledger, private Owner key or provider credential included. SHA-256:
  `d34cc583cf5f6b1679f8a4a77d2639626f64882763cc3fe9688662d7bb2b8e26`.
- No Git work, dependencies installed, public exposure, external service hooks,
  live Office changes or automatic next phase.

Remaining limitations: the adapter is intentionally gated rather than an
operational model assignment runner. No real model task or quality evaluation
ran. Existing 217 gateway key policies were retained; this does not verify every
key's full enforcement. Catalog labels do not establish true upstream identity.
The reviewed security fixes were regression-tested, not independently re-reviewed.
