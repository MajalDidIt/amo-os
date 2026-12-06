# Expanded local model budgets — 6 December 2026

## Approved scope and delivered change

Owner instruction: “yes, increase it, let them have space.” Applied to the
isolated local Qwen paths discussed immediately before that instruction.
No cloud, OmniRoute, spending, media, access or publishing authority changed.

- New local work orders: default 2,048 output tokens; Owner maximum 4,096.
- Existing explicit saved limits remain unchanged. Legacy orders missing limits
  still use 320; no migration silently grants a larger budget to old work.
- Each actual local call above 512 output tokens uses an 8,192-token context.
  Small calls retain 4,096. Default read-only Qwen advice now requests 2,048.
- Read-only generic advice accepts up to 24,000 characters instead of 1,450.
  Workflow decision notes remain separately bounded; advice never auto-submits.
- Owner forms advertise new defaults and maximum. Work dossiers display the
  prescribed context budget separately from output tokens.
- Existing 90-second default / 120-second maximum, fixed model/loopback route,
  isolated child, Stop checks, source QA gates and claim authority remain.

Files: `work_execution.py`, `model_request_child.py`, `seat_runner.py`,
`office.html`, `index.html`, `execution-view.js`, `test_local_budgets.py`,
related default-sensitive tests, export allowlist and execution/studio docs.

## Verification

TDD: new tests first failed on absent higher budgets/context/long-advice support.
After implementation, 32 focused execution/runner/isolation tests passed.
An initial full run found three old-default expectations: paired-trial grouping,
selector reservation and no-tool draft budget. Expectations were updated for
the new defaults while retaining grouping and total-budget assertions.
Final full run: 323 tests in 15.751 seconds, four opt-in skips, all others passed.
Twelve Node suites passed.

Actual disposable browser: Owner form default 2,048, maximum 4,096; commissioned
a synthetic 4,096-token work order and observed 8,192 context budget in its
dossier. Commissioning did not launch a model. An initial selector used Subject
instead of the actual Analysis title label; inspected the form and corrected it.
The fixture's unrelated missing OmniRoute endpoints are not app connection proof.

## Real Qwen QA, not an approval

The existing gaming pilot's exact v4 artifact was reviewed through the normal
read-only QA advice path, with revision/version-fenced cancellation probing.
It returned 732 output tokens from 1,237 reported input tokens in 20.154 seconds,
4,080 characters. This fits the expanded path but exceeds the previous output
and character ceilings. Ollama subsequently reported context_length 8,192 and
approximately 3.38 GB model allocation. One memory snapshot reported 49% free on
this 16 GiB Mac; this is not a concurrency or sustained-memory benchmark.

The longer answer contains false-positive objections: it says a named measure
and time window are missing despite the artifact specifying net new followers /
subscribers over 14 days, and criticizes tool readiness despite explicit pending
authorization. Missing footage and account/asset approval remain genuine
production dependencies. Longer output is not proof of better judgment; no
automatic pass, return, manager endorsement or Owner approval was recorded from
this advice. The gaming pilot remains Independent QA in its separate private
rehearsal ledger, not the main preview's run list.

Prior evidence retained: Qwen's attempted substantive revision produced the same
normalized artifact and was rejected; its stranded claim was explicitly canceled
before manual correction. Codex-authored v3 shifted public topics toward tool
tutorials; the Observer returned it. Codex-authored v4 restored gaming as the
public topic and made apps internal proposed production steps. No model authorship
or completed media was claimed for either manual version. Earlier 320-token QA
truncated; the 512-token advisory then exceeded the old character check. No
partial/rejected advisory was treated as a valid decision.

## Stop check

A separate disposable 2,048-token claim launched the actual isolated local
request child. After observing the child launched and the request thread still
alive, an Owner Stop was committed. The supervisor returned canceled, reaped the
child and ended its local thread in 0.104 seconds after Stop; no artifact was
accepted. This is a local-request cancellation observation, not proof of GPU
quiescence, upstream cancellation or a manual browser click during inference.
Preserved test ledger: `output/.expanded-stop-rcru5ylz/ledger.sqlite`.

## Review, limitations and rulings

Independent read-only review found no blocking defect. Deferred minor coverage:
direct child rejection of boolean/4,097 output settings, and expanded combined
input-report boundaries 16,384/16,385. Policy helper and legacy boundaries are
tested; expanded input-report bound is enforced but those exact new receipt
boundaries were not separately exercised.

Ruling: preserve old/small contexts rather than silently resizing every saved
job. With a selector reservation, a just-over-512 task can use a smaller draft
context; displayed context is a budget ceiling, not observed allocation. This
is documented. Default 2,048 calls retain 8,192 after selector reservation.

Ruling: keep decision notes short; larger typed deliverables and read-only
advice are different from workflow approval notes. Expanded budgets do not grant
new tools, automatic retries, self-approval or unlimited generation.

## Isolated release / preservation

Six saved preview model jobs were confirmed terminal before the isolated-only
restart. Build `6143738ece22` is served on port 49335, with new form controls.
Full preview SQL dump hash before/after is identical:
`0764a09339a4b168c5b0bba13f08cae1288362e7f5bfff41f3998694e976e969`.
Live ledger checksum remains:
`3d7cb14597f545acbcb4d5e1bc13d7cc6299a47bf1bb98fa7db656565695864a`.
No live process, model route, original documents or canonical Task Register was
modified. No Git, dependencies, cloud calls, external connections or media work.

Source-only archive `amo-office-expanded-local-budgets-source.zip` had 277
approved files, ZIP CRC and every manifest hash verified. The execution guide
received a final documentation clarification afterward. Fresh final package:
`amo-office-expanded-local-budgets-final-source.zip`, 277 approved files, CRC and
all manifest hashes verified, including the final guide bytes. SHA-256:
`d151b57dc93c14254511942d7250f48116578270883aae676e45f854d7744d81`.

This verifies the scoped budget upgrade, not the broader agency release,
every-worker quality, real audience growth or the 100-capability goal.
