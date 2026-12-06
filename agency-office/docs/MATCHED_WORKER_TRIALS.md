# Matched Design worker trials

Under **Commission a coworker profile**, select two different Design worker
numbers and a Tester Lab audience. The **Commission matched pair** action
creates two separate assignments with the same brief, source facts and note.
It does not issue keys or run a model. Each worker sees only its own job.

Both submissions go through the ordinary Observer and assigned independent
QA. When both current versions pass, the Owner lobby shows **Compare profiles**,
opening the exact trial in a separate QA-floor office window.

The Owner quotes a passage from each artifact, records a usefulness preference
and a separate creatively-useful preference (A, B or tie), and explains both.
Confirm source fidelity, privacy, authority and comparable working conditions.
No score can bypass a failed QA gate. A ballot does not advance or close either
assignment. Models cannot submit the Owner ballot.

The board shows revisions and measured model/elapsed/output-token receipts
when present. A missing receipt is marked unknown, not zero. After ten distinct
briefs reviewed under the same worker pair, QA seat, audience, rubric,
declared task requirements, and time/token budget, it shows preference counts.
A changed difficulty, sensitivity, required capability, or budget gets its
own count. Unclassified cases are labeled and counted separately. This is a minimum sample rule, not statistical proof
of superiority, a universal ranking or real audience engagement. Individual
worker instructions can differ and model configuration can change; the Owner
must assess comparability. Exclude cases with material confounders.

Case exclusions retain a reason and existing evidence. Stopping a paired job,
changing its writer/reviewer, or changing the versions after a ballot excludes
the case from current counts. The same normalized brief cannot be commissioned
again for that cohort to inflate its sample. Exclusion does not stop work.

Acceptance tests: `test_matched_trials.py` verifies atomic paired creation,
private inboxes, pinned ballots, exclusions, separate preference counts and
the ten-case threshold. `test_matched_browser.js` checks the Owner's real
form, QA handoff, lobby link, ballot, mobile width and lock clearing.
