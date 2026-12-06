# Owner task form and live text workflow — partial, held at QA

## Delivered software

Isolated office: http://127.0.0.1:49335/office.html?floor=20#recorded-office
Final build `2091c28af2f1`, PID74056 at verification; wide Chrome viewport1440px.
Only isolated49335 was restarted. Live8766 was not changed.

Owner form accepts title, brief, approved facts, expected output and1–3 criteria.
Public/internal text only, explicit consent; obvious credential-like text blocked.
No tools, code execution, publishing, spending, access changes or media authority.
One active run, rolling four Owner task attempts/day, ten requests/run maximum,
one Design correction and QA recheck. Duplicate uncertain submissions reuse an
ID; a confirmed submission releases that ID for an intentional new task.

Status updates and complete result cards are polled; no word-by-word streaming.
The current stage's confirmed dispatch event distinguishes actual requests from
authorization/checking. The scene follows the working seat when Follow mode is
enabled. Inspecting older cards disables following. Stop is beside the scene.

## Actual real task — not a completed full chain

Task: First task guide for the isolated office. Draft is saved separately in
`FIRST_TASK_GUIDE_DRAFT.md`, labeled unapproved and unchanged from Design output.

Run `omni-cde43598c540446b95614a5dd98db223`:

| Stage | Actual outcome |
|---|---|
| Design / gpt-5.6-luna | Accepted six-step English guide;420 input/344 completion tokens |
| Observer / gpt-6.1-terra | Accepted Hold recommendation;1016 input/121 completion tokens; flagged ambiguous submission wording and required independent QA/human review |
| QA / gpt-6-luna | Request sent; reported completion usage exceeded512; broker rejected response, no QA receipt accepted |
| CEOs, managers, Head Chef | Not dispatched; do not infer their results |

Terminal status **Hold**, error `reported-output-budget-exceeded`.
Three logical requests, two accepted receipts. No retries to obtain a pass.
There is no current-version QA pass, formal approval or completed leadership chain.
The exact rejected response and usage value were not retained, so its precise
token amount and quality are unknown. Do not label its missing receipt a failure
of the content itself or claim QA found no issues.

## Root cause and approval boundary

The installed matching OmniRoute Codex adapter explicitly removes unsupported
`max_tokens` and `max_output_tokens` (codex.ts1539–1542); its subsequent allowlist
also excludes `max_completion_tokens`. Thus the request's512 ceiling does not
become an upstream hard token cap. The local broker rejects a reported overage
after receiving it; it cannot undo upstream subscription usage.

No ceiling was silently widened and no model was substituted. Continuing needs
an Owner decision about a suitable subscription-token acceptance allowance or an
alternative route with enforceable limits. A larger post-response allowance is
still not a guaranteed upstream cap on this adapter.

Before each of four dispatched calls in this phase, fresh read-only UI checks
confirmed one Codex OAuth Pro Lite connection, paid/extra creditsOff, default
service tier, no global override, available weekly subscription quota and5h/
weekly controlsOn. Weekly use was about68%;5h quantity was unreported. A private,
signed60second one-use proof bound the exact task hash, source revision, seat,
model and artifact version. No provider setting/key/credits were changed.
No paid API call or media generation was requested. No independent invoice or
cash-charge attestation is claimed.

## Stop results — distinguish the tests

1. In-flight attempt `omni-12677da0a4234333aa614013f00f85ad`: one authorized Design
   request was observed dispatched, but it completed before the Stop action
   reached the server. It retained one accepted draft(420 input/338 completion
   tokens) and ended Hold because no QA followed. **Not an in-flight Stop pass.**
   No extra model call was made merely to obtain a passing test.
2. Queued test `omni-edaa4a2b2c5a4786809b88ae6ddc48a8`: Owner Stop accepted before
   any proof/dispatch; statusStopped,0calls,0receipts. Current queued Stop passes.

The previous v48 in-flight test remains historical evidence only. This phase
does not newly prove in-flight Owner-form cancellation, upstream cancellation or
quota refunds. Offline tests still cover Stop races and rejection of late commits.

## Verification and preservation

- Python:293tests,289passed,4existing opt-in skipped; seven Node files passed.
- Independent review findings fixed: terminalQA Hold/version summaries; no orphan
  source when capacity rejects; session form/consent/pending-ID clearing; stale
  POST guards; Creator Studio error cannot remove Stop; dispatch-confirmed status.
- Real disposable UI tests reproduced privacy and Creator/Stop bugs before fixes,
  then verified empty/unchecked form and enabledStop under Creator500.
- Model outputs remain text nodes, not executable HTML. Media rules enabled:0.
- New Owner logical requests total4. All five model-run records are terminal.
- Both pre-existing model runs are byte-identical to the private pre-task snapshot
  `output/.omniroute-v48-runtime/before-owner-task.sqlite`.
- Live Office PID4097 and ledger SHA256 remain
  `3d7cb14597f545acbcb4d5e1bc13d7cc6299a47bf1bb98fa7db656565695864a`.
- Previous visual source ZIP unchanged. New source-only archive:
  `amo-office-owner-task-review-source.zip`,263approved files plus manifest;
  all hashes validate, signature scan passes, no runtime/SQLite/workbook/key paths.
  Signature/path screening is not proof every conceivable secret is absent.
- Archive SHA256:
  `4d7527bd8ad2b2f7062ee70b6734fd268c8586ef762ba5517fae7fab44cdda70`.
- Disposable fixture stopped. Wide office left showing the main Design draft and
  explicit QA Hold reason. No auto-resume, Git, installs or external deployment.

## Scope decisions

Owner opted out of more questions; implemented inline. Chose a useful text guide,
not an executable UI build. Kept operator per-dispatch supervision, not unattended
approval. Preserved isolated URL, prior ZIP and private snapshot, with no Git.
Rejected token overage without retry or budget relaxation. Preserved the failed
timing of the in-flight Stop attempt rather than claiming success. These choices
leave the complete live chain and new in-flight Stop verification unfinished.
