# Owner entrance: model handoffs in the decision desk

Status: implemented and verified in the isolated preview, not live deployment.
Build: `e26c4c97e8f6`. URL: http://127.0.0.1:49335/

## Delivered behavior

- The authenticated Owner lobby now reads the existing bounded model-task
  records alongside the normal decision inbox. Previously, the completed model
  chain was visible only in the separate Robot Office.
- Shows actual run title, status, stage, cumulative request count and current-
  version recommendation. Recommendations and QA evidence are progressively
  disclosed, with explicit human-review/no-action authority language.
- Stop rehearsals are separated from ordinary work. The exact saved run link
  opens a separate office tab/window and selects that run after authentication.
  Manually changing selection remains respected during subsequent refreshes.
- Directory search is available through “Find a worker or assignment” rather
  than occupying the primary decision path. Search controls remain keyboard
  accessible and are still cleared/disabled on lock.
- Corrected the blueprint's misleading “NO PROVIDER KEYS” label to “DIRECTORY
  VIEW · NOT CONNECTION STATUS.” Standard local seat execution and the separate
  bounded OmniRoute preview are described as distinct paths, not a cloud
  fallback or general tool-access grant.

The overview uses GET only, no-store, a five-second request/body deadline and
captured key/epoch checks. Clearing the Owner desk invalidates pending overview
reads. Errors, unsupported endpoint, empty result and current saved evidence are
distinct; a failed refresh does not retain previous private results. No tokens
are stored in localStorage, URLs, logs or this report.

## Tests and actual browser checks

An independent read-only review found two gaps: unversioned receipts could match
missing versions, and the initial tests covered mapping but not async session
behavior. Added a failing unversioned-advice regression, fixed selection to
require a nonempty real version, and verified the corrected result.

Nine Node suites passed, including:

- Unknown or stale versions never represented as current recommendation/QA pass.
- Stop records separated from work; exact encoded links; no input mutation.
- Actual overview component logic tested at DOM/request boundaries for clear
  while reading, changed key, overlapping refreshes, unsupported endpoint,
  empty/malformed records, denied access and timeout.
- Exact saved-run URL selection, preservation of a user's current selection,
  unknown-ID fallback and preference for newly submitted work.

Full Python suite: 312 tests ran in 17.462 seconds; four opt-in skips, all others
passed. The two existing directory browser scripts were updated to open the
new disclosure. They were not executed as standalone browser scripts this turn;
the actual search disclosure and enabled query field were exercised through
the controlled browser instead.

Actual isolated UI displayed two saved work runs and four Stop checks, with the
first guide's Head Chef hold and human-review boundary. Clicked its latest armed
Stop link: a separate Office tab opened and selected exactly
`omni-2af2390035254a2381bde5e87f2bd699`; it showed Stopped, one request, zero accepted
results. Clearing the lobby Owner key immediately removed all private run
titles/recommendations. Wide layout measured 1280/1280 viewport/document width;
a per-tab 390px check measured 390/390. Temporary device emulation was cleared.

## Data preservation

No model request, task creation, decision, credential issue, provider change,
paid-credit change or media action was performed. Only the isolated preview
process was restarted to load changed assets. It remains running.

Preview full SQL dump still matches the recovery snapshot:
`1cdcf38e250baf7d41d790647246044f4186d2f7fea0a31502492ab190aebe7d`.
Live ledger SHA256 remains:
`3d7cb14597f545acbcb4d5e1bc13d7cc6299a47bf1bb98fa7db656565695864a`.

Source-only package: `amo-office-owner-handoffs-review-source.zip`, 268 approved
files. Export credential-signature scan passed; signature scans are limited.
No private runtime/ledger/credential files are in the approved export list.

## Remaining work

This is a functional Owner-entrance upgrade, not a self-awarded A+ design grade
or completion of all 100+ capabilities. Screen-reader/device testing, full Owner
acceptance, broader model/tool routing and every-worker operational validation
remain incomplete. The overall goal stays active. Continue simplifying secondary
controls and verifying the organization floor by floor, without treating saved
model recommendations as authorization.
