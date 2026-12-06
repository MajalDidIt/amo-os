# Agency recovery and remaining-goal audit

Date: 2026-12-06 (Asia/Tehran). Status: **Rebuild in progress, not complete.**

## Fresh findings

The v48 source checklist has 100 numbered targets: 89 checked, 11 open.
Checked entries are historical implementation/evidence claims, not 89 newly
reverified capabilities. The older goal-coverage narrative ends at 84 checked;
its count and December 4 live/API observations must not be used as current state.
No lifecycle or checklist status was changed by this audit.

Current loopback probes found no listener on live office 8766 or isolated preview
49335; Ollama 11434 accepted a TCP connection. A port check does not prove model
generation. No service was restarted and no provider/model call was made.

## Actual ledger recovery rehearsal

Source: `output/.omniroute-v48-runtime/ledger.sqlite`.
New private directory: `output/.recovery-rehearsal-2026-12-06/` (0700).
New backup: `preview-backup.sqlite`; new restore: `preview-restored.sqlite`
(both 0600). Existing files were not overwritten.

Used the shipped `ledger_backup.snapshot` and checksum-bound `restore`, then
read the restored database independently. Both SQLite integrity checks returned
`ok`. All tables, row counts, full SQL dumps and decoded model jobs matched.

| Table | Rows |
|---|---:|
| runs | 17 |
| omni_task_runs | 6 |
| coordination_cases | 6 |
| creator_rules | 1 |
| request_receipts | 16 |
| agent_keys | 8 |
| agent_key_events | 48 |
| department_controls | 0 |
| seat_profiles | 0 |

These are isolated-preview records, not evidence that eight production workers
are activated. Credential values and hashes were not printed or exported into
this report. The private ledgers must not be shared as source packages.

Backup and restored file SHA256:
`ae8181413182a58283a19b082332c749f1f23a9f407e41a36b72e631836bfacc`

Full SQL dump SHA256:
`1cdcf38e250baf7d41d790647246044f4186d2f7fea0a31502492ab190aebe7d`

The main task remains Owner review: nine cumulative requests, eight accepted
receipts, all three current-version QA criteria pass. The armed Stop rehearsal
remains Stopped: one request and zero accepted receipts. All six model jobs are
terminal; restoring data did not replay them.

Source and live ledger file hashes remained unchanged. Live ledger SHA256:
`3d7cb14597f545acbcb4d5e1bc13d7cc6299a47bf1bb98fa7db656565695864a`.

Fresh targeted regression command: the project's existing Python runtime with
`-B -m unittest test_ledger_backup test_qa_resume test_omni_task_runner
test_billing_proof test_runner_preview -q`. Result: **40 tests, all passed**.
File ownership and modes were independently checked: owner `amomajal`, directory
0700 and both ledgers 0600. These regressions use disposable data; they are not
additional real-model calls or a full-application browser acceptance test.

The 264-source-file review ZIP also passed ZIP CRC, every manifest SHA256 and
the shipped export credential-signature scan. ZIP SHA256:
`3ec4ad3023f787a0b03fa5b284a59059e877de072a3b51ae636127a5e4d5b5e3`.
Signature matching is limited; absence of matches is not proof of no secrets.

**Proven:** SQLite backup, isolated restore, queryability and exact data retention.
**Not proven:** clean-machine app startup, restored credential usability, external
provider availability, model weights, OS/key-store recovery, or device-loss safety.
Same-device copies do not protect against loss of the Mac. No claim is made that
the filesystem is encrypted or that an off-device copy exists.

## Eleven still-open targets and acceptance evidence

| Target | Required next evidence |
|---|---|
| 60 — approved external action | Separately confirmed just-in-time action, exact destination/payload, audit receipt; no generic execute permission. |
| 61 — reserved floors | Owner organization decision on which floors can be empty, then occupancy/navigation tests without deleting roles. |
| 66 — project isolation | Authenticated safe preview flow: project filter scopes work while Owner decisions remain global; Owner acceptance. |
| 79 — accessibility | Keyboard plus actual screen-reader reading order/announcements for every critical flow. |
| 80 — visual quality | Owner walkthrough of entrance, 3D floors, avatars, tasks, readable evidence, loading/error/locked states. “A+” is not a self-awarded test result. |
| 84 — worker isolation | OS-enforced denial of Owner session, unrelated files, key stores and ambient integrations; environment scrubbing alone is insufficient. |
| 86 — credential separation | Verify all used routes resolve through approved secret storage, never prompts/browser state; revocation/expiry and principal isolation tests. Existing seat and gateway keys serve different purposes. |
| 87 — cancellation | Maintain transport/client Stop evidence and separately establish upstream computation/quota behavior; do not infer refunds. |
| 93 — floor pause | Real isolated authenticated pause/resume: no new dispatch/claim, evidence remains readable, explicit resume; Owner walkthrough. |
| 98 — clean-machine launch | Isolated installation/launch from package with declared runtime/model prerequisites; no ambient dependency assumptions. This ledger-only restore does not close it. |
| 100 — complete release audit | Requirement-by-requirement proof, fresh runtime evidence and user acceptance; resolve all preceding gaps. |

## Original outcomes beyond the 100-target register

- 220 preview seat bindings were established in prior work, but complete quality
  validation for every worker is not demonstrated by the eight-seat text pilot.
- Choose models by observed task performance and difficulty, not the unverified
  assumption that a model-family name guarantees design/coding/research quality.
- General model-selected tools, token/speed improvement and least-privilege tool
  execution remain incomplete; installed/catalogued tools are not agent grants.
- Tester lenses and matched ballots are synthetic. Real niche-community
  engagement, business outcomes and general worker creativity rankings are not
  established. Keep human judgments separate from measurable outcomes.
- Markdown assignment notebooks exist, but this is not unrestricted shared-folder
  access. Preserve source files, exact artifact versions and independent review.
- Owner marketing notes still require a specifically selected source and a
  measurable brief; do not ingest unrelated private folders automatically.
- Offline lessons exist; Owner mastery and a full power/network-loss exercise
  remain unverified. Prior Agency project reuse and visual-reference alignment
  also need fresh source/reference verification, not historical summaries alone.

## Next engineering slice

First verify the isolated floor pause path against the actual OmniRoute runner:
pause must stop new requests even when a subscription proof was previously issued,
retain prior receipts, and require explicit resume. Use offline HTTP/transport
fixtures first; no new keys, paid credits or live deployment. Then validate the
Owner/project/3D walkthrough rather than adding more untested seats.

Acceptance for the wider goal remains unchanged: at least 100 distinct delivered
behaviors, a visually accepted rebuilt office, role/task-aware model and tool
operation, truthful testing/rankings, governed Markdown communication and usable
offline instruction. This recovery test does not substitute for those outcomes.
