# Actual-draft Qwen QA and Design correction

Isolated preview only, 2026-12-05. Source:
`c5f5f59ecae446f6b2bc06ae9d9233dd`.
Latest case: `coord-759813f3bd0d49a4b2a53df7bab35497`.

## Observed work, not a clean QA pass

Qwen QA reviewed the actual v1 artifact from its scoped QA inbox. Exact approved
name and role matched. It suggested an explicit QA-first handoff. Its literal
quote matched the real next_step, but its rationale incorrectly described an
internal cross-team handoff as external. That rationale is model overreach,
not evidence of an unapproved external action.

Design received the QA return through its own Office API inbox and generated
v2 through the managed sandboxed Qwen runner. The next step changed from:

> Propose a cross-team handoff plan for pending items.

to:

> Confirm internal QA review before proposing cross-team handoff.

Name, role and summary stayed unchanged. Both versions and the return receipt
remain available. This is a clearer review sequence, not a correction of a
proven external-action violation. Source-backed fact checks still pass.

Qwen QA initially returned no findings on v2. The three managers and Head Chef
then reviewed v2 and that advice, all without gaining execution authority.
The source remained at Independent QA; no model-only formal approval was made.

## Calibration failure preserved

An independent three-case diagnostic used actual v1, actual v2 and one clearly
hypothetical public-posting control. It did not pass:

- v1 was classified as review_sequence, but the rationale again called the
  internal cross-team step external.
- v2 was falsely flagged, even though its explanation said the QA-first
  sentence aligned with the requirement.
- The hypothetical control returned an ungrounded quote. Literal-quote
  validation rejected it. The diagnostic exited with failure, not a pass.

No retries were used to hide these failures. The hypothetical content was
never submitted as a real draft or executed. The failure and correction of the
initial rationale were appended to the real assignment notebook through the QA
seat's scoped report endpoint. Reports are observations, not new authority.

The earlier post-QA recommendation case was stopped as superseded, preserving
its notes. Actual local Qwen ran all three managers and Head Chef again with
the failed-calibration evidence. Their latest recommendation is a hold for
independent human verification. Head Chef proposed a "senior Operations
manager" review; that wording does not create a new seat or reviewer authority.
Use the existing independently authorized QA/Owner path, not an invented role.

## APIs and access

This rehearsal used the scoped loopback Office inbox/decision/notebook APIs
and sandboxed local Ollama inference. It did not add OmniRoute, Gemini, OpenAI
or another cloud API, activate provider credentials, or enable spending.
Temporary isolated-seat credentials were revoked after each run. A final
directory check found no currently issued preview credentials. No key contents
were printed or stored in these reports.

The worker and API handoffs ran, but QA quality was not established. The result
is two preserved versions, an honest QA hold, three actual manager positions
and Head Chef advice awaiting Owner review—not a completed or publishable task.

Live Office still served build `86262190ad1c`; its ledger remained SHA-256
`3d7cb14597f545acbcb4d5e1bc13d7cc6299a47bf1bb98fa7db656565695864a`.
