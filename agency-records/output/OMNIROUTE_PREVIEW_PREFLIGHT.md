# OmniRoute preview preflight — inference remains disabled

2026-12-05. User authorized using the supplied workbook to connect isolated
workers and explicitly required routes/costs before any paid call.

## Fresh workbook and authentication evidence

Workbook: /Users/amomajal/Documents/ChatGPT/omni route installation/outputs/agency-seat-routing-2026-12-05/Agency_Seat_Model_Map.xlsx

SHA-256: `7e5a7e2387581e6fd945d7aa1038f4bfcd26d68656ed175fcd3a881dc850fce1`.
Read-only inspection found 217 distinct seat assignments with 217 distinct
credentials. Model options reports 221 saved keys, including four unassigned
Head-Chef-route spares. That is not 230 assigned worker identities.

| Group | Assigned count | Workbook route |
| --- | ---: | --- |
| Design/other worker group | 90 | codex/gpt-5.6-luna |
| QA/other worker group | 90 | codex/gpt-6-luna |
| Observers | 18 | codex/gpt-6.1-terra |
| Floor CEOs | 18 | codex/gpt-6.1-sol |
| Head Chef | 1 | codex/gpt-6.2-sol |

All 217 identifiers match seats in the isolated 220-seat directory. Delivery,
Growth and Operations portfolio managers are the three missing assignments;
no spare was silently allocated and no CEO credential was duplicated.

Hostinger's authenticated VPS inventory confirms the running OmniRoute container
on VPS 2155605, published on server loopback port 20128. The existing SSH
forward reaches that VPS. The authenticated key manager lists 235 total keys,
including 221 agency records. All 217 workbook-assigned key names and record IDs
reconcile with those live records; four agency keys remain unassigned.

GET /v1/models with every one of the 217 distinct workbook credentials returned
HTTP 200 and listed its assigned route, without inference. Examples:

- design/worker-9: codex/gpt-5.6-luna listed; one model in its catalog.
- qa/worker-9: codex/gpt-6-luna listed; six models in its catalog. Detailed
  route/endpoint/spend restrictions are not established by this listing.

Catalog authentication does not establish inference quality, actual upstream
engine identity, billing, or effective per-key route/spend enforcement. All 217
assigned credentials passed catalog authentication. No chat/responses inference
endpoint was called. The UI masks credentials after creation, so the existing
Owner workbook supplied the original values in memory; no keys were regenerated.

## Cost shown before inference

Official OpenAI Standard short-context text-token reference rates, USD/1M:

| Pilot seat | Input | Output |
| --- | ---: | ---: |
| Design 9, GPT-5.6 Luna | 0.20 | 1.20 |
| QA 9, GPT-6 Luna | 0.10 | 0.50 |

Source: https://developers.openai.com/api/docs/pricing.md
Model references:
https://developers.openai.com/api/docs/models/gpt-5.6-luna.md
https://developers.openai.com/api/docs/models/gpt-6-luna.md

Illustrative pilot: one Design call plus three QA cases, each with 2,000 input
and 1,000 billable output tokens. Public-rate arithmetic is $0.0016 for Design
plus 3 × $0.0007 for QA = $0.0037. This is a reference estimate, NOT a gateway
quote or guaranteed spending ceiling. Actual input, billable reasoning output,
processing tier, account-backed quota, gateway overrides/markup and other
charges remain unverified. The workbook itself says price unknown/unverified.
Do not assume the codex-prefixed route is billed as a direct OpenAI API request
or that an existing subscription makes it free. No paid call is approved yet.

## Prepared artifact and limits

`omniroute-preview-routing.json` is a private, secret-free mapping with 217
workbook-row references. Exact original credential values were checked absent
from its bytes. It records approved spend 0 and inference_enabled false for
every entry. It is not loaded into the running Office and is not a functional
inference connection. Credentials remain in the Owner-supplied workbook; no
new vault import, browser credential, plaintext key file or provider key was
created. No gateway key policies or live Office settings were changed.

Next: confirm actual gateway billing basis and approve a bounded Design/QA
pilot budget before implementing/enabling the inference bridge. Preserve
fixed routes, no fallback/redirects, scoped synthetic input, separate Office
authentication, output/usage bounds, revision checks and Stop. Do not start
217 autonomous workers simply because 217 credential references exist.

Live ledger remained SHA-256
`3d7cb14597f545acbcb4d5e1bc13d7cc6299a47bf1bb98fa7db656565695864a`.
