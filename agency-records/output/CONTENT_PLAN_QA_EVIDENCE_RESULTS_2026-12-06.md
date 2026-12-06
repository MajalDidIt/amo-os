# Content-plan QA evidence check — 2026-12-06

## Scope

Isolated Amo OS preview only. The live office, provider routes, keys, grants, billing, media and publishing controls were not changed.

## Change

The Marketing `content-plan` Independent QA read-only model path now receives deterministic source-check results and returns a constrained findings envelope. A finding must name one of four prose fields, use an allowed issue category, and quote exact text from that field. Invented “missing metric/window/baseline” categories and uncited claims are rejected as `CONTENT_UNVERIFIED`; neither clear nor issue advice is a workflow approval. Failed exact source checks remain visible even if the model response is invalid. Existing profile QA and other department templates retain their prior behavior.

## Verification

- New tests were observed failing before the change, then passing afterward.
- Python: 326 tests run, four opt-in skips, no failures.
- Browser-code tests: 12 passed.
- Read-only local Qwen QA of actual gaming pilot v4: 857 input tokens, 11 output tokens, `stop`; exact source checks passed and no cited finding was returned. This is not proof of content quality, community engagement or human QA acceptance.
- Isolated preview restarted with build `11c73ca1d91a` after six OmniRoute jobs were verified terminal (Hold 1, Owner review 2, Stopped 3).
- Preview SQL dump hash remained `0764a09339a4b168c5b0bba13f08cae1288362e7f5bfff41f3998694e976e969`. Live-office database raw-file SHA-256 remained `3d7cb14597f545acbcb4d5e1bc13d7cc6299a47bf1bb98fa7db656565695864a`; its last-modified date is 2026-11-29. A transient comparison of its SQL-dump hash to the raw-file baseline was a comparison of different hash formats, not a live-office change.
- Source export: `amo-office-content-plan-qa-evidence-source.zip`, 278 approved files plus manifest; ZIP CRC and every manifest SHA-256 verified. Archive SHA-256: `910e107d98b72ce2e71890adcf8c5b6e65e334f215350a6d0c283432fbddea08`.

## Limitations

The citation rule establishes that a finding points to real artifact text; it cannot prove the model classified that text correctly. Human QA must still evaluate substantive fit and production rights. The gaming pilot remains at Independent QA. No channel, footage, external account connection, media generation or publishing test was performed. No paid call was made.
