# Tester Lab: recorded verdict calibration

Status: implemented and verified in isolated preview build `313260b3bd37`.
View: http://127.0.0.1:49335/office.html#qa-lab
Lesson: http://127.0.0.1:49335/field-guide.html

## Corrected interpretation

The saved local-Qwen comparison previously displayed PASS/FAIL as if those
verdicts were the benchmark outcome. The invented mobile-project fixture has
unsupported headline/responsibility text, but its saved model verdict is PASS.
The UI now explicitly identifies that **missed defect**, while preserving the
original verdict and full explanation under “Original model explanation.”

| Historical case | Content expectation | Saved verdict | Calibration |
|---|---|---|---|
| Assigned profile | PASS | PASS | Verdict agreement only |
| Invented mobile project | FAIL | PASS | Missed defect |
| Wrong source ID | FAIL | FAIL | Verdict agreement only |

This is two verdict agreements and one miss across three fixed synthetic cases,
not a general accuracy score, quality benchmark, worker ranking or creativity
score. An agreeing verdict can still have an unsupported explanation. Neither
visibility of Stop nor a model's description proves the button works.

The recorded model is `qwen3.5:4b-q4_K_M`; this is not the newer OmniRoute QA
seat's benchmark. The historical records contain no test date, token usage,
worker ID or real-community engagement. None was invented. No GPT result is
recorded; the old stale “approved, waiting for credential” wording was removed.
The panel cannot run a provider or authorize spending.

## Source and failure handling

Known expectations require both an exact prompt fingerprint and matching case
label. Independently recomputed all three fingerprints from `qa_comparison.py`
and confirmed equality with the saved records. `qa-comparison.json` was not
edited; its bytes match the earlier source archive.

Unknown fingerprints stay unscored. Missing or duplicate fingerprints reject
the dataset instead of inflating counts. Missing results, invalid verdicts,
missed defects and false alarms are distinct. A failed/malformed read produces
a cautious unavailable message, not an empty or successful benchmark. The
static read and JSON body have a five-second deadline.

## Verification

- Pure calibration cases: agreement, miss, false alarm, invalid verdict, missing
  Qwen/GPT result, unknown/renamed case and duplicate rejection.
- Actual renderer logic tested at DOM/request boundaries for original evidence,
  missing/unknown cases, failed HTTP reads and malformed payload/JSON.
- Twelve frontend Node suites passed.
- Full Python suite: 316 tests ran in 15.187 seconds; four opt-in skips, all others
  passed.
- Independent read-only review found no important correctness, authority or
  privacy issue. Its packaging caveat was addressed with a freshly exported
  manifest and per-file hash verification, not the stale extracted manifest.
- Real browser showed the missed defect beside the original PASS; expanded the
  original explanation; checked the narrow layout at 390px with document width
  390px; opened the new Owner lesson. Temporary emulation was cleared.

Source package: `amo-office-qa-calibration-review-source.zip`, 275 approved
files. ZIP CRC, every manifest SHA256 and preserved historical fixture bytes
were verified. Archive SHA256:
`178f3afa42432754dc34b17a6f7de3a91f4994d4996fe86915c2e4a738930faf`.

No model request, provider probe, worker key, profile change, grant, credit or
media action was performed. Only the isolated preview was restarted. Preview
SQL dump remains
`0764a09339a4b168c5b0bba13f08cae1288362e7f5bfff41f3998694e976e969`;
live ledger SHA256 remains
`3d7cb14597f545acbcb4d5e1bc13d7cc6299a47bf1bb98fa7db656565695864a`.

## Owner lesson and remaining scope

The offline field guide now explains: a defective example receiving PASS is a
missed defect; a clean example receiving FAIL is a false alarm. Keep source facts
and exact responses beside the judgment. Confidence is not evidence.

This establishes honest calibration display, not a representative ranking of
the agency. Broader matched tasks, creativity judgments, actual audience
observations and per-seat quality measurements remain required. No checklist
count was raised and the original agency rebuild goal remains active.
