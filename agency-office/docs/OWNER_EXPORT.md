# Local Owner source export

Run from the Amo Command Center source folder:

```sh
.venv/bin/python owner_export.py --output /absolute/path/to/new-owner-source.zip
```

The destination must be a new ZIP path outside this source folder. The command uses the explicit `owner_export_sources.txt` list, refuses missing files, symlinks, private-data paths and credential-like signatures, and records SHA-256 hashes in `export-manifest.json`. It does not read the live ledger or expose a download route. An existing ZIP is never overwritten.

The scanner is a guard against known token shapes, **not proof** that a source file contains no secrets. Before sharing an export, the Owner should inspect the allowlist and ZIP contents, particularly new documentation, fixtures and configuration. Do not share a refused export by bypassing the check.

## Rehearse a fresh macOS extraction

Use the packaged verifier with Python 3.12 and a **new** private destination.
It checks ZIP integrity and every source manifest hash, extracts without
overwriting an existing destination, and launches the shipped manual Office
fixture on an ephemeral loopback port. It does not reassign your home directory
or start the production server against your live ledger.

```sh
python3.12 -B verify_offline_source_package.py \
  --archive /absolute/path/to/owner-source.zip \
  --destination /absolute/path/to/new-private-rehearsal
```

The optional `--python /absolute/path/to/python3.12` selects the child runtime;
otherwise it uses the interpreter running the verifier. No virtual environment,
dependency installation, provider credential or model weight is needed for this
manual check. The child uses `-E -s -S`, an environment containing only PATH,
and macOS sandbox-exec with **all outbound connections denied**. The verifier
checks that local Ollama and internet connections are denied, verifies packaged
web assets and Owner authentication, then commissions/stops one disposable
manual order. It terminates the child and writes `verification.json` into the
private destination. The source extraction is retained for inspection. It never
restores an operational ledger or issues production seat/provider keys.

This verifies a same-Mac clean extraction and manual Office launch, not another
physical machine, OS-level file isolation, full browser behavior, Owner mastery,
or full model/voice installation. It fails if sandbox-exec is unavailable rather
than silently dropping the offline boundary.
The ZIP contains no provider or speech dependencies or model weights. A bare
venv can start the Office, but the full tests include tokenizer-backed model
tests (`tokenizers`) and speech package-detection tests (`faster-whisper`).
Those tests need the corresponding optional packages. Model inference and voice
also need separate local assets and configuration; do not install them merely
to run this manual smoke check.
