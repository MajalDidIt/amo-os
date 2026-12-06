# OmniRoute isolated preview v47

This candidate is not the live Office and does not enable model generation.
It connects 220 unique Office seats to server-side gateway credential bindings:
180 workers, 18 observers, 18 floor CEOs, Head Chef and 3 portfolio managers.

The Owner routing panel verifies catalogs with authenticated GETs and shows
dated results, not a model-quality pass. Each authenticated worker inbox reports
only its own sanitized model route. Gateway credentials never authenticate an
Office decision or grant tools, filesystem access or permission to publish.

The three new manager keys use codex/gpt-6.2-sol only, chat/messages plus read-only
model listing, no combos, one Codex subscription connection, no management and
one active sticky session. This last setting is configured, not load-benchmarked.
Their secrets and the preview's independent Owner launch key are in login
Keychain service com.amo.office.preview.omniroute. Existing seat credentials
remain in the unchanged protected Owner workbook. No raw secrets are exported.

## Runtime and isolation

Launch omniroute_preview.py with the existing Office Python environment; it
uses the already-installed bundled openpyxl only as a read-only workbook reader
when absent in that environment. No package is installed. It binds only to
127.0.0.1:49334 and uses output/.omniroute-v47-runtime/ledger.sqlite. The first
launch snapshots the existing isolated preview with SQLite backup. Subsequent
launches retain that isolated copy. It never writes the live port-8766 ledger.

The runtime is private and is not included in the source ZIP. This launcher is
specific to this approved Mac and existing workbook/tunnel. The ordinary Finder
launcher is unchanged from the baseline; do not use it to start this preview.
Use the kept-open, privately unlocked preview tab. Do not copy launch credentials
to chat, URLs, source files or screenshots. No automatic startup hook was added.

Before sending a catalog bearer, the broker verifies the SSH executable, UID,
strict host checking, expected key path/forward and actual accepted peer TCP
socket to the known VPS. A replacement listener fails closed before credentials
are transmitted. Redirects and environment HTTP proxies are disabled.

Workbook privacy and bytes are revalidated on credential resolution. Parsing
uses the same safely opened bytes that were hashed. Manager Keychain slots are
read afresh and pinned against private enrollment fingerprints; changes require
Owner review. Batch probes are single-flight, four requests at a time, with a
60-second start budget and a 30-second completed-batch cooldown.

## Deliberate limits

- All generation requests are denied, including client-forged approval flags.
  There is no inference-enabling UI/API. No operational OmniRoute assignment
  runner or actual model-quality evaluation is claimed in this connection phase.
- Extra credits remain Off on the live Codex provider. This preview does not
  change them, buy credits, enable paid fallback or make provider inference calls.
- The provider uses shared OAuth subscription quota. Dollar counters are local
  estimates, not a verified invoice or a guarantee about future billing settings.
- Existing 217 keys retain their prior gateway policies. Catalog authentication
  does not verify each key's complete enforcement or the true upstream engine.
- Owner Stop works on the isolated work ledger. Gateway generation is gated;
  no new upstream cancellation claim is made. Local child cancellation remains
  covered by the existing sandbox/process tests.
- No Git changes, service connections, live deployment or new background hooks.

## Verification

Use the existing Office Python for unittest discovery. Private binding tests are
opt-in with AMO_PRIVATE_BINDING_VERIFY=1 and redact their failure output. The
three existing local-Qwen evaluations remain opt-in. The source exporter excludes
Keychain, workbook, ledger, runtime files, credentials and historical private
connection receipts. The v46 archive remains unchanged.
