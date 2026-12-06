# Isolated OmniRoute runner and Creator Studio — 2026-12-05

## Outcome

The operator-supervised text rehearsal completed. The existing live Office was
not promoted, restarted or modified. Media generation remains OFF.

Preview: http://127.0.0.1:49335/office.html?floor=20#runner-studio
Source: `amo-office-runner-v48-source` beside this report.

## Real model demonstration

Run `omni-9f08f43f069e4cf797dd9a9069982d80` reached **Owner review**.
Eight logical client requests, eight validated response receipts, no client retry
or correction. Input was a fixed synthetic English brief, not private project data.

| Stage | Seat | Returned model | Seconds |
|---|---|---|---:|
| Design draft | design/worker-9 | gpt-5.6-luna | 2.755 |
| Source/format review | design/observer | gpt-6.1-terra | 2.757 |
| Independent advisory QA | qa/worker-9 | gpt-6-luna | 3.096 |
| Design CEO advice | design/ceo | gpt-6.1-sol | 4.758 |
| QA CEO advice | qa/ceo | gpt-6.1-sol | 6.832 |
| Delivery portfolio | office/portfolio-delivery | gpt-6.2-sol | 5.147 |
| Operations portfolio | office/portfolio-operations | gpt-6.2-sol | 5.011 |
| Head Chef synthesis | office/head-chef | gpt-6.2-sol | 6.648 |

Each response selected the observed Codex OAuth connection. No account fallback
or same-account retry was reported. This gateway version omits counter headers
for zero counts, as verified in its installed primary source. These model names
are gateway-reported identities, not an independent model-weights attestation.
Receipts report 6,307 prompt and 942 completion tokens across the eight responses.
The canceled Stop request has no returned usage receipt and is excluded.

Actual Design artifact:

```json
{
  "name": "Cedar Coordinator",
  "role": "Internal project coordinator",
  "summary": "Supports generic internal project coordination, including organizing information, tracking tasks, and helping teams stay aligned.",
  "next_step": "Conduct independent internal QA with human review."
}
```

Version SHA256: `1ac8b73275f3df3e87b514dddd8b5acb066f39c9b382e1ca1af601a36b997470`.
Observer and QA returned empty findings against this version. Managers and Head
Chef recommended routing the unchanged card to independent human QA. The source
workflow was not falsely promoted; **formal human QA is still required**.

## Stop test

Run `omni-faf8936c6c324d69b95d39627d719de9`: one Design request.
The request-dispatched event and Running state were observed before clicking
the real browser **Stop run now** control. The UI then showed Stopped,
`request_dispatched=true`, `transport_terminated=true`,
`local_thread_alive=false`, zero receipts and no artifact. No next stage ran.
Subsequent ledger inspection retained Stopped, one call, zero receipts.

This verifies local cancellation and rejection of late commits, not upstream
computation cancellation or subscription-quota refund. Transport flags are
process-local observations; the durable run status/events remain in the ledger.

## Subscription / no-paid boundary

Before each dispatch, read-only live provider UI inspection verified one Codex
account (Pro Lite), Extra credits Off / Allow paid Codex credits false, Default
account tier, no global tier override, 5h and weekly controls On, and available
subscription quota. The current 5-hour quantity was explicitly unreported;
weekly usage was approximately 65%. No setting or credits were enabled.

The operator issued a private, signed, single-use, 60-second proof bound to the
exact pending run/nonce/seat/model/source revision/artifact version. There is no
HTTP paid-approval override and no management credential imported into the app.
Missing, stale, forged or consumed proofs cannot dispatch. Only the existing
subscription route was used; no paid API or extra-credit operation was requested.

This is an **operator-observed policy guard**, not an unattended billing API or
an independently verified invoice. Dollar counters are not treated as actual
charges. The connection header is a soft pin; the observed sole-account pool and
response telemetry were checked, rather than claiming the header forbids fallback.

## Creator Studio

One inactive rule saved through the browser and read back for Design worker 9,
independent QA worker 9, synthetic/public briefs only, draft limit 1, tools empty.
Eight existing image route references are displayed as metadata only. Billing
and route quality are not newly proven; aliases are not eight independent engines.
Video remains not ready. No media keys were imported into the new runner, no media
was generated, no tool/access/spending/publishing authority was granted.

## Verification

- Python discovery: 284 tests, 280 passed, 4 explicitly opt-in skipped (local
  Qwen/private inventory checks). No inference is performed by normal discovery.
- Six Node regression checks passed.
- Focused checks cover Owner/Origin gates, idempotent starts, source versions,
  Stop races, department pause, late results, single-use proofs, creator rules,
  server-side route binding and output/usage validation.
- Independent read-only code review found Stop/source/pause issues; they were
  fixed and re-reviewed before real calls.
- Live Office remains PID 4097, loopback8766. Its ledger SHA256 still equals
  `3d7cb14597f545acbcb4d5e1bc13d7cc6299a47bf1bb98fa7db656565695864a`.
- v46 source ZIP and v47 source ZIP retain their prior fingerprints.
- Source export uses the existing explicit allowlist and unchanged credential
  signature scanner; private runtime, databases, workbook and credentials are
  excluded. Signature scanning is not a guarantee of absence of every secret.
- Final preview build `c1cc4a9cdf13`, PID61126. Only v48 was restarted to load
  final browser wording/default-value fixes. Both terminal runs and the creator
  rule survived unchanged; no requests were replayed. v47 remains PID51901.
- Export: `amo-office-runner-v48-review-source.zip`, 254 approved files plus
  manifest. All manifest hashes verified. Exact-value comparison found none of
  the 220 enrolled provider credentials or the private Owner credential in it.
  ZIP SHA256: `b525c60b274713ee34ffa7bb7b90663ae81df750b28f2600bf23a961e2f23551`.

## Remaining limitations

This is one synthetic profile, not a broad quality benchmark or a 220-seat load
test. Only the eight involved routes were exercised. Growth manager was not
called because this task does not concern Growth. Keys are resolved server-side;
the Owner preview requires its existing private local credential. The two demo
slots are deliberately spent: reload or restart cannot silently replay them.
No unattended routing, formal approvals, media execution, production deployment,
Git operations, dependency installation or persistent hook was added.
