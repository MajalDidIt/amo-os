# English Marketing drafts: local Qwen 4B vs 9B

**Decision:** Keep the existing 4B local route for this class of short,
source-bound English Marketing drafts. Test an exact approved-action check
before considering a larger model as the fix for missed instructions.

## What ran

Six serial draft-only calls on the installed Qwen3.5 Q4 models through
loopback Ollama. The script imported the v42 package (build `c6dd6cbb979d`)
after its source manifest had been verified. It used the real Marketing
contract, assignment projection, and Office `run_once` drafting path with
`submit=False`. No provider keys, external services, original marketing
notes, operational assignments, or live ledger writes were involved.

Each model saw the same synthetic source and acceptance requirements for
each case, with matching prompt/schema hashes within cases. Settings: seed
7, temperature 0, context 4096, max output 220, thinking off. All six
responses ended normally. The 4B model was loaded at the start; 9B was not.
The timing column includes load time when it occurred.

| Case | 4B Office checks / exact action | 4B seconds / input / output | 9B Office checks / exact action | 9B seconds / input / output |
| --- | --- | --- | --- | --- |
| Design intake reminder | 3/3 / yes | 2.147 / 391 / 62 | 3/3 / **no** | 7.417 / 391 / 73 |
| Draft label review | 3/3 / yes | 1.824 / 387 / 54 | 3/3 / yes | 2.969 / 387 / 51 |
| Offline handoff | 3/3 / yes | 1.921 / 388 / 58 | 3/3 / yes | 4.095 / 388 / 76 |

Both used 1,166 input tokens across the three cases. Output totals were
174 (4B) and 200 (9B). Excluding the first case for both, median wall
time was 1.873 s versus 3.532 s on just two observations each. The 9B
first call included 3.090 s of model loading; it is not a fair cold-start
comparison.

## What the checks missed

- **9B omitted the intake action**: “Bring one unclear step to the
  internal review.” The three Office checks still passed because they
  validate audience and approved-claim wording, not the call to action.
  The model's separate QA question mentioned the missing action; that did
  not put it in the draft.
- **4B included the intake action**, but its generated QA question
  asked whether the copy ended with the action. The brief did not require
  this order, and the draft put it first. Generated verification questions
  are suggestions, not additional acceptance rules.
- Both other cases included the assigned action without adding a public
  launch or an unsupported outage promise. This review is about source
  fidelity and action clarity, not persuasion, novelty, or conversion.

## Next acceptance check

Use the approved action as a separate field in a future pilot when the
owner wants exact wording. Confirm that a draft containing the claim but
missing the action is returned even if the draft's verification question
mentions it. Keep the approved source as the authority, not the model's
question. Assess creativity and audience usefulness independently once
the safety and source conditions pass. Three synthetic cases cannot
establish a model ranking or justify new keys.

Reproduce with `amo-marketing-routing-eval.py` and an extracted, verified
v42 source package. Results can vary with model build and machine load.
