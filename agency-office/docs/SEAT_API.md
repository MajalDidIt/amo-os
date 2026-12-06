# Amo Office seat API

The seat API identifies one local job seat; it is not an OmniRoute, Qwen, or
other model-provider credential. All 180 worker seats, 18 Observer seats,
18 CEO seats and one Head-Chef seat are eligible for individual keys.
Consultant Room seats represent the same department CEOs, not extra identities.
Council decisions and final closure remain owner-operated.

A worker seat can separately receive an Owner grant for the bounded
[Graphify relationships adapter](LOCAL_CONNECTORS.md). A seat key alone
does not authorize this or any other connector.

## Provision one seat

1. Launch the Command Center, open the 3D Office, and unlock its owner console
   with the launch key displayed in your local server terminal.
2. Select a department, then an avatar or seat name. Choose **Issue seat key**
   and confirm. Save the one-time value in a local secret store. The office
   stores only a hash and credential lifecycle metadata.
3. Use **Rotate seat key** to replace a lost key. **Revoke seat key** stops
   subsequent API calls immediately. Neither action discards the assignment.
   Do not send keys in prompts, place them in project files or log them.

New seat keys expire 24 hours after issuance, at the exact UTC expiry time
shown in the Owner seat console. Rotation issues a fresh 24-hour key and
invalidates the old one immediately. An expired key cannot call the seat API;
the Owner must issue a new key. Legacy key rows lacking an expiry are retained
for audit but fail closed, rather than receiving an invented lifetime.

## Local API

Use the literal loopback host, default port 8766. Send the seat key only in
the `Authorization: Bearer …` header.

| Method and path | Behavior |
|---|---|
| `GET /api/agents/v1/inbox` | Returns the authenticated seat and its currently actionable assignments. An assignment includes a brief, stage, revision and most recent handoff, not the entire owner trail. |
| `POST /api/agents/v1/decision` | Accepts JSON with `id`, `revision`, `decision` (`advance` or `return`) and a short `note`. The current seat and revision must match. A worker cannot return its own submission. |

For a commissioned coworker profile, the Design worker advances with
`artifact: {name, role, summary, next_step}`. The Observer and separate QA
seat supply `artifact_version` from their inbox when reviewing. The server
rejects stale versions and refuses a QA pass when the profile's name or role
does not match the approved source. Open `/seat-desk.html` to see the rendered
profile and review it without the owner key. A returned profile remains in
the owner's history and needs a changed submission.

### Consult on a reviewed profile

The commission form defaults to a Consultant Room agenda. Design and QA are
required members; the Owner can invite up to four additional department CEOs.
Existing non-council profiles keep their original workflow.

1. A passed profile goes to its Design CEO, who sends it to the Consultant
   Room. All invited CEOs receive the same versioned artifact and agenda.
2. CEO seats use `comment`, `endorse`, `dissent`, or `needs-evidence` as the
   decision. Submit the agenda's `artifact_version`, current `revision`, and
   a single-line note. A comment is not a position. Each department gets one
   recorded position per round; older rounds are retained if work returns.
3. The Owner records minutes after all positions arrive and explicitly
   acknowledges dissent and evidence requests. Head-Chef receives the same
   artifact, contributions, and minutes. A Head-Chef advance includes one to
   five `roadmap` objects with `department`, `title`, and `acceptance`.
4. Only the Owner accepts the recommendation. Accepted items appear in the
   Owner Desk as **Planned**; no assignments, tools, or external actions start.

The local Qwen runner can draft CEO or Head-Chef advice from the council record.
It preserves every final position, gives the model a bounded recent discussion
excerpt, and never submits a council position or Head-Chef proposal by itself.

Use the latest revision from the inbox. Re-fetch on rejection; do not retry
blindly. A stop, revocation, or reassignment prevents a late commit but does
not erase in-flight model computation. Return produces a fresh revision.
The owner can record a decision manually; its actor is Amo, never an agent.

## Run a worker once with local Qwen

From the Command Center directory, after starting a review for the chosen seat:

```sh
.venv/bin/python seat_runner.py --inbox
.venv/bin/python seat_runner.py --assignment ASSIGNMENT_ID
.venv/bin/python seat_runner.py --assignment ASSIGNMENT_ID --submit
```

The runner asks for the key without echo, then contacts only local Amo Office
and local Ollama. A draft is read-only unless `--submit` is used on a typed
worker order. Submission acquires a scoped claim; see [Managed local
execution](LOCAL_WORK_EXECUTION.md) for limits, receipts, and stop behavior. Only a
Worker can use `--submit`; it sends the draft to the Observer, not to the
Owner. Review seats may draft advice, but the model runner does not submit
their decisions. Review the real artifact and evidence before accepting.
No tools, network fallback, account credentials, or paid routes are attached.

## Boundaries and verification

The key limits access **at these API endpoints**, not what an arbitrary program
on the Mac can do. Do not give third-party code broad local access or expose
this server over a public tunnel. The local ledger and filesystem are trusted
at the macOS account boundary. No autonomous council, long-running scheduling,
tool execution, provider activation, or independent approval by the model is
part of this release.

Regression checks: `.venv/bin/python -m unittest discover`. The browser
flow in `test_agent_console.js` uses a disposable listener and ledger,
not the real owner's key. It checks issuance, scoped inbox, handoff,
the owner refresh, secret removal, and revocation.

## Owner-only access history

In the Office, select a seat after unlocking the Owner console, then
choose **View access history**. This read-only view lists that seat's
recorded issue, rotation and revocation events with absolute times,
newest first. Older pages are loaded on demand, 25 events per page.
It never displays a key or digest, and does not issue or rotate a key.
For local Owner clients the action is `agent-history` on
`POST /api/office`, with `seat_id` and optionally the previous
response's `next_before` as `before`. A seat key cannot call it.

## Preview seat removal without changing access

Run this against a recent isolated ledger snapshot before making any
retirement or reassignment decision:

```sh
python3.12 seat_retirement_preview.py --source /path/to/office-snapshot.sqlite --seat design/worker-1
```

The report lists current work, future review or meeting stages, assignments
that may return to the seat, and any held execution attributed to that seat.
Unclassified open run IDs need a human check. It includes no briefs,
artifacts, notebook entries, or credential material. Use it as a point-in-time
dependency check, not as permission to retire a seat. It issues/revokes no keys
and neither quarantines work nor changes access.

The staged Owner API has two distinct actions: `agent-retirement-preview`
returns a revision for a selected seat, and `agent-retire` requires that
revision, the exact seat ID repeated as confirmation, and a reason. The
second action is not available to agents. Use only a disposable Office for
testing it until the Owner explicitly approves live activation.

The retirement transaction preserves drafts, QA receipts, and history. It
quarantines dependent work (including waiting roadmap orders), cancels
outstanding claims, revokes the seat credential, and then records the
archived identity. Unknown open work blocks retirement until reviewed.
A quarantined order can be inspected and stopped; recommissioning must use
an available seat. No automatic reactivation or work release occurs.

