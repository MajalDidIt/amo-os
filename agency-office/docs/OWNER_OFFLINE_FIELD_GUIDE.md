# Amo's offline field guide

The office needs two separate local services: the Owner Lobby at
`http://127.0.0.1:8766/` and Ollama at `http://127.0.0.1:11434/`.
The Lobby, 3D atlas, and manual seat ledger can work without a model.
Writing with local AI additionally needs a model already stored on the Mac.
Online model names and plugins are not an offline fallback.

## First two minutes: identify what failed

| What you see | Next move |
| --- | --- |
| The launcher reports the port is occupied and Office did not answer | Stop here. If you have Terminal, run `lsof -nP -iTCP:8766 -sTCP:LISTEN` to see which process owns the port. Don't kill it or enter an Owner key until you know what it is. This is not a reason to restore the ledger. |
| The Lobby opens, but local AI does not work | Open **Workbench → What can run now**. If the ledger is readable and the model is missing or unavailable, use manual seat work. A listed model is not proof it can generate. |
| The Lobby opens, but the existing ledger cannot be read | Preserve the working files and pause assignments. Test a known backup in a separate location; never restore over the working ledger. |
| The Mac is unavailable or power is unstable | Use a printed copy of this guide. A source ZIP does not hold your live records, and a copy on the same Mac cannot cover loss of the device. |

Keep three items separate and label each with its date: the Office source
package, a private ledger backup with its checksum receipt, and a short note
stating the last reviewed artifact/version and next approved action. Keep the
ledger on approved encrypted storage; keep keys out of the notes.

## The first practice session: prove the work can stop

Do this in the disposable office, not in the live ledger.

1. Start `browser_fixture.py` from the app folder. Open port 8767.
   The test key in the browser scripts applies only to this fixture.
2. Commission a small local brief that contains one fact and one
   acceptance check. Example: “Write a coworker card. The approved
   name is Mina and the approved role is Design specialist. QA compares
   both fields to the brief.” Name one writer and a separate reviewer.
3. In the Owner Office, inspect the exact run before acting. Record a
   specific reason and activate **Stop run**. Confirm that same run shows
   **Stopped** and that its stored trail retains the reason. Refresh the
   assigned seat's inbox: the order must be absent. Attempt a decision
   using the revision captured *before* Stop; the server must reject it.
   Keep the receipt. A changed button color alone is not proof, and a
   rejected late submission does not prove that model computation stopped
   immediately.

Next, repeat with a wrong role and let QA return it. That teaches the
most important skill in this office: describe what must be *true at the
end*, then look for the evidence and the easiest way it could be wrong.

## If internet access drops

- Check the local URLs before restarting anything. A working Lobby with a
  missing model is not a ledger failure. Work manually in the local seat
  workspace if Ollama is unavailable.
- If a model is present from before the outage, use the fixed local route;
  never search a cloud catalog for fallback. Take one small job at a time
  when the Mac is under load. Missing files and uncertain decisions stay
  in the handoff instead of being guessed.
- Keep approved briefs, essential source excerpts and known-good backups
  available on the device before an outage. Keep credentials in the
  approved secret store, separate from prompts, exports and printed notes.

## If power is unstable

Use the Mac battery for short, low-risk work and record the last reviewed
artifact and next action. Do not start a migration, restore, or bulk
download on uncertain power. If the device cannot run, use a printed
checklist and resume when it is safe. Before assuming a backup works,
restore a copy in an isolated location; never rehearse against the live
ledger. A source ZIP does not back up operational records or model weights.

## Practice: restore a copy before resuming

1. Verify the backup checksum and open the restored ledger in a separate
   Office. Do not overwrite or use your working ledger for this exercise.
2. Verify the exact version of a reviewed artifact and its matching QA
   receipt. Then compare open assignments and held claims against your latest
   known Owner decisions. The backup only knows what happened up to its capture.
3. If an old claim appears held, reconcile it before allowing new work. Stop
   or cancel it on the recovery copy when its status cannot be verified; record
   why and confirm the reviewed artifact remains available.

To cancel all held claims while creating the isolated copy, use the SHA-256
recorded when the backup was made:

```sh
python3.12 ledger_backup.py restore --source /path/to/backup.sqlite \
  --destination /path/to/new-review-copy.sqlite --sha256 RECORDED_SHA256 \
  --cancel-held-claims
```

The receipt reports how many claims were canceled. The option preserves
assignment stages, drafts, QA receipts and stored credential records. It
adds a recovery event and removes each canceled claim's authorization.
It does not pause departments, prevent deliberate new claims, stop external
workers, or make the copy safe to promote without reconciling later decisions.
Omit the flag for an exact logical restore when investigating an incident.

In the English-only rehearsal, a synthetic copy restored the exact reviewed
artifact and QA receipt. It also showed an older claim as held because Stop
occurred after the backup. The Owner stopped the restored claim without
changing the reviewed evidence. This verified a same-Mac isolated restore with
no network or model dependency; it did not test a different machine or
approve a replacement of the live ledger.

## A 15-minute routine to get better at directing AI

- **Three minutes:** Write the outcome, the approved facts, who can say
  yes, and one condition that makes the work fail.
- **Eight minutes:** Run one small brief through the cheapest capable
  route. Ask independent QA to name a specific defect, not to give praise.
- **Four minutes:** Compare the draft with the evidence. Save one example
  of a useful instruction and one mistake the next brief should prevent.
  Reward the worker for fewer verified returns or a clearer handoff, not
  for longer output.

Pass for the first session: run a reversible exercise, recover the exact
fact and handoff, and explain what the receipt proves and what it does not.

## Practice: catch a next step that only insiders understand

Use the **disposable rehearsal** described above, not your working
ledger. Commission Nova, Designer, with the first-time visitor Tester
Lab audience. Write “Hand off the draft via ORB-7” as the next step.
In the QA seat, quote “ORB-7”, select **Friction found** and return it:
the reader has not been told what ORB-7 means. Now try “Send your draft
to the reviewer named in the brief,” with a reviewer actually named in
the brief. Check the corrected version in the same QA seat. As Owner,
switch between the two receipts and explain what improved.

The skill to practice is separating the artifact, the reviewer's
interpretation, and a real-world outcome. Only the first two exist in
this exercise. You can perform it with the local browser and office
without asking a model or contacting anyone.
