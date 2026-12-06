# Visual office results implementation plan

> Required workflow: Superpowers executing-plans, TDD and final independent review.

Goal: present the saved Design/QA/CEO/manager/Head Chef results as readable
cards connected to the existing 3D seats and recorded tower route.
Spec: Owner approved the recommended 3D office + readable side panel in chat.
Keep the existing visual identity; no replacement building or agent service.
Architecture: pure receipt adapter, DOM card renderer, narrow Atlas events.
Tech: existing vanilla JS, local Three.js, Python static server; no dependencies.

## Constraints and review focus

Only isolated49335/source may change. Preserve live8766, v47 and prior ZIP.
Use existing receipt data only. No model calls, proofs, paid credits or media.
Label recorded evidence, not live activity or formal approval. Do not invent
receipts for uncalled seats. Keep full long recommendations readable.
Source version must follow the selected receipt, including stale reviews.
Handle locked/empty/error states, keyboard navigation, reduced motion,
poll refresh preserving selected card/focus, small-screen overflow and missing3D.

### Task 1 — receipt adapter and cards
- [x] Write failing Node tests for seat/floor mapping, version/stale evidence,
  stopped/no-receipt runs and unknown seats; run RED.
- [x] Add recorded-results-data.js and recorded-results-view.js; pure adapter
  consumes saved jobs and produces only real receipt cards/routes.
- [x] Replace raw JSON in runner-view.js with readable profile and review cards.
- [x] Run Node tests GREEN.

### Task 2 — Atlas integration
- [x] Connect card selection to an exact existing seat; seat selection selects
  its real receipt or explicitly says no recorded evidence.
- [x] Render recorded tower route endpoints and selected floor/desk markers;
  reuse replay machinery, label recording and keep native scene controls.
- [x] Place results panel beside scene; Creator Studio jump and mediaOFF label.
- [x] Add responsive CSS/static/build/export entries; test actual browser.

### Task 3 — verification and handoff
- [x] Run Python discovery, Node regressions, independent source review.
- [x] Restart only isolated49335 after terminal-run check; verify browser cards,
  floor/seat navigation, replay, long copy, Creator Studio and narrow layout.
- [x] Verify ledger call totals unchanged (8main+1Stop), live hash/PID unchanged,
  source-only export/secret scan; report limitations.

## Progress / rulings

Ruling: Owner explicitly approved implementation now; no second plan checkpoint.
Ruling: work inline in already isolated source copy; no Git/worktree operations.
Ruling: existing source ZIP preserves v48; retain same preview URL for review.
Pre-flight: adapter card IDs/seat IDs are the shared contract between renderer
and Atlas. Scene events carry IDs only; model text never becomes HTML or code.

Task1/2 complete: seven Node checks passed; actual browser seat QA/Delivery/Head
mapping, recorded replay finish, empty Growth and Stop cards verified. New panel
fits390px and1280px; pre-existing coordination form has separate mobile overflow.
Final review found receipt version rebroadcast, replay run binding and polling
ordering/focus risks. Fixed with exact receipt IDs, model replay rebinding,
serialized generation-bound reads and selected-run/body fingerprints. Disposable
offline correction fixture confirmed v1 remains selected, cross-run replay uses
the new run, and unrelated polls preserve open details and keyboard focus.
Ruling: unknown/prototype seat IDs and stopped-before-dispatch wording are data
truth issues; fix rather than imply an unverified station or dispatched request.
No second reviewer dispatch: regression fixes plus final suites close the review.

Task3 complete: final build4631ef40e0d6; 284Python(280pass,4opt-in skip),7Node
checks pass. Direct3Davatar→Deliverycard, next-record→Operationscard, mainQA/
HeadChef, CreatorStudio, Stopempty, normal/reducedmotion browser checks passed.
Verified zero new calls, media rulesdisabled, livePID/hash and priorarchives
unchanged. NewsourceZIP259files+manifest validates. Report:
output/VISUAL_OFFICE_RESULTS_2026-12-05.md.
Review declined live/provider/rendering claims: independently checked rendering
and local state here; provider execution was intentionally not tested because
Owner prohibited new calls. No claim of new model quality or upstream activity.
Deferred existing limitation: legacy coordination source-selector mobile
overflow outside the new panel; no unrelated redesign performed.
