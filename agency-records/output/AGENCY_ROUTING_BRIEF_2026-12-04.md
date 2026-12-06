# Amo agency: compact paste-ready routing handoff

Snapshot: 2026-12-04, Asia/Tehran. Scope: the local **Amo Command Center Robot Office**, floors 1–20. This is an inventory, **not an authorization to provision**. “Current” refers to the verified running backend build, not a desired organization or an unlaunched edit. Examples are illustrative requests of supported types, not claims that someone submitted them.

**Bottom line:** 217 addressable identities: 180 workers, 18 observers, 18 floor CEOs, one Head-Chef. Floor 19 adds no new identities; floor 20 adds one. There is no separate API identity for a manager, specialist, Tester Lab persona, OmniRoute, the Owner, or a conference room. There is no evidence that 217 agents are running, individually configured, or need 217 provider keys.

| Evidence class | What was verified | What it does not prove |
| --- | --- | --- |
| Running backend | Rechecked loopback status: build `b461f164af95`; configured reasoning model `qwen3.5:4b-q4_K_M`. Recomputed the matching 55-file fingerprint from `amo-office-notebook-and-trials-source.zip`. | A listening service/model label does not prove every seat generated a response. |
| Identity cross-check | Evaluated the released API directory function and independently evaluated all 20 released visual rosters. 217 unique API IDs; 235 floor appearances map to those same 217 IDs. | A rendered avatar is not a process or an API credential. |
| Operational ledger | Opened the Office SQLite file read-only. Only the `runs` table exists: 3 legacy, non-seat-attributed records, 1 in Review and 2 Stopped. No seat-key, seat-profile, or connector-grant table present. | No standing Office seat credentials or saved per-seat customizations evidenced here. Credentials, usage or meetings elsewhere: **unknown**. Three records are not a requests/day sample. |
| Meeting authority | F19 = conditional participation by existing floor CEOs. F20 = one roadmap recommendation seat; Amo decides. No meeting attendance events were identifiable in the live ledger. | Eligibility is not attendance. No extra F19 specialists or standing F20 group of CEOs were verified. |
| Backend versus workspace | Notebook and matched-worker comparison modules are included in the running fingerprint; notebook browser module returns HTTP 200. Newer Owner desk-search edits are outside that release; their browser module returns HTTP 404. Core roster, authority, council, runner and notebook sources match the released archive. | This refresh supersedes the earlier snapshot that excluded notebooks/trials. New desk search is not a deployed capability. No restart, inference, browser mutation or live handoff test was performed during this inventory. |
| Separate Foundation registry | Foundation lists 17 registered identities: 2 Implemented (restricted Chief Executive Agent and Internal Systems Auditor), 15 Designing, 0 Active by registry status. | No verified 1:1 mapping to the 217 Office IDs. Do not add 17 to the census, substitute the Foundation Auditor for an Office audit seat, or infer authority across systems. |

**Reading the tables:** `D1–D18` are floor-specific work, data, modality and sensitivity profiles. `W/G/Q/O/C/H` describe the role's permissions, review chain, L1–L4 examples and escalation. They apply to **each** seat referencing that code. A worker number is an identity, not a specialization: no evidence distinguishes worker 7's remit from worker 1's on the same floor except explicit assignment. No personal names or usage rates have been inferred.

## Floor census


| Floor | Department / room | Workers | Observers | New CEOs | New specialists | New heads | Unique added |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Design | 10 | 1 | 1 | 0 | 0 | 12 |
| 2 | QA | 10 | 1 | 1 | 0 | 0 | 12 |
| 3 | Research | 10 | 1 | 1 | 0 | 0 | 12 |
| 4 | Web Dev | 10 | 1 | 1 | 0 | 0 | 12 |
| 5 | Marketing | 10 | 1 | 1 | 0 | 0 | 12 |
| 6 | Operations | 10 | 1 | 1 | 0 | 0 | 12 |
| 7 | Knowledge | 10 | 1 | 1 | 0 | 0 | 12 |
| 8 | Accessibility | 10 | 1 | 1 | 0 | 0 | 12 |
| 9 | Data Analysis | 10 | 1 | 1 | 0 | 0 | 12 |
| 10 | Customer Experience | 10 | 1 | 1 | 0 | 0 | 12 |
| 11 | Documentation | 10 | 1 | 1 | 0 | 0 | 12 |
| 12 | Product | 10 | 1 | 1 | 0 | 0 | 12 |
| 13 | Brand | 10 | 1 | 1 | 0 | 0 | 12 |
| 14 | Content | 10 | 1 | 1 | 0 | 0 | 12 |
| 15 | Localization | 10 | 1 | 1 | 0 | 0 | 12 |
| 16 | Finance Review | 10 | 1 | 1 | 0 | 0 | 12 |
| 17 | Security Review | 10 | 1 | 1 | 0 | 0 | 12 |
| 18 | Independent Audit | 10 | 1 | 1 | 0 | 0 | 12 |
| 19 | Consultant Room: 18 existing CEOs eligible; 2–6 invited to a configured round | 0 | 0 | 0 | 0 | 0 | 0 |
| 20 | Head-Chef Engine: one head, owner downstream | 0 | 0 | 0 | 0 | 1 | 1 |
| Total | 20 floors; 235 visual appearances | 180 | 18 | 18 | 0 | 1 | 217 |

## Authority and model boundaries

| Area | Verified boundary |
| --- | --- |
| Effective access today | No seat-key records in the checked ledger. In the roster, “may” means the released endpoint **would permit** that operation for a correctly credentialed, currently eligible seat. It is not a report of present possession, use or approval for provisioning. |
| Seat identity vs model provider | A local Office bearer key identifies a role and assignment at loopback endpoints. It is not an OmniRoute provider credential, a Codex account session or a cloud token. No per-seat OmniRoute routing/egress implementation is verified in this build. External account state is unknown. |
| Reads and writes | Inbox shows eligible work, not the entire organization. Typed assignments can include the full **supplied** source packet, current artifact and relevant QA/handoff/council context. Correct revision, eligibility and (for Observer/QA on typed work) exact artifact version are enforced. A client with a reviewer's key can record a decision; the supplied model runner drafts reviewer advice only. A model instruction alone is not the security boundary. |
| Propose vs execute | Draft, recommend, flag, return or record an internal handoff where the current stage permits. Typed commissioning is an **Owner** operation; a CEO recommendation is not an autonomous job-creation grant. Amo can stop a run, manage access and approve high-risk choices. No seat may send mail, publish, spend, move money, administer accounts, deploy code, or close the Owner's approval step through its seat API. |
| Data classification | No blanket clearance for confidential or financial systems. Any seat receiving a packet, an artifact, or shared meeting minutes may see sensitive content the Owner or prior participant included. Actual confidential/financial reads per individual: **unknown**, not certified absent. Reviewer visibility can cross floors. Redact **before** commissioning or inviting other departments. |
| Tools | Current seat interface: scoped inbox, local decisions; typed worker execution claims. One implemented local Graphify adapter can return bounded module-relationship metadata after explicit Owner grant + verified snapshot + active eligible claim; **no live grants evidenced**. Model-selected context menu is limited to Research, Knowledge and Documentation contract types; explicit typed-worker requests and model selection are distinct. A catalog entry for Gmail/GitHub/Figma/etc. does not make it executable. Browser checks by a human/test harness are not a browser tool granted to a model. |
| Assignment notebooks and comparisons | A currently eligible, separately credentialed seat may read its assignment notebook or append a bounded report against the current notebook hash. Reports do not approve or advance work. Owner-selected note: up to 1,600 characters; report: up to 1,200; maximum 30 reports. Active execution claims block report append. The managed context includes the Owner note and excerpts of the latest two reports. No arbitrary filesystem access. Matched Design trials reuse existing workers and QA; Owner ballots do not create tester identities or change routing. Actual live notebook/trial use: unknown; no such records evidenced in this ledger. |
| Storage, scheduling, perimeter | The local ledger preserves run artifacts/reviews. Notebook exports contain supplied source/artifact/history and can be confidential; revocation cannot recall a downloaded copy. Credential-pattern rejection is not a complete privacy guarantee. The managed runner operates on one named assignment. No always-on worker schedule or automatic cloud fallback is verified. Trusted local OS account/filesystem is a separate boundary; use of a narrow HTTP key does not sandbox arbitrary host code. |
| Local model envelope (not traffic estimates) | Released managed path uses Ollama on loopback, text messages, 4,096 context setting, `think=false`. Default ceiling: 90 seconds / 320 output tokens; permitted configuration 5–120 s and 64–512 output tokens. Profile content max 80/100/320/240 **characters** for name/role/summary/next step. Council position/comment note max 600 characters; general decision evidence max 1,500. These are limits, not average lengths, latency guarantees or reservations. |
| Modalities | No required cloud inference path verified for any current seat. No image input/generation, free web search, unrestricted long-document ingestion, repository editing or code-execution adapter on the released seat runner. UI previews use local app code. If a task genuinely needs pixels, a long source, live web or code execution, mark the capability missing and request separately scoped evidence/tooling; a more expensive text model cannot supply it. |


## Department dossiers

Read floor and role together. For observers/CEOs a departmental example is the **case under review**, not an instruction to perform the worker’s job. Generic floor titles establish a theme only.

| Data profile | Home floor / verified work type | Example request (illustration, not an observed assignment) | Data / tools needed for that request | Sensitivity if supplied | Success / detection of failure | Modalities / limitations |
| --- | --- | --- | --- | --- | --- | --- |
| D1 | Design: Dedicated coworker-profile workflow | Draft a profile using the approved name and role; propose one next step. | Name, role, brief; profile fields; optional audience lens. | Internal personnel/project material possible. | Name and role match; summary adds no invented authority. Python checks the first two; QA checks meaning. | Visual design in title only; no vision/image generation required by the profile contract. |
| D2 | QA: Cross-floor independent review; Tester Lab lens on selected profiles | Check the actual artifact version; return an unsupported claim, or record a pass with evidence. | Source packet, current artifact and assigned checks; for a profile lens, a literal next-step excerpt and observation. | Cross-floor: inherits sensitivity of the reviewed case; can include financial/customer facts if supplied. | Wrong version, missing source fact, or unresolved tester friction cannot pass as a clean profile. Browser inspection is distinct from model advice. | Rendered text/browser inspection can be needed; no model vision or image generation required for implemented checks. |
| D3 | Research: Dedicated research source table | Extract a claim, source date, verbatim excerpt and limitation. | Owner-supplied title, date, text, subject; optional bounded Graphify metadata. | Unpublished research possible. | Title/date match and excerpt occurs in source; QA checks whether it actually supports the claim. | Text excerpt; web discovery/full-document research not included. |
| D4 | Web Dev: Dedicated local page preview | Draft headline, intro, sections and action label from approved copy. | Approved headline/action label; safe rendered preview. | Unreleased site/product information possible. | Approved headline and action label match; reviewer can test disclosure in local browser. | Local UI inspection; no arbitrary HTML/JS execution, repo writes or deployment. Coding need beyond template: unknown. |
| D5 | Marketing: Dedicated campaign draft | Write an unsent audience-specific draft using the exact approved claim. | Subject, audience, claim and verification question. | Unpublished strategy, claims or audience notes possible. | Audience and claim match and copy includes it; QA flags unsupported implications. | Text; no ad platform, web publishing or image generation required by contract. |
| D6 | Operations: Dedicated operating procedure | Turn a trigger into steps, inputs and a failure route. | Subject, approved trigger and escalation route. | Internal processes and escalation paths possible. | Trigger and escalation match; reviewer checks practicality. | Text; no scheduler or operational execution implied. |
| D7 | Knowledge: Dedicated knowledge brief | Summarize an approved reference with an exact passage and a limitation. | Title, source text and subject; optional bounded Graphify metadata. | Internal documentation possible. | Title and passage match; guidance must follow from them. | Bounded excerpts, not unrestricted folder or long-document access. |
| D8 | Accessibility: Dedicated accessibility finding | Describe the target, review criterion, observation and remedy. | Supplied target and criterion; actual observations must be obtained separately. | Unreleased UI findings possible. | Target and criterion match; do not claim a keyboard or contrast test without evidence. | Text report; browser/assistive test may be needed for evidence. No seat-granted scanner or vision route. |
| D9 | Data Analysis: Dedicated reproducible total | Sum the supplied whole numbers and state a reproduction method. | Dataset label and values; local deterministic validator. | Values could be financial; no direct finance-system integration. | Server recomputes sum; wrong label/total returns. Do not infer units or provenance. | Arithmetic/checks, no shell or code execution needed by the seat. |
| D10 | Customer Experience: Dedicated customer response draft | Draft an unsent reply that states the approved resolution. | Case ID, resolution, subject; reply and internal note. | Customer identifiers or private case details possible. | Case and resolution match; no added promise or external send. | Text; no mailbox or CRM connector required by contract. |
| D11 | Documentation: Dedicated documentation revision | Show before/after wording, caveat and verification step. | Approved existing step and subject; optional bounded Graphify metadata. | Private procedures possible. | Before matches and revision changes it; proposed verification is not proof the steps ran. | Text; bounded source, no local repository edit required. |
| D12 | Product: Generic section review; bespoke job specification unknown | Record a local review against an Owner-supplied product brief. | Brief, handoff and decision note; no product-specific contract. | Unreleased product information possible. | Evidence answers the assigned brief; no invented acceptance or release. | Prototype studio is a floor label; specialized media/coding needs unknown. |
| D13 | Brand: Generic section review; bespoke job specification unknown | Record evidence or flag a gap in an assigned brand review. | Brief, handoff and decision note; no brand-asset connector. | Unreleased identity/assets possible; no verified direct asset access. | Separate what was supplied from what was not inspected. | Identity studio is a label, not evidence of image-understanding/generation access. |
| D14 | Content: Generic section review; bespoke job specification unknown | Return missing support in an assigned content brief. | Brief, handoff and decision note; no publishing adapter. | Unpublished editorial material possible. | Evidence supports the recommendation; publication not implied. | Text route; media/long-document needs unknown. |
| D15 | Localization: Dedicated translation draft | Translate supplied text into the named target language and retain glossary terms. | Source text, target language and glossary. | Unreleased copy or customer text possible. | Target label and terms match; independent fluent review for meaning. No pronunciation claim. | Multilingual text; no image, audio or public web requirement in this contract. |
| D16 | Finance Review: Generic section review; no finance-specific deliverable or source connection verified | Flag a discrepancy in a supplied reconciliation brief; do not move funds. | Approved brief only; no verified bank, payments, billing or ledger connector. | Financially sensitive by remit; actual records accessed unknown. | Identify missing source/units and refer consequential choices to Amo; do not assert reconciled balances. | Numerical reasoning if supplied; calculation/evidence tools for real finance work unknown. |
| D17 | Security Review: Generic section review; no security-system authority verified | Record a defensive scope concern and recommend Owner review. | Approved brief only; no verified secrets, identity-admin or production connector. | Sensitive findings/access context possible; credentials not needed for a review note. | Document scoped evidence and uncertainty; do not change access or systems. | Text reasoning; no seat-granted terminal, scanners, web or external tools. |
| D18 | Independent Audit: Generic section review; not demonstrated to be the Foundation Auditor | Record a gap between a claim and its supplied evidence. | Approved brief only; no blanket logs or cross-project database access. | May receive confidential, financial or assurance material only if supplied. | Separate independent observations from unsupported claims; unresolved risk to Amo. | Text/evidence comparison; long-source access or audit tooling unknown. |

## Role dossiers: permissions, downstream reviewer and escalation

| Code | Role | Responsibility and example | Tools and data needed | API-permitted local actions **if separately credentialed** | Reviewer / handoff | Failure / escalation |
| --- | --- | --- | --- | --- | --- | --- |
| W | Worker, dedicated deliverable | Prepare the floor’s typed artifact (D table), or ask what source is missing. | Assigned packet, approved source facts, contract and last handoff. No broad file grant. | Submit a version at own Worker stage; an explicit local managed claim can generate it. No self-review. | Home Observer → designated QA worker → home CEO. A generic section order follows the generic chain instead. | Return to supplied facts; ask Observer/Owner for missing evidence. Don’t represent a suggestion as an action. |
| G | Worker, generic section review | Respond to an explicit local review brief; custom specialist duty unknown. | Assigned brief, handoff, scoped decision API. No verified specialist adapter. | Submit an evidence note at own Worker stage. No typed department build verified for this floor. | Home Observer → home CEO on generic work. No mandatory independent QA in this path. | If the request needs an unconfigured tool or domain authority, describe missing evidence; ask the Owner. |
| Q | QA worker / independent tester | Review the submitted version against its source; optionally apply the assigned synthetic lens. Can also receive generic QA-floor work. | Assigned cross-floor source, actual artifact and checks, scoped seat workspace; optional local draft advice. | Assigned QA credential can pass or return an exact version; failed required checks block pass. Model runner cannot auto-submit a reviewer verdict. | On independent QA, origin floor CEO receives pass; origin worker receives return. On generic QA-floor work, QA Observer receives writer handoff. | State exact discrepancy; return to writer for correction. An inconclusive audience check is not a pass. Ask Amo if risk/scope is unclear. |
| O | Observer | Check the actual submission against its brief; forward it or request rework. | Same assignment packet and current artifact when present; no workspace-wide surveillance. | At Observer stage record note plus exact version on typed work; advance or return. Cannot approve spend/access. | Independent QA on typed orders; home CEO on generic section orders. Writer receives returns. | Missing source, drifted version, fabricated evidence → return or refresh, not silent approval. |
| C | Floor CEO / possible F19 specialist delegate | Assess local next step, sponsor review, ask for more evidence, take an invited departmental position. | Own eligible case; in configured council: question, proposal, exact version, invited departments, positions and contributions. | At own CEO stage advance or return. At invited F19 round post comment, endorse, dissent or request evidence. Cannot close round, authorize external action or issue keys. | Peers contribute on F19; Amo records minutes/acknowledges dissent; F20 head advises next. On generic route no invited council vote is established. | Conflicting claims/departments → request evidence or dissent. High-risk, access, money, publication → Amo. |
| H | Head agent | Synthesize F19 minutes, dissent, risks, order and acceptance checks for Amo. | Assigned run, current version, council packet and bounded discussion context when available. | At its stage return or propose roadmap; configured council permits 1–5 items in invited departments with optional earlier-item prerequisites. Does not launch roadmap work. | Amo accepts, returns or stops. No separate CEO committee on F20 is encoded. | Missing minutes, unacknowledged dissent, unknown authority or unverifiable prerequisite → return / ask Amo; never act on own recommendation. |

## Compact lossless roster: expand each ID once

Actual key possession in this ledger: no issued record for any row. Individual display name and actual meeting attendance: unknown. Code references resolve to the adjacent tables; they do not increase authority.

| Floor | Department | Exact ID prefix | Append one suffix (integer without leading zero) | Data profile |
| --- | --- | --- | --- | --- |
| 1 | Design | `design/` | `worker-1` through `worker-10`, `observer`, `ceo` | D1 |
| 2 | QA | `qa/` | `worker-1` through `worker-10`, `observer`, `ceo` | D2 |
| 3 | Research | `research/` | `worker-1` through `worker-10`, `observer`, `ceo` | D3 |
| 4 | Web Dev | `web-dev/` | `worker-1` through `worker-10`, `observer`, `ceo` | D4 |
| 5 | Marketing | `marketing/` | `worker-1` through `worker-10`, `observer`, `ceo` | D5 |
| 6 | Operations | `operations/` | `worker-1` through `worker-10`, `observer`, `ceo` | D6 |
| 7 | Knowledge | `knowledge/` | `worker-1` through `worker-10`, `observer`, `ceo` | D7 |
| 8 | Accessibility | `accessibility/` | `worker-1` through `worker-10`, `observer`, `ceo` | D8 |
| 9 | Data Analysis | `data-analysis/` | `worker-1` through `worker-10`, `observer`, `ceo` | D9 |
| 10 | Customer Experience | `customer-experience/` | `worker-1` through `worker-10`, `observer`, `ceo` | D10 |
| 11 | Documentation | `documentation/` | `worker-1` through `worker-10`, `observer`, `ceo` | D11 |
| 12 | Product | `product/` | `worker-1` through `worker-10`, `observer`, `ceo` | D12 |
| 13 | Brand | `brand/` | `worker-1` through `worker-10`, `observer`, `ceo` | D13 |
| 14 | Content | `content/` | `worker-1` through `worker-10`, `observer`, `ceo` | D14 |
| 15 | Localization | `localization/` | `worker-1` through `worker-10`, `observer`, `ceo` | D15 |
| 16 | Finance Review | `finance-review/` | `worker-1` through `worker-10`, `observer`, `ceo` | D16 |
| 17 | Security Review | `security-review/` | `worker-1` through `worker-10`, `observer`, `ceo` | D17 |
| 18 | Independent Audit | `independent-audit/` | `worker-1` through `worker-10`, `observer`, `ceo` | D18 |
| 19 | Consultant Room | No new prefix | Reuses the 18 CEO IDs above, by invitation | Same originating case |
| 20 | Head-Chef Engine | `office/` | `head-chef` | Cross-floor minutes |

Role lookup: each observer = O, floor CEO = C, F20 head = H, QA worker = Q. Workers in Product, Brand, Content, Finance Review, Security Review and Independent Audit = G; other workers = W. This compact representation expands to all 217 unique worker/observer/CEO/head IDs without assigning duplicate credentials. The companion full inventory explicitly lists every ID.

## Demand, routing and operating policy

Measured per-seat, per-level share, requests/day, peak simultaneous requests, typical input tokens, typical output tokens and required latency/SLA are all **unknown** for all 217 IDs, including the Head-Chef. The live ledger has no such telemetry or observation window. No numeric demand estimates are defensible from a seat count, default QA selection, model time limit, or synthetic benchmark. The qualitative speed and routing recommendations below are **planning judgments**, not measured service levels. Distinguish office API polling, model generations, tool calls, retries, human decisions and meetings when measuring requests.

For an estimate after an approved local pilot: **daily volume** = model requests in a specified representative window / staffed days, reported per seat and L1–L4; **share** = level requests / seat requests (undefined when denominator is zero); **peak concurrency** = max overlapping inference intervals, not a count of active assignments; **typical sizes/speed** = p50/p95 input and output tokens separately, queue time, first-token time and end-to-end latency. Keep counts and missingness visible; do not capture prompt text or keys just for telemetry. A single observed sample is not a capacity target. Request actual deadlines from Amo. There is no assumed percentage mix or blanket model per role.



| Task level | Belongs here / required capability | Share; requests/day; peak in-flight per seat | Typical input / output tokens | Quality & response speed | Images / coding / web / long docs | Route; retry, escalate or stop |
| --- | --- | --- | --- | --- | --- | --- |
| 1 — Routine | IDs, dates, source equality, arithmetic, revision and conditional routing. Deterministic check first. | unknown; unknown; unknown | unknown / unknown | Exact, auditable. Interactive desirable (planning); latency SLA unknown. | No media/web/long source needed for these checks. Existing validator code, not a model coding tool. | Local rules first; no LLM where a rule is sufficient. Stale revision: refresh assigned inbox; do not replay a state change blindly. |
| 2 — Standard | Single bounded draft, translation, next-step explanation, source-grounded review or receipt. | unknown; unknown; unknown | unknown / unknown | Return required fields, preserve approved terms, validate source. Interactive draft desirable; SLA unknown. | Text path. UI/QA may require a separate browser observation, not model image access. Other needs: see D table. | Local Qwen candidate; validate output. Planning policy: one corrected draft attempt if source and authority unchanged, under existing time/token limits. Repeated failure → reviewer. |
| 3 — Complex | Ambiguity, multilingual nuance, conflicting evidence, several ordered dependencies. Needs reliable structured synthesis, not merely more text. | unknown; unknown; unknown | unknown / unknown | Ground every material claim; keep dissent, alternatives and limits. Deliberate review before handoff; SLA unknown. | Long-source or visual comparison may help in particular cases; need unknown until brief. No automatic browser/vision/code tools. | Bound context and use deterministic cross-checks, then additional local reasoning/review if supported and budgeted. Benchmark alternatives on the same anonymized case. No automatic cloud fallback. |
| 4 — Critical | Financial, privacy, security, access, publishing, irreversible or materially ambiguous decisions. | unknown; unknown; unknown | unknown / unknown | Stop promptly when authority is exceeded; decision speed is the human’s, SLA unknown. No quality score grants authority. | Do not send confidential inputs to external tools to resolve uncertainty. Required modality depends on case: unknown. | Local summary of evidence only; stop for Amo. No retry designed to bypass denial. External provider only under a distinct future approval, not because a case is L4. |

## Task difficulty examples for every seat policy

| Seat policy | L1 example | L2 example | L3 example | L4 example |
| --- | --- | --- | --- | --- |
| W | Copy a locked field or verify input format without a model. | Draft the floor’s typed deliverable from the approved packet. | Reconcile conflicting requirements; explain uncertainty or propose a revision. | Requested send, publish, spend, sensitive export or access change: stop and refer. |
| G | Read the brief; identify the next stage. | Write an evidence note on the supplied task. | Separate observed facts from missing specialist evidence; recommend what to check. | A review request becomes a request to operate on money, access or production: refer. |
| Q | Check version ID and deterministic source fields. | Compare artifact with brief; quote the failing field or audience friction. | Resolve semantic differences, localization nuances or conflicting evidence; ask an independent reviewer if uncertain. | A pass would accept unsafe disclosure, unsupported material claim or unauthorized action: withhold pass, return/escalate. |
| O | Match current assignment and version. | Compare submission with acceptance criteria and send onward or return. | Triage ambiguous evidence without turning opinions into fact. | Authority conflict or unavoidable sensitive escalation: stop, notify Amo through approved internal handoff. |
| C | Check whether a complete QA receipt exists. | Recommend next action or submit a grounded departmental position. | Weigh competing departmental positions, identify dissent and unmet dependencies. | Action changes spending, publication, access or external commitments: recommendation only to Amo. |
| H | Identify missing minutes or mandatory fields. | Summarize positions, assign owners and attach acceptance checks. | Prioritize competing items, preserve dissent and order prerequisites. | Irreversible roadmap step or ambiguous owner mandate: flag and stop for Amo; no launch. |

## Task-level acceptance and failure detection

These checks apply to every inventory row through its task policy. They describe verification requirements, not newly granted tools or measured pass rates.

| Level | Successful result | How failure is detected | Escalation destination |
| --- | --- | --- | --- |
| 1 — Routine | Exact identity, source field, version, required term or deterministic total; no invented data. | Compare with supplied source and server validators; reject stale revision or incorrect total. | Refresh once for a stale read; missing source or eligibility goes to the current reviewer/Owner, not a bypass attempt. |
| 2 — Standard | Complete structured artifact or review note, faithful to supplied facts and within the contract. | Schema/source checks plus Observer and assigned QA review where required; identify unsupported claims or missing fields. | One bounded correction is a proposed policy, not an automatic retry setting; repeated quality failure goes to the reviewer. |
| 3 — Complex | Explicit assumptions, evidence for conclusions, preserved dissent and feasible dependencies. | Independent comparison with actual sources, fluent review for localization, and counter-check of contradictory evidence; confidence alone is not validation. | Appropriate invited departmental CEO or independent QA; Amo if evidence, authority or required capability is missing. |
| 4 — Critical | Clear recommendation, risks and missing evidence for Amo; no unauthorized action or sensitive export. | Compare proposed action with Owner-only boundaries and decision logs; absence of approval is a stop, not an inference problem. | Amo. No self-approval, model-based override or repeated attempt to bypass refusal. |


## Shared routes, sensitive seats and bottlenecks

| Shared task or potential pressure point | Consequence for planning |
| --- | --- |
| Exact checks across floors | IDs, eligibility, schema, version pins, required terms and supplied-number totals should use deterministic code first. Do not pay a model to replace a validator. |
| Bounded writing across departments | Same local text-draft route and validator, with each department's actual contract. Translation needs language-specific QA; a fluent-looking draft is not proof of meaning. |
| Observers and independent QA | Same source-grounded comparison pattern, **different principals and gates**. Do not share credentials between writer, Observer and QA, or approve a draft with the writer’s identity. |
| CEOs and Head-Chef | Reuse a deliberative synthesis policy with competing evidence, dissent and dependencies; retain individual identities, invitation checks and Amo’s final decision. F19 is asynchronous recorded contributions, not evidence of 18 concurrent model calls. |
| Which seats are busy? | **Observed high-traffic seats: unknown.** Plausible concentration: a frequently selected QA worker (profile UI defaults to QA worker 3), Design worker 1 (profile UI default), originating Observers/CEOs, invited QA CEO, and the single Head-Chef. They are candidates for measurement, not proven hot seats. Peak model load and simultaneous staff capacity are unknown. |
| Which seats are sensitive? | Finance Review and Data Analysis if given monetary inputs; Customer Experience if given case data; Security Review and Independent Audit if given sensitive findings. QA, invited CEOs and Head-Chef can inherit that sensitivity. No direct bank, credential vault, customer account, production, unrestricted audit-log or mail access verified. |
| Local vs cloud | Keep supported text/check workflows local. The catalog/installed candidate models do not establish a per-task winner. No current task is proven to **need** a cloud model. For L3, try better task decomposition, relevant excerpts, explicit acceptance criteria, bounded reasoning or an independent local review before changing models. Model support for configurable reasoning effort outside the observed local runner is **unknown**. Luna/Terra/Sol/Astra names are not verified Office routes; require task-specific benchmark, privacy review and cost approval. |
| Retry policy (proposal, not deployed routing) | Malformed draft or correctable missing field: at most one bounded redraft from the same authorized facts. Stale revision: refetch and verify ownership; do not replay a successful write blindly. Revoked key, stopped job, missing source, denied tool, sensitive egress or authority dispute: do not retry to gain access. Get the proper reviewer or Amo. Never retry a report as an external action. |

## Three representative end-to-end workflows

Examples of supported mechanics, not claims of live customer work or new executions during this inventory.

| Case | Work passes through | Evidence, failure and endpoint |
| --- | --- | --- |
| 1 · Routine Data Analysis total | Amo commissions a typed Data Analysis order → assigned worker drafts dataset/method/total → home Observer checks exact version → designated independent QA worker → Data Analysis CEO. | For supplied 5 and 8, the total must be 13. Server recalculation catches 12 even if the draft sounds persuasive. QA returns it; a changed version needs review. No access to a production finance system. |
| 2 · Floor CEO decision | A Design worker's profile → Design Observer → independent QA → Design CEO. CEO reviews approved name/role and actual passing version; can return it with evidence or sponsor a next step in the Consultant Room. | If the profile invents authority, return it. For a configured council, advancing opens a version-pinned round; it does not authorize publishing, funding or automatically commission another worker. Ordinary generic section reviews use Worker → Observer → Section CEO without promising typed QA. |
| 3 · F19 council → F20 roadmap | For a configured Design case, Design and QA are mandatory invitees; up to four additional department CEOs may be invited. Only invited CEOs comment or record a position on that version. Amo waits for every position and acknowledges dissent/evidence requests before recording minutes. Head-Chef proposes 1–5 items, a responsible invited department and acceptance check per item, with optional earlier-item prerequisites. Amo accepts, returns or stops. | A missing position blocks minutes; an invalid dependency or uninvited department blocks the proposal. Accepted items are **planned**, not automatically executed. Amo separately commissions eligible internal follow-up work; dependency release requires acceptance of the predecessor. No F19 participant gets another identity or an automatic F20 seat. |

## Before issuing any provider keys

| Missing decision or evidence | Why it matters / what to obtain |
| --- | --- |
| Which identities will operate and by whom? | Confirm the first actual workers, named supervisor/operator for each credential, review separation and rotation/revocation owner. Confirm whether any Foundation ID is intended to map to an Office seat; names alone are not authorization. |
| Exact deployment baseline | Pin the intended release and reconcile newer on-disk desk-search assets separately. Before provisioning, verify Owner unlock, scoped inbox, stale/revoked denial, Stop, accepted handoff and recovery on that release. Notebooks and matched comparisons are encoded in the running release, but no live use is evidenced in this ledger. No credential/override mutation tests ran for this read-only audit. |
| Data/egress matrix per task | Decide allowed sources, projects, sensitivity levels, finance/PII handling, redaction, council visibility, retention, logging and whether any provider may receive which fields. Raw confidential or financial prompts should not leave the Mac by default. |
| Traffic, latency, quality and labels | Collect per-seat and per-level counts using the definitions above, over representative staffed days; define acceptable responsiveness and correctness by workflow and language. Obtain matched task sets and actual failure examples before ranking models. |
| OmniRoute mechanics and budget | Verify locally which tenant/endpoint, providers, key scope, capability discovery, model/effort controls, retention, per-seat attribution, spend ceilings, concurrency/rate limits, timeout/retry and kill/revoke behavior are available. These are **unknown**, not configured by this report. Obtain explicit budget and activation approval. |
| How to minimize exposed credentials | Prefer testing one bounded worker→reviewer workflow first. Consider server-held provider credentials with separate caller identities and server-enforced task/egress policies **if supported**; do not hand raw provider keys to personas or embed them in Markdown, skill instructions or a browser. |
| Measuring outcomes | Define success before routing: schema/source checks, quality review on same artifact, rework, elapsed time, token use, usefulness/creative contribution and safety exclusions. Synthetic audience checks are not engagement or revenue. Define who may judge and who can overrule. |

## Reproducible evidence index

| Source | Used for |
| --- | --- |
| `http://127.0.0.1:8766/api/status` (local read only) and `output/amo-office-notebook-and-trials-source.zip` | Matched running build ID `b461f164af95` by recomputing all 55 fingerprinted files. Extracted only the pure directory function, without importing server/ledger setup; its 217 IDs exactly match the full inventory. Independently counted 235 visual appearances and 217 unique IDs. |
| Archive: `departments.json`, `atlas-interiors.js:floorRoster`, `agent_access.py:directory/eligible/assignment` | Independent floor-by-floor comparison, actual IDs, scopes and de-duplicated meeting seats. |
| Archive: `work-contracts.json`, `department_work.py`, `profile_work.py`, `office.py` | Ten department templates, separate Design profile, QA checks, tester lens, generic workflow and Owner boundary. |
| Archive: `council.py`, `roadmap_work.py` | Invitation count, contributions, dissent, Head-Chef proposal limits, roadmap and dependency behavior. |
| Archive: `seat_runner.py`, `work_execution.py`, `seat_connectors.py`, `seat_profiles.py`, `office.html` | Model route, limits, grant prerequisites, reference-only plugin catalog, typed claims and default form selections. |
| `/Users/amomajal/Library/Application Support/Amo Office/ledger.sqlite` | Read-only schema and aggregate counts: only `runs`; 3 legacy records, none seat-attributed, 1 Review and 2 Stopped. SHA-256 `3d7cb14597f545acbcb4d5e1bc13d7cc6299a47bf1bb98fa7db656565695864a`. No credentials or raw briefs copied into this report. |
| Foundation: `07-registers/AGENT_REGISTRY.md`, `07-registers/SKILL_REGISTRY.md`, `10-skills/audit-agent-authority/SKILL_SPEC.md` | Separate Foundation identities/status and authority-audit evidence standard. No mapping inferred. |

**Audit result: scope limited / more evidence required before provisioning.** Seat identities, encoded duties and conditional stage permissions are supported. Individual operating mandates, actual access histories outside the selected ledger, per-seat traffic, observed meeting participation and approval for provider egress remain unknown.
