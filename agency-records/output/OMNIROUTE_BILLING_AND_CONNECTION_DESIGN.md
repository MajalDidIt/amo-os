# OmniRoute billing verification and isolated connection design

2026-12-05. Status: billing mechanism inspected; implementation and new manager
credential creation pending the confirmation below. No inference performed.

## Billing findings — live UI, not historical workbook estimates

- The connected Codex provider is OAuth, with one account marked Pro Lite.
- Extra credits are Off. No global service-tier setting is selected.
- A fresh quota refresh reported 61% weekly usage. Five-hour quota was unavailable;
  the UI explicitly reported partial quota availability.
- The Pricing page describes token cost calculations, uses built-in defaults,
  has zero user overrides, and has never automatically synced pricing.
- These USD counters are accounting estimates. They do not prove an actual
  per-token invoice or a cash charge. Subscription invoices, purchase price,
  remaining credit balance and an upstream billing guarantee were not available
  on the inspected management pages. Do not promise that all future calls are free.
- Expected resource consumption is shared subscription quota. Creating more keys
  does not add model capacity or separate upstream account quotas.

## Existing Head Chef policy — read only

Key record: 9a91bb7e-0e4d-4d0b-a5c8-8989cfd1331a.
Enforced chat model: codex/gpt-6.2-sol. Management access disabled.
Own usage visibility enabled, shared quota visibility disabled.
All models, endpoints and active connections allowed; no expiry configured.
USD quota disabled; maximum active sessions zero (unlimited).
Enforced chat model is not a general all-endpoint restriction.
No existing key policy was changed.

## Proposed connection design for approval

Retain the Python Office stack and existing stop/revision/isolation controls.
Primary: server-side gateway adapter in a new isolated candidate, not a second
independent runner or changes to the live Office. Existing local Qwen stays
available as an explicit selection, never an automatic cloud fallback.

Alternatives: embedding keys in workers/browser is rejected for credential
exposure; merely importing a metadata map is insufficient for real execution.

1. Resolve the 217 verified seat bindings only on the server. Keep gateway keys
   distinct from Office claim credentials. Store new manager secrets in macOS
   Keychain, not source, notebooks, JSON maps, browser assets or exported archives.
2. Create three distinct manager keys named [private identifier],
   AgencyPortfolioGrowthGPT62Sol and [private identifier], associated
   respectively with office/portfolio-delivery, office/portfolio-growth and
   office/portfolio-operations. Match Head Chef's enforced model, but recommend
   narrower chat-only/model-only access and one simultaneous request per manager.
   Management access remains disabled. Do not silently duplicate the broad
   Head Chef endpoint policy or repurpose the four existing spare keys.
3. Use only the existing loopback tunnel endpoint; reject redirects, model
   changes, fallback and unavailable billing/approval evidence. No automatic
   inference dispatch during connection or startup.
4. Require Owner approval of each initial synthetic English pilot before
   consuming shared subscription quota. No extra credits, paid fallback,
   auto-purchases, private customer input or unattended 220-seat activation.
5. Bind output to the current assignment and revision. Stop cancels local work
   and rejects late output, without claiming guaranteed upstream cancellation.
   Worker/observer/QA/CEO/manager/Head Chef review boundaries remain unchanged.
6. Expose sanitized route, connection status, quota caveat and review state in
   the isolated Office. Do not expose keys or suggest model availability grants
   file, publishing, spending or access-change authority.

## Acceptance and validation

- 220 unique bindings after new manager keys exist; no shared manager credentials.
- Catalog GET authentication for each new key; no inference for this check.
- Tests for wrong seat, disallowed route, stale revision, exhausted approval,
  missing credential, redirect, gateway outage, bounded output and Stop/late reply.
- Offline test transport is explicitly labeled simulated, not a real model pass.
- Browser shows actual server-reported routes and separate disconnected, gated,
  running, stopped and failed states.
- A real inference/quality pass remains unproven until an Owner-approved pilot.
- Live Office PID 4097, port 8766 and ledger fingerprint remain unchanged.
  Baseline SHA-256: 3d7cb14597f545acbcb4d5e1bc13d7cc6299a47bf1bb98fa7db656565695864a.
- Keep prior v46 source ZIP intact; create a separately named candidate if approved.

## Confirmation needed at credential creation

The new persistent manager credentials expand access to shared upstream quota.
Confirm the three recipients, model and narrower safeguards above before the
browser's Create API Key action. This confirmation does not approve inference,
extra credits, spending or deployment to the live Office.
