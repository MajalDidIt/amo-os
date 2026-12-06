# Owner task form and live text handoffs

> Required workflow: Superpowers executing-plans, TDD, final independent review.

Goal: Owner commissions a real internal text deliverable and watches its exact
Design/Observer/QA/CEOs/Delivery/Ops/Head Chef evidence in the isolated office.
Spec: Owner explicitly said use judgment, add form, run a small task, test Stop;
no paid calls/media or live-office changes. Further brainstorming opted out.
Architecture: extend existing bounded runner with an immutable text-task contract;
reuse broker, per-dispatch proofs, source revision checks and existing seat routes.
Tech: existing Python/SQLite/vanilla JS/local Three.js; no new dependencies.

## Constraints

Only isolated49335/source/runtime change. Preserve live8766, v47 and sourceZIPs.
Text drafts only; no file execution, publishing, spending, access or media tools.
Public/internal briefs only with explicit no-sensitive-data transmission consent.
One active run, max10requests/run, one correction+QA recheck; no transport retry.
This demonstration uses max10main+one additional stopped request. Subscription
observations remain fresh per dispatch; missing verification holds, never bypasses.
No unattended billing/API guarantee, no model self-approval, no automatic restart.

## Review focus

Changed request IDs/briefs cannot replay approvals or silently change task source.
Stop/pause/source edits must prevent dispatch or late commits.
QA must inspect actual version against all Owner criteria, not invented findings.
UI must distinguish Waiting/Running/Completed from recorded replay; keep Stop
visible and preserve deliberate inspection of earlier versions.
Raw model output is inert text; obvious credentials rejected, privacy limits clear.

### Task1 — task contract and bounded engine
- [x] Failing tests for task shape/consent/secrets, exact source binding,
  idempotency, actual artifact/check grounding and Stop after proof/before commit.
- [x] Add owner_task.py; extend Engine and Owner-only HTTP form action.
- [x] Run focused+existingPython suites; no real calls yet.

### Task2 — form, live cards and scene
- [x] Add owner-task-view.js with title/brief/facts/output/criteria/consent fields,
  chosen real onboarding task example, idempotent Start and always available Stop.
- [x] Show actual task draft and criterion-by-criterion QA in existing cards;
  active stage/current seat in scene, completed receipts as recorded evidence.
- [x] Add Node regressions for owner artifacts/live state and static/export entries.
- [x] Browser test form errors/queue, stage updates, card selection, queued Stop.

### Task3 — supervised real run, review and preservation
- [x] Independent code review before any real calls; fix important findings.
- [ ] Snapshot old isolated ledger, restart49335 only, observe provider UI before
  every signed proof; run first-task guide through eight seats (+atmost2correction).
- [ ] Separate one-call in-flight Stop check. Verify local closure/no late result.
- [ ] Full suites/browser, immutable old jobs/livehash/PID/mediaOFF, source export,
  report actual task/QA/leadership results and limitations. Leave wide office open.

## Progress / rulings

Ruling: Owner opted out of questions; implement inline without another checkpoint.
Ruling: choose a real written onboarding guide, not arbitrary generated code;
useful office deliverable within current text-only authority. Cost: no UI build.
Ruling: form submissions queue; fresh operator verification still required for
each dispatch. Cost: not unattended and future tasks may wait for supervision.
Ruling: no Git or new worktree; existing isolated copy plus preservedZIP/DBsnapshot.
Pre-flight: task contract/QA schema and job.task field are shared by engine,
HTTP endpoint and card renderer. Old profile jobs retain their existing contract.

## Execution evidence / review rulings

Task1/2 implemented. 293Python tests:289pass,4opt-in skip;7Node filespass.
Independent review found unresolvedQA summary/promotion, orphan capacity,
session privacy, Creator/Stop error coupling and pre-dispatch status issues.
Regression tests reproduced wrongHold/sourcecount; fixed version-boundQA,
server-side terminalHold, preflightcapacity, generation-bound POST handlers,
form/consent/requestID clearing, independent Creator error handling and confirmed
dispatch events. Browser fixture reproduced privacy leak/disabledStop, then
confirmed empty/unchecked form and enabledStop under Creator500. No secondreview.

Real Owner task omni-cde43598c540446b95614a5dd98db223: Design and Observer returned
valid receipts, then independentQA reported completion usage above512. Existing
broker rejected response and heldrun; zeroQAreceipt and no leadershipdispatch.
Installed matching gateway codex.ts1539-1542 explicitly strips unsupported
max_tokens/max_output_tokens, with max_completion_tokens omitted fromallowlist.
Ruling: do not widen budget or retry silently. Cost: full livechain incomplete;
Owner must choose an appropriate subscription allowance/route before resuming.

One authorized in-flight Stop rehearsal omni-12677da0a4234333aa614013f00f85ad
completedDesign before Stop reachedserver; not counted as StopPASS. Retainits
receipt and terminalHold rather than hiding or replayingthetest. No additional
inference sent. QueuedStop validation omni-edaa4a2b2c5a4786809b88ae6ddc48a8
stoppedwith0calls/0receipts. Currentin-flightOwnerformStop remains unproven;
priorv48 in-flight test is historical, not substituted for this result.

Safetyholds are expected controls, not completion of the requested fullchain.

Final verification: build2091c28af2f1;293Python(289pass/4opt-in skip),7Node;
detectorclean. Old2runs byte-identical to snapshot; all5runs terminal;4new
logicaldispatches,0media rulesenabled;live4097/hashunchanged. SourceZIP263files
manifestvalid;previousZIPpreserved. Wide1440office showsmainDesignandexplicit
QA ceilingHold. Draft/report saved as output/FIRST_TASK_GUIDE_DRAFT.md and
output/OWNER_TASK_LIVE_RESULTS_2026-12-05.md. Task3 remains incomplete pending
Owner budget/routing decision; no auto-resume or success claim.
