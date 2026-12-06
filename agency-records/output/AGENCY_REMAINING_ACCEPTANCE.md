# Agency rebuild — remaining acceptance

Current assessment: incomplete. The retained capability register contains
89 checked entries and 11 open entries; those checks are historical evidence,
not fresh verification of all 89 behaviors. Later staged refinements do not
automatically increase the accepted count. No A+ grade is claimed.

## Explicit goal coverage

| Requirement | Evidence and remaining work |
| --- | --- |
| At least 100 capability changes | Register enumerates 100 behaviors, but only 89 are checked. Do not equate 100 listed items, tests, seats, or release versions with 100 accepted capabilities. |
| Interactive 20-floor company | Candidate has the 20-floor roster and separate Office. Full Owner visual acceptance remains open. Reserved floors require an organization decision because 1–18 are occupied. |
| Head-Chef through a few managers | Owner approved three dedicated managers and subsequently approved candidate routing/isolation implementation. v46 implements version-bound coordination, affected-manager positions before Head Chef, and routine typed-work bypass of unnecessary council/head stages. Candidate API/browser tests pass; no live activation or provider keys. See V46_CANDIDATE_VERIFICATION.md. |
| Role-scoped API access | All 217 workbook key IDs reconciled with VPS records through the dashboard. Detailed restrictions were sampled on two, not audited for all. No Office gateway integration is active. Need pilot seat, budget, secret store, and explicit route/data policy. |
| Models can choose tools efficiently | Bounded local context selection and token receipts exist in candidates. This is not a general cloud tool dispatcher. Capability and task-level trials must precede broader routing. |
| Worker Markdown communications | Staged v44 adds roadmap note attachments to the existing scoped notebook. Rehearsals verify retention, direct wrong-seat denial, append-only files, stale-base denial, lock race, and Owner visibility. Not deployed. |
| Niche testers and creativity rankings | Synthetic Tester Lab and Owner ballots exist; v41 separates task conditions. They are not real audience engagement or a universal worker ranking. |
| Marketing research notes | Not imported. Request one specifically approved, non-sensitive excerpt for a future real brief; do not crawl or upload all historical notes. |
| Blackout learning | Offline field guide and local recovery evidence exist. Different-device restore and independent current backup remain unproven. |
| Other agency project reuse | Fresh read-only inspection now traces exact governance, worker, learning and draft-billing patterns in the earlier Agency OS snapshot. PRIOR_AGENCY_REUSE_MAP.md records source references, fingerprints, reuse decisions and non-import boundaries. No old data/runtime was imported, and no claim of literal code provenance or current older-project deployment is made. |

## Technical verification still open

Fresh checklist inspection confirms the open IDs below. The newer tokenizer
fix improves portability but does not close item 98. No checkbox was changed.

| ID | Missing evidence or dependency | Closure path |
| --- | --- | --- |
| 60 | Real separately approved external action | Owner selects action and confirms its just-in-time execution; no synthetic substitute |
| 61 | No genuinely reserved department floor | Owner decides relocation/retirement or a revised building arrangement; preserve existing identities |
| 66 | Authenticated live project-filter acceptance | Approved live rehearsal and Owner check that global decisions remain visible |
| 79 | Actual assistive-technology review | VoiceOver operator reviews every critical path and records defects/results |
| 80 | Owner visual/usability acceptance | Owner walkthrough of actual candidate, with specific defects or acceptance |
| 84 | Same-user OS isolation | Isolated runner must demonstrably fail reads of private sentinel files and ambient integrations; do not read real secrets to test this |
| 86 | Approved provider secret handling | Approve one bounded pilot and secret-store method; verify separation without exposing credentials |
| 87 | Backend request/GPU termination | Correlate a particular stopped run with backend cessation; child exit alone does not close it |
| 93 | Live department pause/resume acceptance | Approved live run proves pause, retained review access, explicit resume, and no unintended restart |
| 98 | Independent clean-device install | Install/launch the exported package on a genuinely clean supported machine; same-Mac extraction is insufficient |
| 100 | Final live requirement audit | Reconcile every shipped requirement with actual deployed build and Owner acceptance after rollout |

These are not eleven interchangeable coding tickets. Several require Owner
decisions, a human operator, independent hardware, or separately approved live
actions. Completing additional unit tests cannot substitute for those conditions.
Also, checked historical entries are evidence pointers, not freshly proven live
capabilities. The management layer is a newer explicit requirement outside the
original checklist and must be implemented/verified without hiding it inside
the 89 checked entries.

Isolation probe: `controlled_local_qwen` launches the request child with
`env={}`, Python `-s -X utf8`, and no OS file sandbox. A real separate Python
process with those same flags and an empty environment successfully read a
temporary unrelated mode-0600 sentinel owned by this user. The sentinel held
only a synthetic marker and was removed with its temporary directory. No real
private files, Keychain entries, or credentials were accessed. This establishes
that environment stripping is not a same-user filesystem security boundary;
it does not establish that the current model child exposes arbitrary file tools
or that any private-data leak occurred. Item 84 remains open with contrary
evidence, not merely an unperformed test. A future restricted runner must be
tested against harmless denied-file sentinels while retaining only the explicitly
required model endpoint and runtime files. Do not claim isolation from the
absence of a leak in ordinary model output.

### Restricted-worker design — approved and staged

Owner explicitly approved candidate implementation in chat. v46 now implements
the restricted request child; fresh sentinel, network, process and cancellation
tests pass. Framework-Python compatibility was independently reviewed and fixed.
The design rationale below is retained; it is not a claim that the parent Office,
Ollama daemon, or every same-user integration is sandboxed. Item 84 stays open
for broader acceptance rather than being closed by this narrower boundary.

Dependency inspection: the current request child reimports `seat_runner.py`,
which pulls in profile, department, council, and execution modules although
its actual job is just a bounded HTTP request. Python `-s` excludes user-site
packages but still leaves the environment's site-packages directory on sys.path.
It is not isolated mode. The observed runtime lives outside the app folder;
blindly denying all user-directory reads would also break Python startup.

Recommended staged approach: separate the model-request child from the Office
control-plane imports; use isolated Python startup without site initialization,
validated stdin/stdout only, a deny-by-default OS profile, and explicit runtime
file access. Permit only the fixed Ollama endpoint, not every localhost port.
The parent retains seat authentication and scoped connector calls; the model
child receives no Owner/seat/provider credential, ledger path, connector grant,
or general file-read command. No permissive fallback if isolation is unavailable.
Manual work remains available with a clear blocked-execution status.

Alternative: a dedicated OS account/container gives a different boundary but
requires installation/account administration and has a larger operating burden.
Environment cleanup alone is ruled out by the sentinel evidence. The recommended
local sandbox is not a VM and must not be described as one.

Before enabling it, prove: necessary imports and one synthetic local model reply
work; unrelated same-user and outside-project mode-0600 sentinels cannot be read;
writes outside the permitted channel fail; other localhost ports and external
network are denied; subprocess/tool execution and credential-service access are
denied; Stop still reaps the actual child and late submissions remain rejected.
Do not test with real keys. A separate-machine check and a platform-specific
unsupported-state check are needed. Do not silently relax denials to get a model
reply. These are acceptance requirements, not implemented claims.

- Full VoiceOver review across critical workflows, not only DOM roles.
- OS-level isolation from same-user files and credential stores.
- Upstream model/GPU termination evidence beyond local client cancellation.
- Clean-machine install and launch, not merely a fresh directory on this Mac.
- Authenticated live project-filter and department pause/resume acceptance.
- Separately approved external action with a just-in-time confirmation.
- Full requirement-to-live-evidence audit after an approved rollout.

## Owner decisions needed, without asking for secrets

1. Dedicated portfolio-manager design is approved. Verify exact existing-floor
   assignments and review the implementation before activating any new seats.
2. Select one inference pilot seat and maximum spend. Approve concrete
   restrictions separately before modifying VPS keys. Keep the rest inactive.
3. Review the candidate Owner entrance and 3D Office. Record specific acceptance
   or defects; automated tests cannot supply the Owner's aesthetic judgment.

Continue safe local work while these decisions are open. Do not deploy, claim
completion, expand access, or mark the goal blocked merely because these choices
are pending when meaningful in-scope technical work remains.

## Approved management design — 2026-12-05

Approval provenance: Owner replied "yes its good" to the recommendation to
retain floor CEOs, add three dedicated portfolio managers, and have Head Chef
coordinate those three. This records the design decision only; it is not an
Agent Registry update, runtime activation, API provisioning, or access grant.

| Proposed dedicated role | Coordination remit | Escalates to |
| --- | --- | --- |
| Delivery portfolio manager | Related delivery departments; cross-team dependencies, deadlines, and resource conflicts | Head Chef |
| Growth & Customer portfolio manager | Related growth/customer departments; campaign and customer-work dependencies | Head Chef |
| Operations & Insights portfolio manager | Related internal operations/reporting departments; operational dependencies | Head Chef |

These are role labels, not provisioned agent IDs. Exact floor membership must
be reconciled with the actual roster; the labels do not invent departments or
imply financial/confidential access. Existing workers, observers, and CEOs are
retained. Do not add three seats to the verified inventory until implemented.

Routine work remains inside its floor under existing authority. Observers check
worker evidence; floor CEOs own department outcomes. Only cross-floor conflicts,
dependencies, or priority exceptions reach portfolio managers. Only unresolved
cross-portfolio tradeoffs reach Head Chef. Head Chef sets priorities and brings
decisions to Owner rather than authoring all deliverables or approving its work.
Independent QA/assurance retains a direct escalation path, including to Owner
when the reviewed manager or Head Chef is involved. No layer reviews itself.

Owner retains access changes, spending, publishing, high-risk approvals, and
stop-any-run authority. Reporting relationships never imply broader data/tool
access. Existing stop and risk gates must dominate all manager handoffs.

Implementation acceptance checks (not yet executed):

- Exactly three distinct manager identities; no duplicate CEO/meeting seats.
- Every implemented department maps to exactly one portfolio; reserved floors
  remain unstaffed unless separately approved.
- A routine task completes without unnecessary portfolio/Head-Chef approvals.
- A cross-floor dependency reaches its manager; a cross-portfolio conflict
  reaches Head Chef with evidence and options.
- Self-review is rejected; independent assurance can bypass the subject.
- Spending/access/publishing requests stop at the Owner gate, and Owner stop
  prevents subsequent manager dispatch and downstream work.
- Inventory, office map, reporting UI, and runtime agree on identities and
  relationships before any rollout is claimed.

### Roster reconciliation and proposed floor allocation

Source inspected: staged v44 `departments.json`, `agent_access.py`, and
`lobby-elevator.js`. This is a proposed allocation under the approved three-role
structure, not a live roster change. Floor numbering follows the existing
department array. Specialist meetings reuse invited CEOs; they are not extra
specialist seats.

| Floor | Existing department | Proposed portfolio | Review independence |
| --- | --- | --- | --- |
| 1 | Design | Delivery | Independent QA |
| 2 | QA | Operations & Insights | No self-review; direct assurance escalation |
| 3 | Research | Growth & Customer | Reviewer independent of author |
| 4 | Web Dev | Delivery | Independent QA/security when applicable |
| 5 | Marketing | Growth & Customer | Reviewer independent of author |
| 6 | Operations | Operations & Insights | Reviewer independent of author |
| 7 | Knowledge | Operations & Insights | Reviewer independent of author |
| 8 | Accessibility | Delivery | Can escalate accessibility defects independently |
| 9 | Data Analysis | Operations & Insights | Reviewer independent of author |
| 10 | Customer Experience | Growth & Customer | Reviewer independent of author |
| 11 | Documentation | Delivery | Reviewer independent of author |
| 12 | Product | Delivery | Reviewer independent of author |
| 13 | Brand | Growth & Customer | Reviewer independent of author |
| 14 | Content | Growth & Customer | Reviewer independent of author |
| 15 | Localization | Delivery | English-only scope remains; voice deferred |
| 16 | Finance Review | Operations & Insights | No spending authority; direct Owner escalation |
| 17 | Security Review | Operations & Insights | May bypass any reviewed manager |
| 18 | Independent Audit | Operations & Insights, administration only | Findings cannot be suppressed by this portfolio; direct Owner escalation |

Allocation totals: Delivery 6 departments, Growth & Customer 5,
Operations & Insights 7. Each of the 18 existing floors appears exactly once.
Portfolio membership is not permission inheritance or approval authority.
In particular, QA, Finance Review, Security Review, and Independent Audit are
not obliged to obtain the subject's permission before reporting a finding.

Existing unique-seat live baseline remains 217 (180 workers, 18 observers,
18 floor CEOs, one Head Chef). The implemented v46 candidate has 220 distinct
addresses including the three dedicated managers, verified by Python and roster
tests and browser export. This does not mean 220 live or model-activated agents.
Floor 19 remains an invited meeting of existing CEOs, not 18 new agents.
Floor 20 remains roadmap discussion with existing identities; manager attendance
and agenda changes are pending implementation, not additional meeting agents.
No reserved department floor currently exists in 1–18; creating one requires
an explicit relocation/retirement decision rather than silently deleting staff.

### Runtime integration design — Owner-approved, candidate implemented

Fresh source inspection found a material integration gap: `office.py`
`tower_transition` still implements serial Worker → Observer → Section CEO →
Consultant Room → Head-Chef Engine progression for workflow 2. A legacy Manager
stage exists for older workflows but is not one of the proposed dedicated
portfolio identities. Do not relabel or revive that stage as implementation.
`assigned_seats` and `agent_access.directory` currently have no portfolio roles.
`council.settings` requires the origin and QA among 2–6 invited departments;
its version-bound positions and dissent checks must survive any routing change.

Recommended implementation: an explicit, versioned coordination case separate
from artifact production/review. Do not add three mandatory approval stages.
Alternatives: a serial manager stage would reproduce the bottleneck; a visual
org-chart-only change would leave actual dispatch unchanged. Neither meets the
approved outcome. This recommendation changes no live behavior yet.

Each case records an immutable origin run/artifact version, involved departments,
issue type, concise evidence, proposed options, responsible coordinator,
independent reviewer where required, and revision-bound resolution. A decision
is a recommendation record, not an executable command or permission grant.

Routing precedence:

1. Stopped/paused work cannot trigger downstream execution. Preserve existing
   pause semantics; a coordination record cannot resume a run.
2. Owner-reserved actions and high-risk/unknown-risk requests go to Owner review.
3. Findings concerning the coordinator or Head Chef bypass that subject to
   independent assurance/Owner. Never select the author as final reviewer.
4. Routine, single-department work follows floor review and existing completion
   gates without mandatory manager, council, or Head-Chef involvement.
5. Multi-department dependencies within one portfolio go to its manager.
6. Cross-portfolio conflicts go to Head Chef with the affected managers' positions.
7. Floor 19 is an optional specialist consultation, not automatic universal
   attendance. Existing CEO identities contribute version-bound positions.
8. Floor 20 records strategy recommendations; Owner accepts material roadmap
   changes. Managers cannot silently accept or commission an Owner decision.

Technical scope: add a pure policy module and tests first, then candidate-only
directory/eligibility and coordination records, then Office visualization and
end-to-end dispatch checks. All old runs retain their workflow semantics; no
automatic migration or silent rewriting of pending approvals. New workflows use
an explicit version. Credentials, model routes, and tools remain separately
scoped; adding a reporting identity must not grant an inference key.

Validation: test every precedence branch, unknown departments/risks, forged
actor and stale-revision rejection, independent bypass, same-portfolio and
cross-portfolio cases, bounded evidence, duplicate submission, and Owner stop
during handoff. Browser proof must show the same coordinator as the server and
prove routine work skips unnecessary escalation. Regression must preserve the
version/dissent checks in council and all pre-existing work/stop controls.

Status: Owner subsequently approved both candidate designs explicitly. v46
implements the coordination record/API, scoped manager inboxes, Owner views,
three distinct strategy workstations and versioned routine-work policy.
Candidate tests and limits are in V46_CANDIDATE_VERIFICATION.md. Live deployment,
keys and spending remain excluded. Legacy/API requests without the explicit
portfolio-v1 policy retain their original semantics.
