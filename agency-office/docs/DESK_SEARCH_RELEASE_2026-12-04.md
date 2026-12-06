# Owner desk search release checkpoint

Live loopback server: `http://127.0.0.1:8766/`, build `cfaeb1983b8b`.
Reloaded on 2026-12-04 from the notebook/trial release `b461f164af95`.
The launcher supplies a fresh Owner unlock key in its Terminal.

## Delivered

- Search the Owner's loaded roster, saved names, briefs, work IDs and current
  artifact text, including Persian. Floor/type filters and 12-result pages.
- Results link to the selected seat or exact dossier in a separate window.
- Pending Owner decisions remain above search and are never filtered by it.
- Lock, key change and failed inbox refresh clear the private search state.
- Search says when the snapshot was loaded; it is not continuous monitoring.

## Evidence from this checkpoint

- `node test_desk_search.mjs`: passed identities, names, current-only artifact
  selection, Persian, scope, pagination and query limit checks.
- Full Python suite: 126 tests passed. Root JavaScript syntax checks passed.
- Disposable browser: exact seat and Persian artifact search, exact dossier
  focus in a separate window, approval-first ordering, floor filtering,
  390px layout and lock clearing passed.
- Disposable browser: pagination, query reset, failed refresh clearing and
  recovery passed. The connection-failure check intentionally produces a
  browser network error, not an unhandled application exception.
- Existing Owner lobby and floor/elevator tests passed, including persistent
  seat setup in a disposable ledger and 375/390/768/1440px lobby checks.
- Live browser: locked search and separate 20-floor Office rendered without
  page errors. Both search modules are allowlisted; the main module returned
  HTTP 200 after reload. Authenticated mutations were tested only in the
  disposable ledger, not against real work.
- Live ledger SHA-256 remained
  `3d7cb14597f545acbcb4d5e1bc13d7cc6299a47bf1bb98fa7db656565695864a`.
  No live seat keys, permissions, providers or models were changed.

Before reload the intended server process/cwd were resolved, with no child
process, active execution claim or legacy Design/QA generation observed.

## Limits and next requirements

This verifies capability 74, bringing the original checklist to 71/100.
It does not prove A+ visual acceptance or completion of the full goal.
No project filter, always-on agent loop, cloud routing, filesystem-wide
search, or new API access is supplied by this feature. Search is a local
snapshot and requires refresh to reflect later work.

The inventory reports in `output/` document an earlier same-day release
snapshot; their 217-ID census and no-issued-live-key finding are unaffected.
This checkpoint is the authoritative update for the search release.

See [Owner desk search](OWNER_DESK_SEARCH.md) for use and repeatable checks.
