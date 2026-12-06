# Earlier Agency OS — verified source reuse map

Read-only inspection on 2026-12-05. Source snapshot inspected:
`/Users/amomajal/Documents/ChatGPT/test agency/work/delivery-billing-final`.
This is a dated working snapshot, not proof of that project's current deployment.
No database, customer records, financial records, credentials or services were
opened or imported. No older application was started or modified.

The 15 November checkpoint explicitly limits its workflow results to synthetic
local-preview work and leaves real-provider/clean-host evidence open. Its old
test counts were not rerun here and are not current verification claims.

| Exact earlier source | Observed pattern | Current Office relationship / decision |
| --- | --- | --- |
| src/services/governance.ts:164–188,215–255 | Bind approval to payload and target version; reject requester's own approval; revalidate before execution | Keep v46 source-revision/artifact binding and Owner-only final planning decisions. Similarity is verified; do not claim literal code import or complete equivalence. Future external actions still need separate exact action approval. |
| src/engine/worker.ts:132,162–167,315–342 | Stable run-creation identity, lease-owner checks and bounded retry states | Reuse the discipline, not its PostgreSQL engine: retain the Office request-replay and claim checks. Do not install a second scheduler or copy old jobs. |
| src/engine/agents.ts:131–139 | Require observations for every experiment variant before proposing a change | Preserve the Office's matched conditions and explicit uncertainty. Do not auto-promote a model from a few synthetic examples or raw output totals. A larger ranking/learning system is not implemented by this map. |
| src/engine/learning.ts:2,23–35 | Accepted learning creates a new draft strategy; activation remains separate; shared evidence removes account identity/content | Treat a useful worker idea as a reviewed proposal, not a new standing rule. Keep private marketing notes out of shared playbooks unless explicitly selected and approved. No old learning records imported. |
| src/services/delivery-billing.ts:100–117 | Recheck cancellation/pause and current approval; prepare an idempotent invoice draft rather than issue it | Apply the same draft-versus-effect distinction to v46 coordination: a resolution does not publish, spend, or launch its source. Do not add finance issuance or import invoices into the Office. |

## Source fingerprints

- governance.ts: `8e2d41784d0d49b4a6dfd19087f3b53730e383b7a039ceb5e18110023e5ccfb4`
- engine/steps.ts: `5cd778e35bc359750b91df5d8e6df681e2c8582406728c52bce170c4c10832a1`
- engine/learning.ts: `3b518837c5a0857a869fd950076e694733e066cb13f7d891f183216b1b398524`
- delivery-billing.ts: `dd64da2a7dc6e3ed2c482c9a2adcfbf613fa5f92c8583f210683f1d732637e3c`

These identify inspected bytes, not a trusted signature or a live build. Line
references are to this snapshot and can change in other copies.

## Practical lesson for Owner

Separate four questions: What was proposed? Which exact version was reviewed?
Who may accept it? What may execute afterward? Approval of a useful idea is not
approval to spend, publish or change access. A small successful simulation is
not proof that customers will agree or that a model should be promoted.

Recommended reuse is already compatible with one Office workflow: retain its
SQLite ledger, versioned artifacts, current review gates and routing evidence.
Do not merge the older project's database/schema, credentials, background
workers or financial engine simply because some controls are useful.
