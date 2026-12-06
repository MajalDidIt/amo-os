# Marketing content plan implementation plan

Goal: add a source-pinned, versioned Marketing content plan using the existing
department workflow, not a second campaign engine. The broad approved agency
build and latest niche-pilot request are the execution authority. No niche is
chosen on the Owner’s behalf.

Design: `content-plan` source has campaign name, audience, objective, approved
claim and CTA. Artifact has audience/objective, positioning, three pillars,
three to seven schedule entries, a campaign message containing exact approved
claim/CTA, measurement method and limitations. Generic editor/preview renders
these fields. Literal checks do not prove strategic quality or audience impact.
Schedule entries are plain-text draft rows, not executable schedules.

Constraints: existing isolated source only; no Git, new credentials, provider
calls, paid credits, media or publishing. Existing orders retain pinned contracts.
No extension of execution budgets or permissions. Current text model token limit
may be too small for a full plan; manual draft submission remains available.

One task / shared interfaces: contract catalog → generic Owner form, worker
editor, typed validation, Observer and QA → existing CEO/council. All use the
same pinned contract; no separate endpoint is needed.

- [x] Add a synthetic case to `test_department_work.py`; confirm missing-template
  failure, then verify wrong objective/claim/action cannot pass, empty/short
  pillar/calendar lists reject, and corrections receive a new version.
- [x] Add the contract to `work-contracts.json`; focused suite passed (12 tests); full suite ran 318 tests, four opt-in skips, all others passed.
- [x] Verify actual form/editor/review rendering in a disposable browser fixture;
  use synthetic facts only and do not touch current preview jobs.
- [x] Update Department Studio and niche-pilot documentation; independently reviewed, no blocker.
- [x] After terminal-job check, reload only the isolated preview, check catalog
  availability and retain source export plus validation evidence.

Review focus: missing/extra source fields; wrong audience/objective; claim/CTA
hidden only in verification notes; incomplete lists; stale artifact versions.
Covered by existing generic source/version tests plus new content-plan tests.

Ruling: retain the existing isolated source tree and no-Git recovery packages,
not a new Git worktree. This preserves the user’s no-Git/live-unchanged boundary;
rollback relies on snapshots and packages rather than commits.
Ruling: no automatic ranking or strategic truth check. Human review must judge
coherence, feasibility and unsupported promises; literal checks alone can pass
a poor strategy. This limitation must remain visible in documentation.

RED: both new targeted tests failed because `content-plan` was absent.
GREEN: all 12 department tests passed with the new catalog contract.
Browser: commissioned synthetic work, entered the actual artifact fields,
forwarded through Observer, inspected the actual QA artifact and passed it to
Section CEO. No model used. Disposable fixture lacks OmniRoute routes, so its
unrelated existing model panels report unavailable/JSON errors; no model panel
or real connection was used in this test. Initial test-key API request without
Origin was rejected 403; retry with the required loopback Origin succeeded.

Final review: approve with minor nits. Clarified that optional CTA applies only
to the campaign-draft template, not this content plan. Deferred minor: explicit
wrong-audience and overlong-list tests for this template; generic validator
currently enforces these boundaries. No authority/privacy or functional blocker
found. Reviewer did not independently repeat browser/full suite or inspect
production data. Strategic coherence, misleading use of verbatim claims,
schedule realism and efficacy are not claimed verified by literal gates;
existing documentation requires human review for them.

Release evidence: six saved model jobs were terminal before isolated restart.
Build `8d74e2cf0969` on port 49335 serves the new catalog. Twelve Node suites
passed. Fresh source-only archive `amo-office-content-plan-review-source.zip`
has 276 approved files; CRC and every manifest hash verified, SHA-256
`0750222f15180860e13d73b276aad5a30c38488a401cc5f256ad077e2bf0363b`.
Live ledger remained `3d7cb14597f545acbcb4d5e1bc13d7cc6299a47bf1bb98fa7db656565695864a`.

First real local task: after Owner chose Gaming/streaming, English, audience
growth, one local Qwen 4B content plan was generated in a new private pilot
ledger `output/.gaming-pilot-p45x7v3h/ledger.sqlite`, assignment
`c1e52b85819a4c4c8de7d27aca0f9c8a`. Audience/channel were explicitly operator
hypotheses, not claimed Owner choices. No FUTEnhance features were asserted;
public search found no verified exact-match brand source.

The generated message omitted the exact required claim. Codex-operated Observer
forwarded that version and Codex-operated QA attempted the literal source gate;
the pass was rejected. QA returned version
`d9e10ecc938d96262a6319f1813c62697581378e2d4a1f9edc3b2372721d837e`
to Worker with the precise missing-claim finding. This is a genuine worker
generation plus deterministic gate/manual-review test, NOT autonomous model QA,
a successful campaign, or proof of audience growth. No corrective run launched
while the Owner asked about app integrations. Disposable seat credentials stayed
inside the private rehearsal; no live/provider key or service was activated.
