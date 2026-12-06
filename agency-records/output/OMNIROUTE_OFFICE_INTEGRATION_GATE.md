# OmniRoute → Office integration gate

Status: not connected by this work. No credential values belong in this document.

## Evidence already observed

- The Mac's loopback port 20128 is an SSH forward to remote loopback port 20128. Its SSH identity permits forwarding but refused a shell command.
- After Amo signed in, the gateway dashboard listed 235 records. Metadata-only fingerprints reconciled all 217 workbook key IDs with those records. This was inventory reconciliation, not authentication with those keys.
- All matched rows displayed All models; four also displayed 1 device. This label is not the complete routing policy.
- Two inspected samples separately enforced codex/gpt-5.6-luna and codex/gpt-6.2-sol. Both had management access disabled, all endpoints allowed, no expiration set, and USD quota disabled. These detailed observations must not be generalized to the other 215 keys.
- The Office remains a separate local service on port 8766. No gateway key has been installed into an Office worker by this audit.

## Pilot decision required

Choose the exact seat and intended task. Record the permitted data classification,
model, endpoint, request/output limit, expiration, and spending ceiling. Explicitly
approve any changes to key restrictions and any inference request. Checking a
dashboard is not approval for those actions. Portfolio manager staffing remains
unresolved; do not create manager identities or duplicate CEO keys by inference.

## Implementation acceptance criteria

1. Keep the Office assignment credential and gateway inference credential distinct.
   A gateway key cannot authenticate an Office decision or grant filesystem tools.
2. Resolve a credential only on the server side through an Owner-approved secret
   store. Never embed it in browser assets, Markdown notebooks, screenshots, source
   ZIPs, logs, prompts, command arguments, or the Office's downloadable roster.
3. Use a single approved gateway destination. Do not follow redirects or silently
   fall back to another provider. A tunnel failure produces an unavailable state.
4. Bind each request to the current assignment revision, permitted data, selected
   route and approved budget. Reject critical/financial or unsupported work under
   the existing policy unless a separately approved policy explicitly changes it.
5. Test using synthetic English input first. Verify selected model, output schema,
   token report, elapsed time and handling of missing usage. Catalog names and
   reported model names alone do not prove the underlying engine.
6. Recheck Stop before dispatch and before committing output. A late reply cannot
   advance stopped work. Report cancellation separately from upstream compute
   termination and billing, which require their own evidence.
7. Preserve Worker → Observer → independent QA → CEO and Owner decision boundaries.
   Model availability never permits self-approval, publishing, spending or access changes.
8. Test denial for the wrong seat, disallowed route, stale revision, exhausted
   budget and expired credential. Do not test these by changing production keys
   without explicit Owner approval.

## Evidence to retain after an approved pilot

Record package/build, seat ID, synthetic case ID, route, task level, data class,
requested limits, result status, artifact version, independent QA receipt,
token counts, elapsed time, rejection checks and Stop outcome. Exclude secrets
and raw customer information. One passing pilot does not activate the remaining
216 seats or establish a workload forecast.

## Remaining unknowns

All-key detailed permissions, current credential validity, provider identity,
per-seat usage, rate enforcement, price/billing behavior, secret-store choice,
and an approved pilot budget. This gate is a handoff, not a production-ready claim.
