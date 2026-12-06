# Amo Office v26 — fresh-profile launch verification

- Archive: `amo-office-portable-launch-v26-source.zip`
- SHA-256: `e671ab6b67726adaeacdc67e86742ca108ffe30e36da1861602a51c7bf557942`
- All 208 extracted source-file hashes matched the manifest. The macOS launcher extracted as executable and passed `zsh -n`.
- On the existing macOS host, Python 3.12 created a package-free virtual environment in the extracted folder. The actual sandboxed server ran at `127.0.0.1:18766` using an empty profile directory, separate from the Owner installation. Build `86262190ad1c` served the Owner Lobby and separate Robot Office without browser exceptions and returned HTTP 403 for an unauthenticated ledger request.
- From the extracted archive and fresh environment, 36 selected export, HTTP fixture, roadmap, and execution tests passed. These tests use disposable state. The earlier uncorrected archive's full bare-environment run exposed three tokenizer-dependent errors and two speech-package detection failures; the launcher mode fix does not add those dependencies.
- This does not exercise Finder Gatekeeper, a separate machine, voice, inference, an externally connected service, or authenticated writes to the live ledger. Capability gate 98 remains open.
