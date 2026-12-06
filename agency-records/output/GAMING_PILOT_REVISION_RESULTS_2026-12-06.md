# Gaming pilot: local worker correction and tool-access design

## Current result

The first actual local Marketing draft was returned for a missing required
claim. Its second version includes that claim and passes all four literal
source checks. It is still **returned to Worker**, not approved: the plan needs
a concrete app-use-case demonstration and a named audience-growth measure.
No CapCut, Instagram or Telegram action ran. No media was edited/generated,
uploaded, sent or published. The broader agency goal is unfinished.

Owner choices: gaming/streaming, English, audience growth, with FUTEnhance as a
reference. Audience detail and YouTube Shorts are explicitly pilot hypotheses,
not confirmed Owner choices or proven market research. No verified FUTEnhance
features, client results or channel identity were available to this task.

## Software change and evidence

`seat_runner.py` previously told all department workers to put approved actions
in a `copy` field. The new content plan instead uses `message`. It also did not
send the pinned contract's field-specific source checks to the model.

Added `required_source_checks` to the model packet for writable fields with
supplied source keys; locked equality fields remain filled by the Office.
Instructions now refer to the check's named field rather than hardcoding copy.
QA enforcement, claim/token/time limits and authority are unchanged.

The new test failed first for both copy and message packets (missing checks),
then passed with the patch. It tests actual runner-to-model boundary data and
typed output; it does not prove a model will obey. The changed packet and QA
feedback are possible contributors to the successful correction; this was not
a controlled experiment isolating the prompt's causal effect.

## Real local calls

All calls used `qwen3.5:4b-q4_K_M` over loopback, not OmniRoute or a paid provider.

| Call | Reported input / output tokens | Managed elapsed | Observed outcome |
| --- | --- | --- | --- |
| Original Marketing draft | 540 / 110 | 5.35 s | Message omitted exact claim; QA pass blocked, version returned |
| Returned Marketing correction | 941 / 152 | 5.91 s | Same task and source, new version includes claim and CTA |
| Qwen QA advisory on v2 | 892 / 102 | not recorded | Recognized corrected wording; did not establish strategic usefulness; no automated decision |

No efficiency improvement or general reliability is inferred from these three
observations. The second input includes additional feedback as well as the
field-specific checks, so token differences are not prompt-only overhead.

Pilot ledger: `output/.gaming-pilot-p45x7v3h/ledger.sqlite` in a private directory,
database mode 0600. It is a separate internal rehearsal, not imported into the
main isolated Office's saved run list. No assertion that its cards are visible
there is made. Assignment: `c1e52b85819a4c4c8de7d27aca0f9c8a`.

- v1: `d9e10ecc938d96262a6319f1813c62697581378e2d4a1f9edc3b2372721d837e`
- v2: `9dc37ea8419919a1b0384111629bd21a6c19b5658583fff672455f95a1631eea`

The original artifact is byte-identical after correction. Codex-operated
Observer and QA actions are labeled as such. QA's notebook records the local
model's advisory finding and the separate Codex quality concern. All four v2
source checks are true, but QA returned it for a concrete app use case and
measurement rather than treating literal compliance as campaign quality.
No manager recommendation or Owner acceptance was fabricated.

## App-access design

`APP_TOOL_ACCESS_DESIGN_2026-12-06.md` maps the existing Graphify-only executable
gateway, proposed app routes, per-role scope, credential separation, approval
binding, idempotency, Stop limits, Tool Access screen requirements and acceptance
tests. It is a proposal, not new service authority or implemented app adapters.
Activation still requires selected assets, account/destination, compatibility,
cost verification and explicit Owner permission. Existing media-off/no-paid
boundaries remain unchanged.

## Verification / release

- Focused department tests: 13 passed.
- Full Python suite: 319 ran in 15.971 s, four opt-in skipped, all others passed.
- Twelve Node suites passed, zero failures.
- Independent read-only reviewer approved the scoped patch; separately ran 21
  department/runner tests and three worker-isolation tests. No blocker found.
  Deferred minor: a dedicated absent-optional-action packet test. Code inspection
  shows missing optional keys are omitted; supplied-action cases are tested.
- Reviewer did not evaluate real-model reliability, prompt causality or token
  efficiency. Those are not claimed verified here.
- Initial restart probe had a relative-file-URI error. The stop call nevertheless
  ran in that orchestration; this was a sequencing mistake. A corrected absolute
  probe then confirmed all six saved preview model jobs were terminal before
  restart. No active model work was present in the authoritative saved jobs.
- Isolated preview only restarted; build `adbb374148cf` on port 49335 responds
  HTTP 200. No app UI change is claimed for this CLI-prompt patch.
- Live ledger unchanged: `3d7cb14597f545acbcb4d5e1bc13d7cc6299a47bf1bb98fa7db656565695864a`.
- Source-only package `amo-office-field-constraints-review-source.zip`: 276
  approved source files; CRC and every manifest hash verified, including current
  runner bytes. SHA-256 `68501ab778bcb543e706ccd53a720db2df184cadd27207716744459c1179d63c`.

No live/provider keys or grants were issued; only disposable rehearsal seat
credentials were rotated. No new services, dependency installation, Git work,
paid credits or media actions. No capability-count increment claimed.
