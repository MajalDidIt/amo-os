# English QA routing: Qwen3.5 4B versus 9B

**Recommendation:** Keep 4B for local QA advice. Do not promote 9B for these
review tasks or let either model approve an artifact. Both detected the
seeded issues, but neither reliably separated the actual defect from
permitted internal language. Use the Office's exact checks first, then
require a reviewer to verify evidence against the approved brief.

| Metric | Qwen3.5 4B Q4 | Qwen3.5 9B Q4 |
|---|---:|---:|
| Correct top-line advice, including clean controls | 14/14 | 14/14 |
| Expected evidence snippets present across issue cases | 12/12 | 12/12 |
| First request wall time, includes model load | 5.419 s | 9.360 s |
| Median wall time after first request | 2.278 s | 5.943 s |
| Slowest time after first request | 4.407 s | 8.149 s |
| Median input tokens | 568 | 568 |
| Median output tokens | 65.5 | 99.5 |

The 9B model took about 2.6× the warm median time and returned about 1.5× as
many tokens. It correctly limited the two-defect finding to the two actual
defects in both runs, where 4B added an unsupported criticism or implied an
absent date. This was not a general precision gain: both models treated the
allowed internal QA handoff as an external action in some issue cases.
Both sometimes criticized the approved generic summary while correctly
identifying an unrelated defect. Neither clean control was marked bad.

## What this means for routing

1. **Routine:** Run exact name, role and schema checks without a model.
2. **Standard:** Use a bounded 4B draft or advisory call when semantic
   interpretation is needed. A finding should cite the exact phrase and the
   source rule, not just a plausible-sounding reason.
3. **Complex:** If the finding adds unsupported allegations or the brief
   is ambiguous, ask the reviewer to narrow the claim or supply evidence.
   Consider a more capable model only after a matched trial measures fewer
   unsupported findings or corrections. Higher reasoning effort was not
   tested; do not assume any provider implements a comparable setting.
4. **Critical:** Keep the Owner and independent review gate. No model result
   is an approval, authorization to act, or reason to send work to a cloud route.

## Reproduce and interpret

Use the accompanying `amo-english-qa-routing-eval.py` from the Amo OS
project with the two models already installed and the local daemon idle.
Seven synthetic English profiles (two controls and five issue cases) used
the production `seat_runner.run_once` advisory prompt and actual Office
artifact projection. Each model saw identical prompt hashes for each case,
with seeds 7 and 23, temperature 0.2, thinking disabled, and a 256-token
output cap. The saved JSONL records response text, exact phrase presence,
token counts, elapsed time and prompt hashes.

Phrase presence is not proof every finding was correct. This small, serial
exercise uses synthetic QA advice only, not a production workload, model
concurrency test, role-wide ranking, or business outcome. No real Office
assignment, seat key, provider connection, paid run or routing change was used.
