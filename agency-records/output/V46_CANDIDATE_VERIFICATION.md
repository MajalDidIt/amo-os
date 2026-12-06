# v46 manager routing and worker isolation — candidate verification

Status: implemented and tested candidate; not deployed. Owner explicitly
approved both candidate designs and excluded live changes, keys and spending.
Date: 2026-12-05.

## Deliverable

`amo-office-management-v46-owner-review-source.zip`

SHA-256: `27f5b7107f2234b9853304159329ec22896c690cf0625085158df1e929d93af6`

234 approved files verified individually against the exported manifest.
Earlier intermediate archives are retained, not the recommended handoff.

## Manager routing

- Three dedicated identities: office/portfolio-delivery, office/portfolio-growth,
  office/portfolio-operations. Candidate inventory has 220 unique addresses.
- Owner creates version-bound coordination cases with bounded evidence/options.
  Routine single-floor requests do not create an extra coordination case.
- Same-portfolio exceptions reach that manager. Cross-portfolio cases collect
  every affected manager's position before Head Chef can recommend.
- High/unknown risk, reserved actions and explicit review-subject concerns go
  to Owner. Recommendations never execute actions or grant permission.
- Scoped seat inboxes enforce exact actors, revisions, source revision/Stop,
  department pause and Owner-only final planning decisions. Duplicate cases and
  late/stale recommendations are rejected.
- New Owner-UI typed commissions use portfolio-v1: independent QA and floor CEO
  remain, routine council/Head-Chef steps are skipped. Explicit specialist
  councils retain their version/dissent checks. Old runs/API clients are not
  silently migrated.
- Four separate strategy-floor desks and exact ID-based console selection.
  Browser review caught the shared-role selection bug; its regression failed
  before the fix and passed afterward.

## Worker isolation

- Managed and draft-only seat-runner inference use a separate request-only
  child with empty environment and isolated Python startup. No Office-control
  imports, ledger, keys or generic tools are passed to it.
- macOS deny-by-default sandbox permits required runtime/system reads and
  localhost:11434 only. Harmless unrelated mode-0600 sentinel reads, writes,
  external program launch, Office-port access and external network were denied.
- Actual sandboxed-child cancellation/reaping passed. Backend GPU cessation
  remains a separate unverified gate, not implied by child exit.
- A real local Qwen request returned READY, reporting 17 input and 2 output
  tokens. No cloud model was called.
- Independent review identified framework-Python launcher incompatibility;
  selecting the validated exact interpreter target fixed it. Reviewer reran
  all 20 targeted framework-Python tests successfully, with no remaining
  important findings in the reviewed scope.

## Fresh verification

- Final archive extracted into an isolated temporary directory: full Python
  suite 239 run, 3 skipped, no failures.
- All seven exported Node test files passed.
- Disposable browser: same-portfolio manager → Owner resolution; two affected
  manager positions → Head Chef → Owner resolution; source Stop rejected a
  pending recommendation and removed it from the inbox; 1440/390/375px fit.
- Separate browser regression selected all three managers and Head Chef,
  verifying exact console IDs without issuing keys in that selection test.
- Browser inventory test verified 220 distinct exported IDs and CEO reuse on
  floor 19. Browser tests ran against the immediately preceding archive with
  identical web assets; final archive additionally contains the draft-only
  isolation and framework-interpreter fixes, tested separately above.
- Screenshot `v46-strategy-office.png` inspected: four separated avatars/desks.

Tests used synthetic credentials only in disposable ledgers, removed when
fixtures stopped. All test fixtures launched during this implementation were
stopped. No live or provider credentials were issued, retrieved or activated.

## Preservation and limits

Live Office still PID 4097, port 8766, build `86262190ad1c`; no restart.
Live ledger remained SHA-256
`3d7cb14597f545acbcb4d5e1bc13d7cc6299a47bf1bb98fa7db656565695864a`.
No live schema migration, permission changes, external services or spending.

Managers are governed addressable roles with manual recommendation interfaces,
not newly activated autonomous model loops. The parent Office and Ollama daemon
are outside the request-child sandbox. Runtime files and file metadata remain
readable by design; this is not a VM or full hostile-native-code security audit.
Unsupported sandbox platforms fail closed. Same-Mac tests do not establish
clean-device install, VoiceOver acceptance, A+ visual acceptance or completion
of all 100 capabilities. The overall agency goal remains active and incomplete.

## Additional exported-package control checks

`verify_v46_coordination_controls.py` independently verifies/extracts the
unchanged final archive and uses only disposable ledgers. Both checks passed:

- Pausing the participating Web Dev floor removes Delivery coordination from
  its inbox and rejects a direct recommendation without changing the case.
  Explicit resume restores eligibility but creates no execution. Advancing the
  source then rejects the old-version recommendation; Owner can still stop the
  case while retaining its evidence.
- Pausing Design after the manager recommendation rejects Owner resolution
  while retaining the exact note and revision. Explicit resume permits a
  planning resolution without advancing or launching the underlying Worker.

These are two additional integration checks, not a change to the 239-test suite
count and not live pause/resume acceptance. The archive was not rebuilt.
