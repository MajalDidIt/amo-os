# Snapshot and restore an isolated Office ledger

`ledger_backup.py` is an explicit local operator tool. It does not expose a
browser backup download, start a schedule, create keys or replace the live
ledger. Source packages are not ledger backups.

Use the existing project Python environment. First create a private directory
outside the app's public/static files and cloud-sync folders. Choose explicit
absolute paths; the destination must not exist. Keep backups private: they
contain briefs, artifacts, notebook reports and credential hashes/history.
File mode 0600 is enforced, but the file is not encrypted. Use approved
encrypted storage for sensitive records; do not email or publish it.

Commands (replace the uppercase path placeholders):

```sh
.venv/bin/python ledger_backup.py snapshot --source /ABSOLUTE/SOURCE/ledger.sqlite --destination /PRIVATE/BACKUPS/office-copy.sqlite
.venv/bin/python ledger_backup.py restore --source /PRIVATE/BACKUPS/office-copy.sqlite --destination /PRIVATE/REHEARSAL/restored.sqlite --sha256 RECORDED_SHA256
```

The snapshot uses SQLite's backup API, not a byte-copy of only the main file,
so committed WAL contents are included. It opens the source read-only,
checks SQLite integrity and the Office `runs` table, builds privately, checks
the result and publishes without overwriting an existing path. The receipt
prints destination, integrity, durability and SHA-256, not record contents;
keep that checksum separately.
It also reports whether directory sync was confirmed. If publication succeeded
but that sync failed, the receipt says so; the copy exists but its persistence
across immediate power loss is unconfirmed. Do not retry over that path.
Restore requires that recorded checksum and creates another isolated copy.
It first copies and hashes the exact backup byte stream into a private
standalone file, so a source WAL or later source change is not consumed by
restore. Use a completed snapshot receipt, not a checksum of a live main
database file: that main file alone may omit committed WAL transactions.
A checksum detects changes against that receipt; it does not authenticate
an untrusted backup or prove business correctness.

## Before any real recovery

1. Stop operators and supervised runs safely; preserve the current ledger and
   its evidence. Do not repair by overwriting your only copy.
2. Restore to a new private directory. Review schema, artifacts, versions,
   handoffs, current stages and credential lifecycle history there.
3. Treat claims, leases and external effects as stale until reconciled.
   An older snapshot can resurrect a key revoked after it was taken. Do not
   connect restored credentials or jobs to the live Office automatically.
4. Promotion, access reconciliation and operator restart need a separate
   explicit Owner decision. This tool deliberately has no promotion command.

This covers only SQLite state, not models, source code, Graphify source
snapshots, OS Keychain, provider credentials or the rest of the Mac. It does
not establish a scheduled backup policy or recovery-time guarantee.

## Evidence

`test_ledger_backup.py` creates only disposable data, snapshots/restores a
versioned artifact and revoked key, compares complete SQL dumps, checks the
version link and confirms authentication still rejects the revoked key.
Separate tests cover committed WAL data, source preservation, destination
permissions, overwrite refusal, missing sources and wrong checksums.
The operator CLI roundtrip is tested as a subprocess. A separate restore
test confirms that source WAL rows outside the recorded main-file checksum
are not silently added to restored data.
No live ledger backup or restore was performed in this development step.
