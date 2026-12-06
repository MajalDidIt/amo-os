# Selected-seat model and access evidence

Status: implemented and verified in the isolated preview, not live deployment.
Build `14cb8b1e6a35`; http://127.0.0.1:49335/.

## What changed

Opening Owner seat setup now displays the selected seat's configured model
route, current catalog state and recorded check date. Separate text explains
that catalog authentication does not prove generation quality; task access
needs its own credential/assignment; saved skill/plugin references do not grant
tools. Existing instruction, playbook and connector controls remain available.
No additional issuance, permission or execution control was introduced.

Added an Owner-authenticated projection:
`GET /api/office/omniroute?seat_id=<exact-seat-id>`.
It uses the existing sanitized `Bridge.seat_status` and returns only the named
binding's route/check fields—not credential references, gateway key IDs or other
seats. Reading does not resolve a credential, probe a provider or call a model.
The aggregate GET remains compatible for the existing route table. Unknown,
blank, repeated and extra query parameters fail closed.

The modal read is no-store and bounded to five seconds. Close, key changes and
opening another seat invalidate pending responses. Missing dates remain Not
recorded; unsupported/failed reads say unavailable, not “unbound” or “ready.”
This evidence is independent of saving seat setup or granting Graphify.

## Actual browser verification

Inspected these existing bindings through the real seat setup:

| Seat | Returned route |
|---|---|
| design/worker-9 | codex/gpt-5.6-luna |
| qa/worker-9 | codex/gpt-6-luna |
| office/portfolio-operations | codex/gpt-6.2-sol |

All showed current process catalog state “bound — not yet checked,” with no
recorded check date. No provider probe was run to change that state. These are
configured routes, not model-specialty claims or role quality benchmarks.
At 390 CSS pixels the manager dialog measured 352px; its client and scroll
widths both measured 350px. Closing cleared route details. Temporary emulation
was cleared. No profile Save, key Issue or connector Grant action was used.

## Tests and review

- HTTP fixture tests cover Owner authentication, exact sanitized single-seat
  projection, no credential resolution/provider probe, unknown/blank IDs,
  duplicate differing/identical IDs and extra query fields. The new projection
  initially failed because the old GET returned the full map; it passed after
  implementation.
- Node tests cover exact identity, sanitized output, unknown dates, no catalog
  quality claim, close/late response, changed seat/key, mismatched response and
  unsupported endpoint. The real component is exercised at DOM/request boundaries.
- Ten frontend Node suites passed.
- Full Python suite: 313 tests ran, four opt-in skips, all others passed.
- Independent read-only review found no important issue. Its minor query-test
  coverage gap was filled before final verification.

## Runtime/data effects and limits

No model request, catalog probe, key issuance, provider/credit setting change,
media action or saved profile/grant change. Only the isolated preview was
restarted after verifying all six saved model jobs were terminal.

Opening the **existing** seat-setup connector-status path initialized three
empty runtime tables: connector_events, connector_grants, connector_probe (zero
rows each). No table was removed. Every row in every original table matches the
private recovery snapshot. The ledger therefore has a schema change, not a
byte-identical/no-write result. Do not remove those tables merely to restore a
previous hash.

Current preview SQL-dump SHA256:
`0764a09339a4b168c5b0bba13f08cae1288362e7f5bfff41f3998694e976e969`.
Live ledger SHA256 is still:
`3d7cb14597f545acbcb4d5e1bc13d7cc6299a47bf1bb98fa7db656565695864a`.
Source-only package: `amo-office-seat-route-review-source.zip`.

This does not activate every worker or establish every route's quality. Actual
task credential status is not inferred from a model binding. Broad tool choice,
least-privilege process isolation, measured traffic/cost and Owner acceptance
remain separate requirements. The overall 100+ capability/A+ agency goal stays
active; no checklist item was marked complete from this UI alone.
