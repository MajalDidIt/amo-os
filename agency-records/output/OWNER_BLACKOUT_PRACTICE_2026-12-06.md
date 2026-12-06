# Amo's blackout practice card

Keep this with the dated recovery report. No credentials belong on this card.

1. **Identify the failure before restarting.** A dead office page, unavailable
   internet and missing local model are three different problems. On December 6,
   office ports 8766/49335 were not listening; Ollama's port was listening. This is
   a dated observation, not a permanent status.
2. **Preserve work.** Record the last run ID, exact artifact version, reviewer
   findings and next approved action. A draft is not approval. Don't start a
   migration or restore while power is unstable.
3. **Choose manual work when needed.** Cloud APIs cannot be your blackout plan.
   A local model also needs its weights and working runtime already on the Mac.
   Never assume a model listed in a menu can generate.
4. **Separate three recovery assets.** Source ZIP = app code. Private SQLite
   backup = work/history and potentially sensitive access records. Runtime,
   model weights and secret-store recovery = separate prerequisites. None
   replaces the others.
5. **Practice on a copy.** The December 6 rehearsal restored the preview ledger
   into `output/.recovery-rehearsal-2026-12-06/preview-restored.sqlite` and verified
   every table/record. Never point a restore at the working ledger. Do not start
   that copy with provider access just to see whether it opens.
6. **Check authority after recovery.** Keep jobs held; reconcile old leases and
   approvals before resuming. Restoring a database is not permission to replay
   requests, publish, spend, send messages or change access.
7. **Protect against device loss separately.** These copies are on the same Mac.
   Before relying on them for disaster recovery, choose approved encrypted
   off-device storage and test access/recovery. Do not upload private ledgers to
   a repository or conversation.

Your first learning exercise: explain, without looking, why a source ZIP cannot
recover your assignment history, why a QA pass is not permission to publish, and
why a stopped local request does not guarantee a provider quota refund.

Pass condition: you can identify the three recovery assets and the exact place
you would stop for help, without revealing a key or overwriting working data.
This card is instruction, not evidence that the exercise has been completed.
