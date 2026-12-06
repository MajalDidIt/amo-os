# Agency app access — proposed design

Status: design proposal, not activated permissions or implemented app adapters.
Owner remains the only authority for access changes, publishing and spending.
Current user pilot: Gaming/streaming, English, audience growth. FUTEnhance is
a reference supplied by the Owner; its product features and official account
identity are not verified. Do not market invented features or performance.

## Current evidence

`seat_connectors.py` implements only `graphify.relationships`: a bounded local
projection from a fixed graph snapshot. Invocation requires a worker identity,
assigned typed work, active claim and current per-seat grant; it has call limits
and rechecks grant state before submission. `seat-setup.js` separately stores
plugin references. Those references do not install or authorize apps.

No CapCut, Instagram or Telegram adapter exists in this Office's current tool
gateway. This finding is about the Office code, not the availability of those
services on the Mac or in every Codex/plugin directory. A Codex connection is
not automatically inherited by agents in a separate local process.

## One primary route per app

| App / capability | Proposed first route | Worker scope | Approval boundary |
| --- | --- | --- | --- |
| CapCut editing | Verify an official supported connection for this Mac and account before implementation; do not assume PC instructions work on macOS | Editor receives only selected asset IDs, cut list, captions and a draft output destination | Explicit permission before uploading clips, controlling the app, editing media or using credits; no personal session sharing |
| Telegram review delivery | Dedicated Bot API adapter, not personal-account automation | Only allowlisted private review destination; specific approved artifact and caption | Owner approves external send; token stays in credential store; paid broadcast disabled |
| Instagram publishing | Official Meta authorization for the selected professional account | Separate publisher role, exact account/content/caption versions; no ads or unrelated messaging/moderation | Owner confirms publication and any media hosting exposure; verify actual permissions before connection |
| Analytics | Read-only connection to the chosen channel, when authorized | Only needed aggregate performance fields | Separate consent for data import; never assume publishing scope grants analytics or vice versa |

If the existing connected native service covers the job, use it. If not,
evaluate one missing connector. Do not install multiple social-management
services to solve the same publishing job. No service is selected solely
because a marketplace listing says it exists.

## Tool gateway contract

The model requests a named, typed operation, never a shell command, arbitrary
URL, raw file path or secret. The server resolves asset IDs and credentials,
checks the assignment, current role grant and limits, and records the result.
This must be real enforcement, not instructions in a prompt.

Each request identifies: seat, assignment, claim/revision, tool and adapter
version, input asset IDs and hashes, intended output, destination account/chat,
deadline, cost ceiling and idempotency ID. Unknown actions are rejected.
No raw provider or social-account credentials enter prompts or Markdown.

For an external effect, bind a short-lived single-use Owner approval to the
exact operation, account/destination, asset hashes, caption and limits. A
changed file, caption, destination, revoked grant or stopped run invalidates
the pending action. A recommendation by a manager or Head Chef is not approval.

Publishing or sending may have an unknown outcome after a network interruption.
Inspect remote status using the stored request/platform ID before retrying.
Never blindly repeat an effect because its response disappeared. Stop blocks
pending work and later commits; it does not unsend a message, undo a public
post, guarantee upstream cancellation or refund consumed credits.

## Role split for the first media use case

1. Owner selects a clip they may use and specifies desired channel/audience.
2. Research/Content proposes one demonstrable use case and a short shot list.
3. Editor requests a draft edit using only that approved clip and output folder.
4. QA opens the actual rendered result: playback, duration, crop, captions,
   claim accuracy and rights check. A screenshot is not a full playback test.
5. Growth manager compares the creative with the objective; Head Chef resolves
   cross-team issues and brings unresolved decisions to the Owner.
6. Owner may authorize one private review delivery; public publishing remains
   a separate decision. Analytics starts only after authorized real publication.

This sequence is proposed, not a claim that media generation or distribution
has run. Current media-off and no-paid-call restrictions remain in force.

## Tool Access screen requirements

For every seat, display these independently: catalog reference, implemented
adapter, authenticated account, role grant, assignment eligibility, last tested
operation/date/result, cost state and next approval needed. Unknown must not
look like connected, and connected must not look like task-authorized.
Show the exact selected files/destination before any approval. Keep Stop and
grant revocation separate; revocation cannot recall files already returned.

## Implementation acceptance tests

- Draft-only mode makes zero external calls, including uploads and telemetry.
- Another seat, arbitrary path/URL, wrong account or unsupported action rejects.
- Missing/expired approval and modified asset/caption reject before dispatch.
- A repeated idempotency ID cannot create a second send/publication.
- Stop or revocation before dispatch prevents the effect; late local results
  cannot commit. Already-dispatched uncertainty is displayed honestly.
- Secrets stay out of browser payloads, logs, source exports and notebooks.
- CapCut credit/subscription cost is inspected before any chargeable operation;
  Telegram paid broadcast is explicitly disabled, not merely omitted by the model.
- Real acceptance uses one Owner-selected clip and approved test destination;
  mocks/configuration alone cannot mark an app connected or runtime-tested.

## Sources checked during the app-access discussion

- [CapCut integration documentation](https://www.capcut.com/mcp/chatgpt):
  describes the integration, PC-only prompt setup, regional availability and
  possible subscriptions/credits. It is not proof of local Mac compatibility.
- [Meta content publishing](https://developers.facebook.com/documentation/instagram-platform/content-publishing):
  professional-account publishing, authorization requirements and public-media
  fetching. Determine the actual login/scopes before requesting access.
- [Telegram Bot API](https://core.telegram.org/bots/api): developer interface
  for scoped bot operations; channel rights and paid-broadcast options require
  deliberate restriction.

## Decisions needed before activation

Owner-selected clip and usage rights; target brand/accounts; first private
review destination; allowed local versus uploaded processing; permitted media
operations; verified connector compatibility and cost; approved per-role grants.
The model key, account credential and worker grant are three different things.
