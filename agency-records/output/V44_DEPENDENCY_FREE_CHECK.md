# v44 dependency-free environment check

Extracted the exported source ZIP into a fresh temporary directory and created
a Python venv with --without-pip. No dependencies were installed. Same Mac,
not an independent clean machine.

61 selected tests passed: agent HTTP (including scoped Markdown roundtrip),
department contracts, roadmap transitions, execution controls, matched trials,
source export, and launcher port handling.

Full suite: 223 run, 3 skipped, 2 failures and 3 errors. Do not describe the
dependency-free full suite as passing.

- test_catalog_previews_are_budgeted_without_losing_asset_ids:
  ModuleNotFoundError: tokenizers.
- test_oversized_multilingual_prompt_fails_before_network:
  ModuleNotFoundError: tokenizers.
- test_token_budget_preserves_reasonable_long_evidence:
  ModuleNotFoundError: tokenizers.
- test_speech_input_accepts_existing_local_model_directory:
  expected files-present, got missing.
- test_speech_input_uses_custom_huggingface_cache:
  expected files-present, got missing.

The manual Office tests above need no pip packages. Token-budgeted chat and
speech readiness tests have additional dependency assumptions. Voice remains
outside the English text pilot; these failures are disclosed, not hidden by
skipping tests. Gate 98 stays open. Production was not restarted or migrated.

## Separate offline recovery verification

The existing project Python environment ran all nine `test_ledger_backup`
tests successfully under `sandbox-exec -f offline.sb`. The profile denies
outbound network except localhost. An independent external socket attempt
inside that profile raised PermissionError, confirming that the external
network restriction was active for this rehearsal, not merely configured.
The CLI subprocess roundtrip, checksum/overwrite refusal, committed WAL data,
revocation preservation, and held-claim cancellation checks passed with
disposable records. No live backup or live restore was performed.

This verifies same-Mac offline recovery behavior, not a clean-machine install,
encrypted off-device backup, Owner practice-session completion, or recovery
from an actual loss of the Mac. Those acceptance limits remain open.

## Root-cause inspection

`model_runtime.py:17` pins TOKENIZER_PATH to an absolute user-specific
Hugging Face cache snapshot. `bounded_messages` imports `tokenizers` lazily
and opens that file. Therefore installing Python alone does not make the
Owner chat path portable, and installing tokenizers alone is insufficient on
a second device without that exact file. This is separate from the manual
Office path and the seat-runner's bounded local inference path. A model listed
in Ollama does not prove this tokenizer file exists. Do not remove token
budget enforcement to make setup appear successful.

The two speech-readiness tests call `server.startup_readiness`, which derives
package availability from the actual interpreter. Their synthetic cached
weights do not substitute for the missing faster_whisper package. The observed
failure is a test/environment assumption, not evidence that installing weights
alone should make speech ready. Voice remains deferred.

Required next change: explicit local tokenizer configuration and actionable
missing-dependency diagnostics, with fail-closed token budgets. Validate missing
package, missing/invalid file, valid explicitly supplied file, and no outbound
download. Then rehearse in a fresh environment. No dependency or model download,
production source edit, or readiness-gate closure was performed in this review.

## v45 staged remediation and exported-package verification

Separate candidate `amo-office-tokenizer-v45-source.zip` supports the explicit
AMO_TOKENIZER_PATH setting, a home-relative legacy default, and actionable
missing-file, invalid-file, and missing-package errors. Token-budget rejection
is retained. No automatic download or package installation was added.

The missing/invalid explicit-path tests failed against v44 before the fix.
All three new tests passed after the fix, including an independently created
local tokenizer and oversized-input rejection. A separate Python `-S` process
confirmed the missing-package diagnostic. The full working-folder suite ran
226 tests, with 3 skipped and no failures. This is not a dependency-free full
suite claim: the valid-tokenizer tests require tokenizers.

Export SHA-256:
`ce5049779610c4b2d1343cbcc276da500e1e00bbb15dbef58c6db6f49c4056bc`.
The exported ZIP manifest verified all 223 approved files. A fresh extraction
was used for a separate full-suite rerun. No live rollout or registry activation.
The live ledger hash still matched the preserved fingerprint
`3d7cb14597f545acbcb4d5e1bc13d7cc6299a47bf1bb98fa7db656565695864a`.
An arbitrary tokenizer can parse yet mismatch the configured model; use an
approved matching tokenizer. This patch does not prove a separate-machine
installation or close that readiness gate.

Browser follow-up on a fresh manifest-verified v45 extraction (build
`f67b5cf8281e`): the 375px roadmap commissioning test passed. It uploaded the
approved Markdown note, rejected partial task classification without creating
an order, and verified the stored note plus Level 3/confidential/long-document
requirements. The resulting order remained manual-only, cloud-disabled, and
unstarted. This was a synthetic temporary ledger, not the live Office, real
confidential information, or a portfolio-manager workflow. The fixture was
explicitly stopped after the test. This narrow browser test does not constitute
Owner visual acceptance or full end-to-end rollout verification.

Test-quality follow-up: the original valid-tokenizer test also passed against
v44's ignored configuration, so it was insufficient proof of explicit-file
selection. The strengthened test uses a deliberately character-counting local
tokenizer. Its hand-selected input fits the legacy tokenizer but exceeds the
configured fixture's budget. It failed against the actual v44 module (missing
budget rejection) and passed against v45. The full suite again passed: 226
tests, 3 skipped. No production-code change was needed for this follow-up.
The strengthened test is exported separately as
`amo-office-tokenizer-v45-reviewed-source.zip`; the earlier ZIP is preserved.
The earlier browser evidence applies to unchanged production code, not to a
fresh browser run of this reviewed archive.
