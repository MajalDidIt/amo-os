# Recorded handoff release checkpoint

Live loopback build: `c14aac0a1957`, replacing `cfaeb1983b8b` on 2026-12-04.
The normal launcher displays a fresh Owner unlock key in its Terminal.

## Delivered and verified

New append-only trail entries now receive server-side receipt metadata in
the existing ledger transaction. The original text trail remains intact.
The Owner dossier displays actor, stage transition, current artifact version,
relative age and visible absolute UTC time. Older untimed events remain
explicitly unknown. An expandable, keyboard-operable history avoids showing
every old event at once. No new seat access or provider routing was added.

- Full Python suite: 132 tests passed, including profile returns/correction,
  rejected-operation rollback, generic/legacy history, reassignment, council
  positions and prerequisite release.
- Node timeline and desk-search tests passed; root JavaScript syntax checked.
- Disposable browser timeline: real stored worker/Stop events, actor, relative
  ages, UTC times, artifact labels, unknown old dates, pagination/focus, 390px
  layout and lock clearing passed.
- Existing profile workflow, roadmap dependency/return/acceptance workflow,
  and Markdown notebook browser checks passed against disposable data.
- Independent read-only code review: no Critical or Important issues. A minor
  missing browser assertion was addressed: visible age and artifact-version
  labels are now directly checked, not inferred from pure data tests.
- Live Office loaded all 20 floors, kept private work locked, and served the
  new timeline module without page errors. Private mutation paths were tested
  in the disposable ledger, not against live user work.
- Live ledger SHA-256 remained
  `3d7cb14597f545acbcb4d5e1bc13d7cc6299a47bf1bb98fa7db656565695864a`.

Before reload, the old server PID and cwd were resolved, with no child process,
established TCP session, active managed claim or legacy working job observed.
The source bundle omits runtime data, credentials, the ledger and dependencies;
it is a source handoff, not a clean-machine installation claim.

Capability 75 is now checked: 72/100 targets in the original delivery register.
This does not establish A+ visual acceptance or full goal completion.
Wall-clock receipt times are not trusted external time, proof of model
execution, tamper-proof evidence or elapsed-work measurements. The Owner
refreshes to see newer history; no always-on agent loop is introduced.

See [Handoff timeline](HANDOFF_TIMELINE.md) for use and repeatable checks.
