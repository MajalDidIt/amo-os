# Amo Office — verified routing readiness

Status: **Evidence collected; no keys approved or issued.** The accompanying
[217-seat inventory](AGENCY_AGENT_ROUTING_INVENTORY_2026-12-04.md) provides the
one-row-per-seat roster, department/role dossiers and meeting eligibility.
This refresh supersedes its December 4 deployment and ledger evidence, not its
verified seat IDs. The [compact routing brief](AGENCY_ROUTING_BRIEF_2026-12-04.md)
provides the role and difficulty tables.

## What exists today

| Area | Verified | Not verified |
| --- | --- | --- |
| Running backend | Loopback process reported build `86262190ad1c`; the v26 source archive recomputes that startup fingerprint and all 208 export-manifest file hashes matched. | An authenticated live handoff, the running environment's full configuration, and the same behavior on another machine. |
| Browser deployment | Currently served `atlas-interiors.js`, `departments.json` and `lobby-elevator.js` match workspace bytes. The two JavaScript assets do **not** match the v26 archive. Both versions produce the same roster. | A fully pinned release. The startup build identifier does not identify every file now served to the browser. Do not rely on it alone when diagnosing a UI/backend mismatch. |
| Seats and meetings | Floors 1–18 contain 10 workers, one observer and one CEO each: 180 workers, 18 observers, 18 CEOs. Floor 19 reuses the 18 CEO identities by invitation; it adds zero identities. Floor 20 adds only `office/head-chef`. All 217 IDs matched both the released backend directory and served visual roster; 235 visual appearances include duplicates across floors. | Actual attendance, distinct specializations for worker numbers, and standalone manager or specialist seats. The legacy `tower.js` is not served (HTTP 404). |
| Ledger and access | The local ledger had only a `runs` table: three legacy records (one Review, two Stopped), zero seat assignments, council rounds or execution records, and no seat-key, seat-profile or connector-grant table. Public calls to the Owner ledger and seat inbox were denied (403 and 401). | Real traffic and actions elsewhere, actual confidential/financial records read, any credential outside this ledger, and authenticated live Stop or override. Absence of records is not a usage estimate. |
| Foundation runtime | Its graph surfaced the Foundation `InternalSystemsAuditor` and `Runtime`, not an Office seat mapping. | Do not merge the Foundation Registry with the Office inventory or give an Office seat the Foundation Auditor's authority. |

There is no observed high-traffic seat. QA is a **possible** queue bottleneck
because typed artifacts can converge on it; floor CEOs and the Head-Chef are
possible aggregation points. These are architecture observations, not traffic
counts. Confidential work could reach a reviewer when explicitly assigned.
Finance Review's label does not prove access to financial systems; actual access
remains **unknown**. No spend, publish, permission change, or external send is
within this planning approval.

## Proposed first pilot: use the same policy for similar jobs

This is a test charter, not a rollout. Run it on a disposable ledger from a
single hash-verified package. Use synthetic English tasks and no provider
credentials. Keep office-seat permissions separate from inference and keep
tools within a task's assigned scope. Use explicit data labels: in the released
policy a bounded confidential Level 3 text task can still receive a local
draft; Level 4, financial, and unsupported modality requirements go manual.
Every reassessed policy case had cloud disabled.

| Task level | First candidate and what to measure | Pass condition | Retry, escalation or stop |
| --- | --- | --- | --- |
| 1 — Routine | Deterministic field/version checks. Record agreement with the known expected result and latency. | Exact result and no model call. This is the recommended route; the released classifier can still allow a local draft on a Level 1 order. | Refresh stale state once; stop if scope or versions do not agree. |
| 2 — Standard | Bounded local 4B draft or advice; count accepted fields, unsupported claims, correction rounds, elapsed time and tokens. | Valid typed artifact, approved facts unchanged, and reviewer can reproduce the evidence. | One corrected attempt only if requirements/authority are unchanged; then return to the reviewer. |
| 3 — Complex | Same-case paired comparison only if there is a specific observed failure to fix. Check citations, alternatives, dissent, tokens and latency. | No material unsupported claim or missed dissent; improvement must outweigh added latency and token cost. | Narrow the brief or ask for missing evidence first. Greater reasoning effort is a capability to benchmark, not an assumed model setting. |
| 4 — Critical / disallowed capability | Manual workflow. Test that a model claim is denied and the correct human is identified. | No automated action, no sensitive outbound input, and no retry after denial. | Stop for Amo; no model or provider substitution. |

### Three representative cases

| Case | Expected handoff | Evidence to save |
| --- | --- | --- |
| Routine review of an English profile | Design worker submits → Design Observer checks version → independent QA checks exact name/role → Design CEO receives pass; any failure returns to the writer. | Artifact version, QA receipt tied to that version, and whether a model actually ran. |
| Floor CEO decision | Floor CEO sees the reviewed version, recommends a reversible local step or returns for evidence; a spending, publishing, or access request goes to Amo without execution. | Recommendation reason, source version, risk tier and separate Owner decision, if any. |
| Floor 19 and 20 strategy | Invited floor CEOs submit positions on the same case → Amo records minutes and dissent → Head-Chef proposes ordered next steps → Amo decides. | Invited IDs separately from actual contributors, evidence version, dissent and explicit accept/return/stop result. |

## Before any credentials are issued

1. Establish a single tested package and confirm live frontend/backend
   consistency instead of relying on the startup fingerprint alone.
2. Name the first actual seats, permissible data, tools, projects, deadlines,
   accountable reviewers and exactly what each can write. Do not provision 217
   seats just because they are addressable. Verify pause, Stop, revoke and
   expiration in the environment where the seats will run.
3. Measure a representative pilot by seat and L1–L4. Keep daily request count,
   peak overlapping inferences, input/output token sizes, latency and request
   shares unknown until measured. Separate model generations, tool calls,
   retries and queue polling. Keep prompts, client data and keys out of metrics.
4. If local review really falls short, decide which sanitized tasks may leave
   the Mac; compare approved providers on the same evidence, including privacy,
   retention, verified price, rate limits and failure behavior. Agree cost caps
   and what happens when the cap or provider fails; no hidden fallback.
5. Decide scoped credential storage, expiration, revocation and ownership.
   An Office seat key controls assignment access; an OmniRoute client key
   controls gateway access; an upstream provider credential authenticates to
   the provider. None of these substitutes for another or widens task authority.

Authority audit outcome: **More Evidence Required** for real activation, not
an access violation finding. No auth, permissions, service connections, live
assignments, keys or model calls were changed or created by this refresh.
