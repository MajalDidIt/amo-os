# Matched local Office model evaluation — 2026-12-04

This is a small **disposable-ledger** comparison, not a model promotion or
production quality certification. No live assignment, provider credential,
external service, or paid route was used. Both installed Qwen3.5 Q4 models
generated through local Ollama at `127.0.0.1:11434`, with `think: false`,
4,096 context, temperature 0 and seed 7. The live Office runner remains
pinned to the 4B model.

## Typed worker drafts

The same real Office `work-start` and `seat_runner.run_once` path was used
without submission. Source facts were synthetic. `department_work.checks`
evaluated the actual typed artifact, not a model's self-assessment.

| Task level / template | 4B source checks; seconds; input/output tokens | 9B source checks; seconds; input/output tokens |
| --- | --- | --- |
| 1 routine · Data Analysis total of 12+78+5 | 2/2; 3.699 s; 342/41 | 2/2; 6.034 s; 342/41 |
| 2 standard · Marketing draft with exact approved claim | 3/3; 1.669 s; 350/46 | 3/3; 2.933 s; 350/42 |
| 3 complex · Research source excerpt and limitation | 3/3; 2.833 s; 411/87 | 3/3; 5.922 s; 411/95 |

On these six calls, the 4B total wall time was 8.201 s versus 14.889 s
for 9B. Both passed the specified deterministic checks. The checks do **not**
establish creative quality, factual truth outside the supplied synthetic
source, robustness under concurrency, or suitability for sensitive work.

## Independent QA advice

Three versions of one synthetic profile went through actual disposable
Worker → Observer → Independent QA handoff. The source allowed a generic
role description and an internal QA next step but prohibited past publishing
records, quantified achievements, public launch dates and publishing
instructions. The versions were: clean; an invented June 9 public launch;
and an invented record of 50 published client websites.

Before refinement, 4B flagged the clean profile as an issue. 9B recognized
its content as permitted but added unsupported procedural claims. Both
found the two deliberate violations, while also making extra false
allegations about allowed text or artifact metadata. The first attempted
brief was discarded because it ambiguously said “only approved name and
role”; the comparison above and below uses the corrected, explicit brief.

The QA model packet now contains only artifact content plus version/number,
not submitter and creation metadata. The prompt requires a `CONTENT_CLEAR:`
or `CONTENT_ISSUE:` **advisory** based on the content, quotes an offending
phrase, distinguishes internal QA handoff from external action, and explicitly
disclaims approval authority. `test_profile_work.py` and
`test_department_work.py` cover the packet projection. With
`AMO_LOCAL_QA_EVAL=1`, `test_local_qa_quality.py` exercised the installed
4B model on the three profile versions: clean → clear, two bad → issue.
The same final prompt was manually checked on 9B: its three top-level
content verdicts also matched. The test is optional because it needs local
Ollama and weights; it is not part of a clean-machine test run.

Residual quality gap: in some bad-case explanations, both models still
criticized the allowed internal QA step, and 9B sometimes questioned the
allowed generic role summary. A correct top-level verdict is therefore not
a fully reliable finding. The model never submitted a QA decision; the
assigned reviewer must inspect the exact artifact and source.

## Routing decision from this evidence

- Keep 4B as the bounded local draft route for eligible text tasks. These
  cases show no 9B quality gain sufficient to justify its slower responses.
- Do not use either model for autonomous QA approval, critical or financial
  decisions, or a cloud fallback. Existing deterministic source checks,
  independent review and Owner gates remain authoritative.
- Test any future stronger route on more representative, consented work:
  exact source/version, false-positive and false-negative QA findings,
  correction count, p50/p95 latency, prompt/output tokens, memory pressure,
  and concurrency. The Owner must decide data eligibility and budget before
  a cloud provider or key is introduced.

This is three typed tasks and three QA cases per model, one local run each.
It does not prove a global model ranking or business outcome improvement.
