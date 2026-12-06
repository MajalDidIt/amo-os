# Isolated office visual walkthrough

Date: 2026-12-06. Preview: http://127.0.0.1:49335/office.html?floor=20#recorded-office
Current isolated build: `6acdfba584e0`. Live office was not started or changed.

## Verified and improved

Actual browser, existing preview ledger, no model requests:

- Unlocked the Owner office using the existing local secret without printing it.
- Selected the first-task-guide run and Head Chef's real saved recommendation.
  Nine recorded requests/eight accepted results remained clearly labeled as
  evidence, with human review still required.
- Found “Recommends a hold” rendered in the same green as positive advice.
  Added a distinct `is-hold` style, retaining the exact recommendation and text.
  Verified foreground RGB 255/220/172 on background 89/69/46, approximately
  **6.95:1** contrast. Caution is also communicated in words, not color alone.
- At 390 CSS pixels, the real long Source assignment option forced the page to
  522 pixels wide. This was outside the 3D atlas, so atlas-scoped rules could not
  affect it. Scoped grid labels and bounded native selects to Portfolio
  coordination. After correction: viewport 390, document scrollWidth 390;
  source selector 340px; readable result card 357px.
- At 1440 CSS pixels: document scrollWidth 1440; Owner task panel 373px;
  selected Head Chef card remained available beside the 3D floor.
- At compact desktop 953px: document width 953, Owner task panel 321px.
- Chose Owner text task project: Design showed four assigned source orders,
  other floors no assigned work. Entered Design: Level 01 and Design heading
  agreed. The saved first-task-guide review remained available. Restored All
  work and selected Head Chef before leaving the office open.

## Validation and limits

The before/after failures were observed in the actual rendered page, not inferred
from CSS text. Seven frontend Node suites passed after the hold-state change.
Final full Python regression: 312 tests ran in 15.169 seconds; four opt-in
tests skipped and all others passed. Preview SQL-dump hash still matches the
recovery snapshot (`1cdcf38e250baf7d41d790647246044f4186d2f7fea0a31502492ab190aebe7d`).
Live ledger hash remains `3d7cb14597f545acbcb4d5e1bc13d7cc6299a47bf1bb98fa7db656565695864a`.
Source-only review package: `amo-office-visual-clarity-review-source.zip`,
265 approved source files; export's credential-signature scan passed.
No permission, credential, provider, media or paid-credit setting changed.
No task was commissioned, model dispatched, floor paused, or review approved.
Only the isolated preview process was launched/restarted, with all six saved
model jobs terminal before restart. The preview's static asset cache required
restart to load the changed source; a reload alone initially retained old style.

These are browser viewport tests on the Mac, not physical iPhone/Android tests,
VoiceOver conformance, 200% zoom coverage or Owner visual acceptance. The page
still has substantial secondary forms below the main scene; this is a targeted
clarity/responsiveness improvement, not a claim that the full A+ redesign is done.
Capability checklist counts remain unchanged. The full agency goal is active.

Changed product files: `recorded-results-view.js`, `recorded-results.css` only.
The new semantic treatment preserves the incumbent office design system rather
than introducing a competing visual theme. Next design work should simplify
the Owner entrance and secondary-form hierarchy against actual tasks, while
retaining access to evidence and Stop.
