# Prior Agency source reuse — 6 December 2026

## Inspection scope

Read-only inspection of `/Users/amomajal/Desktop/agency-os/src/services/delivery.ts`,
`lifecycle.ts`, and `delivery-billing.ts`. No database, dump, customer records,
credentials, migrations or old service processes were imported or executed.
These are source observations, not proof the older Agency is deployed or correct.

## Reuse decisions

| Observed contract | Where observed | Application to this Office | Boundary |
| --- | --- | --- | --- |
| Project tasks validate the assignee’s access; dependencies must share a project | `delivery.ts`: `assertAssignable`, `addDependency` | Preserve seat-scoped inboxes and validate project identity before expanding cross-floor work | A free-text project label is not an access boundary; do not claim tenant isolation |
| Lifecycle checks permissions, allowed transitions, dependencies and evidence before moving a record | `lifecycle.ts`: `transition`, `check` | Retain governed transitions instead of allowing a model to mark itself accepted | Existing Office enforcement requires its own tests; no TypeScript code was ported |
| Approval preview fingerprints current delivery history and billing version | `lifecycle.ts`: registered `record.transition` preview | Bind decisions to exact artifacts and expected revision; keep old receipts after revisions | An earlier QA pass cannot approve later edits |
| Execution rechecks accepted status, executed approval, latest history and latest terms | `delivery-billing.ts`: `prepareDeliveryInvoice` | Recheck authority and current version immediately before effects; stop on stale evidence | No billing or financial effects enabled here |
| Billing job has a deliverable-scoped idempotency key and atomic invoice/job attachment | `delivery-billing.ts`: `queueDeliveryInvoice`, `prepareDeliveryInvoice` | On unknown response, inspect receipt before retry; prevent repeated effects | Existing Office receipts are separate implementation, not inherited proof |
| Paused or cancelled work cannot prepare an invoice | `delivery-billing.ts`: `prepareDeliveryInvoice` | Preserve Stop/pause fences through every handoff and completion write | Local cancellation does not prove upstream inference cancellation |

## Delivered in this pass

Added “Which version are you approving?” under the local Owner field guide’s
brief lesson. It teaches exact-version review, recommendation versus authority,
unknown-write reconciliation, and a synthetic v1/v2 publishing-boundary exercise.
The lesson does not store answers, execute a workflow or make a model call.

## Acceptance and validation

- The lesson must identify task, artifact version, review evidence and authorized
  action separately; it must not describe a QA pass as Owner approval.
- The v2 exercise must reject using v1 evidence to support a new publishing claim.
- Verify served HTML contains the new lesson after an isolated-only restart.
- Inspect the live ledger checksum against the previously recorded value.
- No capability-count increment: this strengthens existing teaching, not a new
  independently completed capability or proof of Owner mastery.

## Not carried forward

Financial issuance, customer data, legacy permissions and legacy workflow engine
are intentionally not connected. Canonical project identity and authenticated
project-flow acceptance remain unfinished. The source contracts above inform
the design; each future integration needs its own scoped tests and approval.
