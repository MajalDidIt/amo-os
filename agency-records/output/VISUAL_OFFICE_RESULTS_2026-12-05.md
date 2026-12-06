# Recorded visual office results — 2026-12-05

## Delivered

Existing isolated preview: http://127.0.0.1:49335/office.html?floor=20#recorded-office
Build `4631ef40e0d6`, PID68455 at verification. Live8766 was not changed.

The saved eight-response model run now has a readable side panel in the existing
3D office. Buttons select the actual worker, observer, CEO, manager or Head Chef
seat and show its exact saved response. Clicking a 3D coworker also selects its
card. The Design draft is a coworker profile, QA findings are plain language,
and leadership recommendations retain their complete text. Model, reported
tokens, elapsed time and artifact/seat evidence remain inspectable.

Recorded tower routes join saved receipt endpoints. Route playback and Next
record synchronize the selected destination card. Markers are schematic floor
and seat positions, not independently measured agent-location telemetry. There
is no claim that these agents are currently working. Uncalled seats show no
evidence; no synthetic response is invented. Formal human QA remains required.

Creator Studio remains reachable from the panel and explicitly media OFF.
No image/video generation or new rule authority was enabled.

## Verified interactions

- Actual saved QA card selected floor2, worker9; Delivery and Head Chef selected
  their correct floor20 seats. Next result moved QA → Design CEO on floor1.
- Direct click on the visible Delivery 3D avatar selected the Delivery card.
- Growth manager, uncalled in this run, showed no recorded result.
- Recorded route advanced Delivery → Operations and displayed Operations advice.
- Normal playback reached completion. Reduced-motion emulation displayed the
  route without animation; emulation was removed afterward.
- Stop rehearsal displayed Stopped, one request, zero accepted results. Its
  wording does not presume dispatch for every possible stopped run.
- Creator Studio link opened the inactive saved rule; media stayed OFF.
- No raw JSON preformatted blocks remain in the model runner result area.
- Panel inspected at390px and1280px; cards stack below the office on narrow
  screens. Long recommendations wrap and remain fully readable.

## Review regression checks

An independent read-only review found selection/replay/polling issues. Fixed:

- Exact receipt IDs survive seat rebroadcast, including original-vs-corrected
  Design and first-QA-vs-recheck responses.
- Model replay rebinds when switching runs and survives ordinary ledger refresh.
- One active polling read per session generation; obsolete reads cannot replace
  or clear a newer session's results.
- Unchanged selected results retain DOM, keyboard focus and open evidence details
  when unrelated runs change. Unknown/prototype seat names have no invented map.

A separate disposable offline UI fixture exercised correction versions and two
nonempty runs. Original-v1 remained selected with its stale-version warning;
switching runs changed the route's run ID; an unrelated refresh retained v1,
the open evidence details and focused summary. This fixture had no transport or
provider credentials and was stopped after testing. It was never mixed into the
real preview's saved results.

## Regression and preservation

- Python:284 discovered,280 passed,4 existing opt-in checks skipped.
- Seven Node regression test files passed.
- Mechanical design detector returned no findings on changed UI files.
- Real ledger remains eight main requests/eight receipts at Owner review, plus
  one Stop request/zero receipts. **Zero new model calls** during this UI task.
- Creator rules enabled:0. No proofs, paid calls, credits or media operations.
- Inference backend modules byte-match the preserved v48 source ZIP.
- Live Office remains PID4097 with ledger SHA256
  `3d7cb14597f545acbcb4d5e1bc13d7cc6299a47bf1bb98fa7db656565695864a`.
- v47 ZIP and prior v48 ZIP retain their previous SHA256 fingerprints.
- New source-only ZIP: `amo-office-visual-results-review-source.zip`,259 approved
  files plus manifest; all manifest hashes pass. Existing credential-signature
  scan passes; no runtime, workbook, key or SQLite paths are included. This is
  signature/path screening, not proof that every conceivable secret is absent.
- ZIP SHA256:
  `f807fa3d6a1b9096c6bc26bd2f39ef0b9c45840ae1a15bc3745f2a5ed6043b6a`.

## Scope decisions and limitations

Owner approved implementation directly: no second plan checkpoint. Existing
isolated source/URL retained; no Git/worktree, backend or routing changes. Prior
source package preserved rather than overwritten. These choices keep review
simple but require the source ZIP for rollback to the previous presentation.
Unknown-seat mapping and stopped-before-dispatch wording were treated as evidence
truth issues and corrected rather than deferred.

This is a view of one saved model demonstration, not a new quality benchmark,
unattended agent system or formal approval workflow. No additional seats were
called. Cards stack on small displays; widen the preview for side-by-side3D.
The older coordination form elsewhere on the page has a long source selector
that still overflows narrow screens; the new results panel itself fits. That
pre-existing form is outside this visual-results change. No extra hooks, fonts,
dependencies, media assets or external services were installed or enabled.
