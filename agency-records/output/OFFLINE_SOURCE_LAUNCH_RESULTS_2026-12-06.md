# Offline source launch — verified with scope limits

Date: 2026-12-06. Result: **Same-Mac clean-source manual fixture passed.**
This is not a clean-device, production, full-runtime or model/voice recovery claim.

## Package and destination

- Package: `amo-office-offline-recovery-validated-source.zip`.
- 272 approved source files; ZIP CRC and every manifest SHA256 checked before
  extraction. The export's credential-signature scan also passed; signatures
  are a limited guard, not proof of no possible secrets.
- Archive SHA256:
  `7d9c03b83e3cb2ceb1621ff87e77f6b7704f1d5f6ba902d13580f9163f8ce9f6`.
- New destination: `output/.offline-source-rehearsal-2026-12-06-validated/`.
  Destination and source extraction are owned by amomajal, mode 0700.
- Machine-readable evidence: `verification.json` in that destination.
- No original package, source directory, snapshot or ledger was overwritten.

## Actual recovery exercise

Used the bundled base Python 3.12, not the project's virtual environment. The
child interpreter used `-E -s -S`, no site-packages, and an environment containing
only PATH. No home-directory reassignment, dependency installation, private
credential import or model weight was needed.

The **unmodified extracted** `browser_fixture` launched under macOS sandbox-exec
with all outbound connections denied. The child verified permission-denied
results for both local Ollama (`127.0.0.1:11434`) and an internet connection.
Thus the rehearsal did not rely on an already running local model or cloud.
No model request or provider call was made.

The verifier then checked actual HTTP responses from the disposable loopback
service:

1. Owner Lobby, Robot Office, offline field guide, new Owner handoff module,
   seat-route module, recorded-result styles and local Three.js asset served.
2. Owner ledger access without the fixture header was denied.
3. One synthetic manual Design order was commissioned with the fixture-only key.
4. Owner Stop persisted Stopped state and its reason on a subsequent read.
5. The immediate child process terminated. The extracted source and evidence
   remain available for inspection.

This serves assets and exercises the manual API; it does not render a browser,
authenticate real seat/provider keys, replay saved work, or restore operational
records. The test credential belongs only to the loopback disposable fixture.
The OS network restriction is not filesystem/process isolation, and descendant
process cleanup is not independently established if a future fixture starts
subprocesses. This version's manual path does not start model subprocesses.

## Repeatable tooling and tests

Added `verify_offline_source_package.py` to the approved source export and
updated `docs/OWNER_EXPORT.md` with the actual tested path. The destination must
be new; an existing destination fails without overwrite. No unsandboxed fallback
is used when macOS sandbox-exec is unavailable.

Independent review found a startup-deadline robustness gap: `readline()` could
wait for a newline after `select()` reported partial output. Replaced it with
bounded pipe accumulation and an overall deadline. Tests cover a partial
readiness record timing out, a complete record succeeding and preservation of
an existing destination. The final package was re-exported and the full offline
exercise rerun successfully after the change.

Full Python suite: 316 tests ran in 16.032 seconds, four opt-in skips, all others
passed. Initial harness attempts failed on sandbox address syntax and the
fixture's fixed/ephemeral port contract. Those setup failures are not counted
as successful launches; their new extraction directories were retained rather
than overwriting or deleting them.

## Preserved operating state

Preview ledger SQL-dump SHA256 remains:
`0764a09339a4b168c5b0bba13f08cae1288362e7f5bfff41f3998694e976e969`.
Live ledger SHA256 remains:
`3d7cb14597f545acbcb4d5e1bc13d7cc6299a47bf1bb98fa7db656565695864a`.
The isolated office on 49335 remains running; no live service was restarted.
No keys, permissions, credits, media, agents or skills were activated.

## What Amo should learn

If the internet disappears, do not immediately restore a database. First decide
which layer failed: app, local model, provider connection or data. Manual work
can remain available without any model. Keep source, private ledger backups,
and runtime/model/secret-store recovery as separate assets.

Next Owner exercise: explain which of those assets recovers the first guide's
saved QA evidence, and which only recovers the app interface. Do not copy a
private ledger or key into a conversation to answer. Owner mastery has not yet
been demonstrated by this automated check.

## Remaining goal gates

Capability 98 remains open for its complete clean-machine/installation scope.
Another physical device, fresh runtime installation, model/voice assets,
credential recovery, encrypted off-device copies and Owner walkthrough remain
unverified. Same-Mac copies do not cover loss of the Mac. The 100+ capability/A+
agency goal remains active; this result does not redefine or complete it.
