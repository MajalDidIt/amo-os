# Real local Qwen rehearsal — isolated preview

Date: 2026-12-05. Preview only, port 49333. No live Office changes, provider
credentials, cloud calls, spending, publication or permission expansion.

## Real generated draft and recommendations

Source assignment: `c5f5f59ecae446f6b2bc06ae9d9233dd`.
Coordination case: `coord-370ece53e97449e8bf17c21edf9af1dc`.

Qwen3.5 4B Q4 generated the typed Cedar Coordinator profile as Design worker 9
through the managed claim/submission path. The exact artifact reached Observer,
not QA-passed or completed. Source revision/artifact are pinned by the case.

| Actual local-model stage | Reported input/output tokens | Result |
| --- | --- | --- |
| Design worker 9 | 274 / 51 | Typed draft submitted to Observer; 2.98s managed receipt |
| Delivery manager | 490 / 32 | Proposes handoff planning before wider use; notes missing QA |
| Growth manager | 552 / 56 | Recommends holding the plan until independent QA |
| Operations manager | 639 / 37 | Recommends holding the sequence until QA |
| Head Chef | 707 / 50 | Recommends QA verification before proceeding; awaits Owner |

These are real generated outputs on a rehearsal brief, not scripted manager
positions. The three managers received their scoped case, and Head Chef received
all three recorded positions only after consultation completed. The case is
left at Owner review; neither artifact approval nor a downstream action occurred.
Each manager note is labeled REAL LOCAL QWEN in the preview.

Initial client errors: the Owner POST first lacked the required Origin header;
after correction the worker completed, but a manager POST used a hex UUID rather
than the required hyphenated request UUID. That uncommitted attempt was rejected.
The client resumed the same source/case; it did not delete/rebuild the history.
The table excludes that uncommitted model attempt and canceled Stop request;
it is not a complete aggregate token bill. No cloud billing was involved.

## Stop evidence and Owner practice

Stopped source: `43d9f2cd3cb8487897074131cd56926e`.
The actual sandboxed request child was still running when Owner Stop was sent.
Its exit code was -15, the runner reported ModelFailure/canceled, source state
remained Stopped, and no profile version committed. The request thread finished
about 0.17 seconds after Stop. This proves local request-child reaping and
no late artifact, not per-request backend GPU cessation.

Owner practice source: `10c08b7f8a5646169f6142b50291d3a1`.
It is clearly labeled YOUR STOP PRACTICE, queued, and has no model running.
Stopping it tests prevention of starting, not interruption of active generation.
Use the source's Run control reason and Stop run controls. The completed
manager handoff remains separate and can still be inspected.

Six temporary Office seat credentials were issued only in the isolated preview
for this explicitly requested rehearsal, then revoked in a finally block.
No plaintext credentials were saved or printed; no provider credentials were
activated. No autonomous manager loops were enabled. The preview retains the
outputs and revoked-key audit history for review.

Live Office still served build `86262190ad1c`; its ledger remained SHA-256
`3d7cb14597f545acbcb4d5e1bc13d7cc6299a47bf1bb98fa7db656565695864a`.
