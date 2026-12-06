# Amo Agency Office and Command Center

## Install on another Mac from GitHub

Prerequisites: access to the private repository, Git, and Python 3.12 with
venv. Authenticate GitHub on the new Mac using your own account. From a new
working directory:

```sh
git clone --branch codex/agency-office-install --single-branch https://github.com/MajalDidIt/amo-os.git
cd amo-os/agency-office
python3.12 -m venv --without-pip .venv
/bin/zsh './Run Amo Command Center.command'
```

Keep the Terminal open. Visit [Owner lobby](http://127.0.0.1:8766/) or
[3D office](http://127.0.0.1:8766/office.html). Enter the private launch key
printed in that Terminal in the local Owner form. Confirm the building loads
and that you can open the work ledger. Stop the launcher with Control-C.
The manual office uses a local SQLite ledger; a fresh installation does not
include your old assignments. Windows and Linux are not verified targets for
this macOS launcher.

**API continuity:** this source includes the seat API, routing adapters and
access checks, not usable provider secrets. Do not copy passwords into Git
or use the Owner key as a worker key. For manual seats see
[Seat API](docs/SEAT_API.md). For connected mode see
[OmniRoute enrollment](docs/OMNIROUTE_PREVIEW.md) and
[runner controls](docs/OMNIROUTE_RUNNER.md). The port-49335 preview expects
this Mac's private workbook, Keychain entries, previous isolated ledger,
filesystem paths and authenticated tunnel. Cloning alone cannot reproduce
that deployment; configure paths and enroll the new device privately before
trying it. Do not turn on paid dispatch to test the install. Voice and local
models also require separate assets; see below. The base install does not
download them or require external API credentials.

Local-first prototype for a visible, voice-first operational assistant.

## What works now

- Browser Command Center UI.
- Local OmniVoice TTS on Apple Silicon.
- Browser microphone capture and local faster-whisper transcription.
- Ask to save a new project note from approved sources. Each note is created exclusively in `~/Documents/Amo Output/Project Notes` and verified on disk. In the same conversation, ask a follow-up about the note to reread it. Stop ends that conversation.
- Local model planning and grounded answers with validated, read-only list/search/read tools. Qwen3.5 4B Q4_K_M is the configured evaluation candidate; it must be installed in Ollama before use. This is a restricted pilot, not a general autonomous operator. See the evaluation report for observed acceptance status.
- Short-lived in-memory conversation context for follow-ups, dated source excerpts, and manual correction.
- Spoken yes/no confirmation for a pending five-file Command Center inspection, bound to the conversation and expiring after two minutes.
- Explicit confirmation boundary: it proposes actions but does not operate the desktop, browser accounts, finances, or online services.

## Run

Candidate management and process-isolation controls are described in
[Portfolio coordination and isolated execution](docs/PORTFOLIO_COORDINATION_AND_ISOLATION.md).
The 220-seat candidate directory is not evidence of activated model keys.

For a fresh Owner ZIP on macOS, extract it into a new folder. With Python 3.12
already available, open Terminal in the extracted folder and create the local
environment. The manual Office UI and SQLite workflow need no pip packages:

```bash
python3.12 -m venv --without-pip .venv
/bin/zsh './Run Amo Command Center.command'
```

After setup, the `.command` file can also be opened from Finder. For a test
copy that must not use your real Owner ledger, follow the isolated-profile
rehearsal in [Owner source export](docs/OWNER_EXPORT.md) instead.

Owner chat additionally needs the `tokenizers` Python package and an approved
local Qwen3.5-4B tokenizer JSON. Set `AMO_TOKENIZER_PATH` to its absolute path
before launch on another Mac. No tokenizer download or installation is automatic.
Missing or invalid setup stops chat before inference; manual Office work remains
available. Use a tokenizer matching the configured model; an arbitrary tokenizer
file is not evidence that the model's context accounting is correct.

Open `http://127.0.0.1:8766` for the Office. The launcher applies an outbound-network sandbox allowing loopback. English text and manual seat work do not need microphone access. Where speech is enabled, the installed faster-whisper `small` model is loaded from local cache only; no automatic model download occurs during a turn.

The Office captures its allowlisted browser assets at startup and hashes the
same bytes into the build ID. Editing those files on disk does not change a
running Office. After a planned restart into a verified package, reopen the
Lobby and separate Office tabs together. Refreshing alone cannot switch the
build, and an already-open tab may still hold code loaded before restart.
Generated audio and operational data are not part of the browser asset snapshot.

In the Owner lobby, Workbench → System and project health → Local readiness gives four read-only checks: ledger readability, Ollama model listing, speech-input core files and speech-output Python/package/weight files. These checks do not install anything, run model generation, test the microphone, or prove audible playback. The configured-model banner is configuration, not a live health result. See the [offline field guide](field-guide.html) for the manual route and safe outage response.

## Current boundaries

OmniVoice is the local speech-output provider. Speech-to-text is faster-whisper. The configured model runs through localhost Ollama with thinking disabled and constrained JSON. The model selects tools; Python validates IDs and only reads approved assets, not arbitrary paths. The catalog contains selected Command Center source files, previously approved project records, and top-level Markdown notes in this app's `knowledge/` folder. Credential-like lines and private-key sources are withheld; this is a precaution, not a comprehensive secret detector. Do not place secrets in approved notes.

Conversation history stays in process memory, expires after 30 minutes, and is bounded to four exchanges. Stop clears the voice session. Confirmation tokens are one-use and session-scoped; unrelated next replies, no, expiry, or Stop discard the pending inspection. Manual correction remains available. Browser and synthetic-audio tests are not proof of physical microphone accuracy.

No model tool can edit files, run shell commands, send messages, or control accounts. Knowledge coverage is limited to the approved catalog. Citation validation verifies source IDs, not the truth of every generated sentence; inspect the displayed excerpts. Model failure returns an explicit unavailable state, not a fabricated success. The app is terminal-bound, not verified login-persistent. `knowledge/verification-sample.md` is synthetic evaluation data, never a real business status.
### Agent seat API

The 3D Office can issue individual, owner-controlled work credentials. See
[Seat API and local Qwen runner](docs/SEAT_API.md) for setup, limits and tests.
The [Department Studio](docs/DEPARTMENT_STUDIO.md) adds ten typed work orders,
browser previews, independent review and locally downloadable receipts.
The [task-level route declarations](docs/TASK_ROUTE_DECLARATIONS.md) let the
Owner record difficulty, data sensitivity and required capabilities without
issuing a provider key or enabling cloud fallback.
The [transactional replay contract](docs/REQUEST_REPLAY.md) provides stable
receipts for supported decisions that carry a UUIDv4 request ID; it never
automatically retries an uncertain write.
Use [the Owner roadmap](docs/ROADMAP_COMMISSIONING.md) to commission a
reviewed follow-up and see what blocks another department.

### Replay office checks without touching the live ledger

From the app folder, use Python 3.12 or the existing `.venv/bin/python`:

```bash
python3.12 -m unittest discover
python3.12 browser_fixture.py
```

In the configured Playwright browser, run `test_roadmap_browser.js` as an
async function receiving a Playwright `page`. In Codex, pass the function
source to Playwright's browser-run-code tool. This is a real HTTP and
browser rehearsal on the separate loopback port 8767. Its test key and
data belong only to the fixture. The roadmap test does not require a
provider or model. The live app on port 8766 is not part of this test.
Stop the fixture with Ctrl-C to discard its temporary ledger; start it
fresh for each `test_*_browser.js` script. `test_owner_lobby_browser.js`
also needs the previously installed Graphify and Gmail catalog entries,
and `test_connector_browser.js` needs the local Foundation Graphify
snapshot.

The source archive has setup directions, app and test sources, and the
vendored Three.js renderer. It does not contain installed Python
environments, model weights, user keys, live SQLite state, voice files,
or private Foundation content.

For model comparison without changing the app's route, run
`python3.12 model_baseline.py qwen3.5:4b-q4_K_M qwen3.5:9b-q4_K_M`.
Both named models must already be installed in local Ollama. This checks
six synthetic facts, QA and routing cases one model at a time; it does
not send real work or automatically pull any weights. See the [agency
pilot](docs/AGENCY_FLOOR_AND_MODEL_PILOT.md) and [offline field
guide](docs/OWNER_OFFLINE_FIELD_GUIDE.md).
