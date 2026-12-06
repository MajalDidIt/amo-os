# Floor pause: bounded runner invalidation

Status: implemented and offline integration-tested in isolated v48 source.
Not deployed to live office, not a real-provider cancellation test.

## Reproduced defects and fixes

1. A signed subscription check could be followed by a quick QA pause/resume;
   because eligibility read only the current Boolean, dispatch continued.
   `department_control.change` now places nonterminal bounded OmniRoute jobs on
   Hold in the same SQLite transaction as Design/QA pause, adds an Owner floor
   pause event, and retains the draft and receipts. Resuming a floor never
   revives those invalidated requests. Unrelated floors do not hold this fixed
   Design/QA pipeline. Existing terminal jobs are not rewritten.
2. The runner's dispatch callback read and saved through separate database
   connections. An independent reviewer identified that a stale Running write
   could undo a concurrent pause. A deterministic concurrency test reproduced
   acceptance of a draft after that pause. The callback now uses one
   `BEGIN IMMEDIATE` transaction and checks the current state/revision.
3. Generic error handling overwrote the specific floor-pause reason. `_hold`
   preserves terminal records; its read/write and Stop's read/write are also
   serialized SQLite transactions so cross-handler writes do not lose events.
   Armed Stop is called after releasing the callback's database transaction.

## Evidence

New `test_runner_floor_pause.py` uses temporary real HTTP handlers and SQLite.
Only the slow/external model transport is replaced; no provider credentials,
Keychain reads or inference are used. Synthetic signed proofs are fixture-only,
not evidence of a current billing observation.

Five cases passed:

- Signed check followed by QA pause/resume: zero dispatches/receipts, durable Hold.
- Pause during Observer transport: previous Design draft/receipt retained;
  late Observer result rejected; no QA or leadership request starts.
- Concurrent callback read and Owner pause: no stale-state resurrection or
  accepted draft, pause audit retained.
- Pausing Research does not invalidate this Design/QA pipeline.
- Unauthenticated pause denied; terminal stopped job unchanged by later pause.

The initial test was falsely green because macOS's temporary-directory symlink
caused the proof-directory guard to reject before pause. The test now resolves
that fixture path and explicitly asserts the signed-check/control steps ran
without swallowed worker-thread exceptions. The actual dispatch defect and
the callback race were then observed RED, followed by GREEN after their fixes.

Full suite: `python -B -m unittest discover -q`: 312 tests ran, four opt-in skips,
all others passed (14.413 seconds). Seven Node suites passed for requests,
recorded results, workload, roster, desk search, timeline and tower shell.

Only existing package files changed: `department_control.py`,
`omni_task_runner.py`, `owner_export_sources.txt`; one new test file was added.
The original preview and new recovery snapshot have identical complete SQL-dump
SHA256 `1cdcf38e250baf7d41d790647246044f4186d2f7fea0a31502492ab190aebe7d`.
Live ledger SHA256 remains
`3d7cb14597f545acbcb4d5e1bc13d7cc6299a47bf1bb98fa7db656565695864a`.

## Limits and next step

This establishes persistent local invalidation, not upstream computation stop,
quota refunds, real-provider behavior or OS worker isolation. The production
transport's existing eligibility polling/cancellation path is not a new live
measurement here. No keys, permissions, credits, media or source ledger changed.
No live process was started or restarted.

Affected held runs do not have a new generic resume action: explicit floor
resume merely permits newly approved work. The narrow, once-only QA budget
resume remains restricted to its original hold condition and cannot bypass a
floor-pause hold. Additional generic resume requires a separately designed
source/version/budget check, not automatic replay.

Capability 93 remains open for its complete Owner/runtime acceptance gate.
The 100-target register is not increased merely for these regressions.
Next visible gate: isolated Owner/project/floor walkthrough with the actual
pause feedback, readable handoffs and keyboard use; preserve human acceptance.
