# OmniRoute isolated preview implementation plan

> Execute inline under Superpowers executing-plans, TDD and verification. User
> approved the connection design and explicitly requested execution.

Goal: connect 220 isolated seat bindings without inference or live Office edits.
Architecture: same Python Office, a server-only broker and Keychain credentials;
sanitized routing UI; all generation remains gated. Preserve v46 and live 8766.
Spec: output/OMNIROUTE_BILLING_AND_CONNECTION_DESIGN.md.

## Global constraints

No paid calls, extra credits, live Office changes, dependency installs or Git work.
No credential in argv, browser assets, logs, receipts, source archives or prompts.
Keep distinct Office claims and gateway keys. No redirects or provider fallback.

## Review focus

Wrong seat credentials: deny before network dispatch.
Missing or altered source: fail closed; never use another seat's key.
Gateway outage/redirect: sanitized unavailable; no fallback.
Stop and stale revision: no late output commitment.
No inference approval: deny POST generation independently of catalog health.

## Task 1 — private credential bridge and manager provisioning

- [ ] Add failing CLI test for Keychain put/get round trip with synthetic secret.
- [ ] Implement output/omniroute_keychain.py using macOS Security.framework;
  stdin for secrets, no secret echo, no overwrite of existing records.
- [ ] Create three keys through the staged UI with exact model, chat/models-only,
  no combos/manage, specific Codex connection and one active session.
- [ ] Store one-time secrets straight into Keychain; read back and compare in
  memory. Record only record IDs/names and verify catalogs.

## Task 2 — candidate broker and Office endpoints

- [ ] Copy v46 source to a separately named v47 candidate; keep original ZIP intact.
- [ ] Add failing tests for binding status, secret-free output, missing keys,
  seat mismatch, generation-denied, redirect/outage and Stop handling.
- [ ] Implement omniroute_bridge.py resolving existing workbook references only
  server-side and manager Keychain records; fixed gateway and bounded catalog GET.
- [ ] Add Owner-authenticated routing status/probe endpoints to isolated launcher;
  no generation authorization endpoint in this no-inference phase.
- [ ] Snapshot existing preview DB with SQLite backup API into private preview
  runtime and launch new isolated candidate separately; keep original preview.

## Task 3 — visible routing and verification

- [ ] Add Owner-only routing panel with per-seat status/model, gate and Stop caveat.
- [ ] Test real gateway catalog authentication for all 220; no inference endpoints.
- [ ] Run candidate Python suite and browser flow; report skipped tests honestly.
- [ ] Verify ledger hash/PID8766 unchanged and extra credits Off; write evidence.

## Progress / rulings

Approved: 2026-12-05 explicit user approval of design and manager safety limits.
Ruling: preserve existing preview instead of terminating its temporary-ledger
process; launch a new isolated candidate with a consistent ledger snapshot.
Ruling: no inference approval is supplied, so generation stays denied even on a
healthy catalog. Real quality and upstream cancellation remain unproven.

## Execution evidence

Task 1 complete: three distinct manager keys created from the approved safer
policy, read back in UI, and their one-time values stored directly in Keychain.
Keychain synthetic put/verify/delete-test round trip passed. Four existing
spares were not repurposed. A reusable restricted policy snapshot was saved.

Task 2 implemented: v47 copy with server-side 220-seat bindings, catalog probe,
private runtime, and generation denial. Existing preview ledger was backed up
using SQLite backup, not copied during an inconsistent write. No Git operations.

Task 3 verification in progress: 261 Python tests pass (4 skipped; 3 local Qwen
evaluations and one opt-in credential check). The opt-in check runs separately.
Six Node checks and new JavaScript syntax check pass. Browser routing panel's
parsed-response mismatch reproduced then corrected; real UI verifies all-seat
catalogs and Owner Stop on the isolated copy of the queued practice draft.

Independent review requested under Superpowers: reviewer found public fixture
Owner key, unauthenticated tunnel listener, source revalidation, protocol error,
timestamp and test-secret leak issues. Fixed in one review pass with regression
tests. Private Owner key now Keychain-only; real peer socket verified against
the exact owned SSH tunnel before HTTP headers are sent; workbook hash/parse
use the same safely opened bytes; fresh manager slots are fingerprint-pinned;
no real secrets in ordinary test discovery. No second review claim is made.

Ruling: use existing Office Python environment for full tests/runtime; the
bundled interpreter lacks Office tokenizer/STT dependencies. Use only its
already-installed pure-Python openpyxl reader when absent in Office venv.
No package installed. If the bundle moves, workbook loading fails closed.

Ruling: no operational cloud assignment runner is enabled. The bound adapter
and Owner generation endpoint deliberately reject every model request; final
handoff must distinguish authenticated bindings from model task execution.

Final verification complete: build 42ad958f7a4c, all 220 catalog bindings checked
over the verified SSH peer. Worker inbox self-route integration added and tested
against spoofed seat query. Python 262 discovered, 258 passed/4 skipped; opt-in
private binding verification separately passed; six Node files and JS syntax pass.
Browser final build shows all220, private Owner unlock and dated manager checks.
Stop and original-preview isolation passed. Forged inference flag denied.
Original live ledger and v46 ZIP hashes remain unchanged. Review source ZIP has
241 approved files, verified manifest and no credential/runtime/workbook content.
Detailed evidence: output/OMNIROUTE_V47_CONNECTION_RESULTS.md and
output/omniroute-v47-connection-evidence.json. All three tasks completed within
the approved no-inference connection scope; no operational runner claim.
