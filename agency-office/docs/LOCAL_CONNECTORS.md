# Local connector: Graphify relationships

The seat setup screen separates **catalog references** from a **runnable local
adapter**. Adding a plugin reference still does not activate a connector.

## Grant one worker access

1. Select the worker in the tower, unlock the Owner console, and choose
   **Configure seat**.
2. Select **Verify graph snapshot**. The app opens the existing Graphify
   node-link JSON at its fixed Foundation location and fingerprints it.
   Verification checks this adapter's approved projection, not whether the
   graph is current or whether inferred edges are correct.
3. Select **Grant Graphify for this seat**. Other seats are unchanged.
   **Revoke seat grant** blocks new calls immediately. A changed snapshot must
   be verified and authorized again.

Each call requires that worker's seat key, a current typed assignment, and
its active execution claim. Each claim can make at most three calls.

```sh
.venv/bin/python seat_runner.py --assignment ASSIGNMENT_ID --submit --graph-topic task-lifecycle
```

The managed runner asks for the worker key locally, then requests one
Graphify projection for the chosen topic before using Qwen. Supported topics
are `session`, `task-lifecycle`, `handoff`, and `foundation`. An explicit
query is required; grant alone does not read a graph or start work.

## API and scope

`POST /api/agents/v1/tool` accepts only `id`, `revision`, `claim`, `tool`
(`graphify.relationships`), and `topic`. Replies contain up to eight approved
module relationships with relation, confidence, location where attributable,
snapshot fingerprint, and a receipt ID. They never include node text, file
contents, secrets, arbitrary paths, or the full graph. The original graph is
read-only and is not rebuilt, edited, or exported.

The Owner dossier records the tool ID, requesting seat, snapshot, count,
and timestamp. The server rejects a managed submission that used a withdrawn
grant. Revocation is not retroactive deletion of data already returned.
Ollama is local; this adapter itself makes no network requests.

## Let the local model choose one context read

For Research, Knowledge and Documentation work, a seat runner can request
`--choose-context` on an explicit `--submit` assignment. It cannot be
combined with `--graph-topic`. The current verified seat grant sets the
claim's menu. A new grant cannot widen an existing claim. If no approved
topic is available or the owner-set budget is too small, the work goes
straight to drafting without a selector call.

The selector sees only a short brief and subject; the only outputs are
one listed topic or no tool. It can read at most once and must leave at
least 64 output tokens for drafting. The selector reserves up to 64 output
tokens and 12 seconds inside the original claim. An invalid selection
fails without submitting or invoking a tool. Revoking the grant preserves
the existing no-late-submit boundary. The dossier shows the choice and
reported output tokens; this does not prove that the selector saves time
or tokens compared with a direct draft.

In the disposable rehearsal, local Qwen selected `task-lifecycle`, read
eight approved relationships, and submitted a typed Research draft to the
Observer. It reported nine output tokens for the choice and 74 total.
The Owner dossier displayed the route and the real tool receipt. The
source snapshot checksum was unchanged; no live grant was changed.

Gmail, GitHub, Figma and other Codex catalog items remain references.
Selecting one does not transfer account authorization. Each real external
connector needs its own reviewed local adapter and separately scoped owner
approval.

## Evidence

Tests cover verify-without-grant, approved projection, three-call ceiling,
revocation, replacement snapshots, stale submission, and Owner/worker scope.
The browser walkthrough granted and revoked a disposable Research seat
against the real Foundation snapshot. A separate disposable managed Qwen
run reached Observer after reading eight scoped relationships. The graph
fingerprint matched before and after the run. No grant was saved in the
Owner's live ledger.
