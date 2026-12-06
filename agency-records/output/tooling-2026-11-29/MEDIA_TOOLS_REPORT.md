# HyperFrames local installation and render — 2026-11-29

## Verified result

HyperFrames is installed and a real local synthetic MP4 render passed. This report covers HyperFrames only; OpenMontage was tested by the coordinating agent.

- Runtime: `/Users/amomajal/.local/share/amo-tools/hyperframes-runtime/node_modules/.bin/hyperframes`, exact npm version **0.9.106**. Its lockfile is retained in that runtime directory. Main agent previously verified npm audit 0.
- Official source: https://github.com/heygen-com/hyperframes at **3f0a20b2c3cb1de43f80287f7227606abff6f501**, retained at `/Users/amomajal/.local/share/amo-tools/hyperframes-source`.
- Two official core skills installed with the pinned GitHub skill installer: `/Users/amomajal/.codex/skills/hyperframes` and `/Users/amomajal/.codex/skills/hyperframes-cli`. Available next turn. No other HyperFrames skills were globally registered; existing tool integrations were not duplicated.
- Both skills received a narrow, clearly labelled local adaptation: absolute pinned CLI instead of floating npm/bootstrap; telemetry off; no unsolicited usage/feedback/account submissions; isolated FFmpeg paths; no automatic updates/hooks; explicit boundaries for cloud/auth/paid/public actions. Remaining authoring/check/review guidance and default invocation policy are preserved. Optional companion instructions remain accessible in the pinned source only.
- Both skills passed `quick_validate.py`. Initial validation under system Python failed because PyYAML was absent; rerunning the same validator with the already-isolated AgentReach Python (PyYAML installed) passed. No global Python package installation was needed.

## Isolated encoding dependencies

FFmpeg and FFprobe **9.1-tessus** installed at:

- `/Users/amomajal/.local/share/amo-tools/ffmpeg-9.1/ffmpeg`
- `/Users/amomajal/.local/share/amo-tools/ffmpeg-9.1/ffprobe`

Source: the [official FFmpeg download page](https://ffmpeg.org/download.html) links to [Evermeet macOS builds](https://evermeet.cx/ffmpeg/). Exact downloads were `https://evermeet.cx/ffmpeg/ffmpeg-9.1.zip` and `https://evermeet.cx/ffmpeg/ffprobe-9.1.zip` (their HTTPS distributor redirect was followed). FFmpeg itself publishes source, not these third-party compiled binaries. The Intel builds run under Rosetta already present on this Apple Silicon Mac; no Rosetta/Homebrew/system-package install was performed. Both `-version` executions succeeded.

Downloaded archive SHA256 values:

| Archive | SHA256 |
|---|---|
| ffmpeg-9.1.zip | `9962f7b3c01af9ac89673c91df9ef998343a280ac0857c295e2d2a301820598a` |
| ffprobe-9.1.zip | `fe81b028c213d6387a5c6b315692b3ceddcd31eb6dae55bbcae257a862573918` |

These are locally recorded integrity hashes, not independently authenticated publisher signatures. GPG was unavailable; signature verification is not claimed. Archives remain beside the executables. No quarantine/security setting was changed.

## Real test evidence

Test project: `/Users/amomajal/Documents/ChatGPT/Amo os/output/tooling-2026-11-29/media-smoke`.

Scaffolded using `init --skip-skills --skip-transcribe --non-interactive`, then made a deliberately small, silent 2-second title animation at 640×360 and 12 fps. GSAP 3.15.0 is a local asset fetched from its pinned jsDelivr npm URL. No user media, account content, or private project data was used.

`check --json --samples 3` completed with `ok:true`, `browserSkipped:false`, zero lint/runtime/layout/contrast errors or warnings, and 3/3 contrast samples passed. Motion-sidecar checks were disabled because no sidecar was authored; visual animation/render testing is separate. Audio-none is expected for this silent smoke test. Saved full check:

`media-smoke/.hyperframes/artifacts/checks/e108e6af-537b-4026-917e-6e4419687a16.json`

`render --quality draft --workers 1 --fps 12 --strict` completed a real encode. The first render downloaded managed Chrome, and the compiler fetched/cache-resolved Inter font faces. This is a local renderer, **not a zero-network first-run test**. It used hardware GPU / drawelement capture and reported an 8.3-second render pipeline, excluding the initial browser acquisition.

Output: `media-smoke/local-smoke.mp4`. FFprobe independently confirmed:

| Property | Observed |
|---|---|
| Codec | H.264 |
| Dimensions | 640×360 |
| Frame rate | 12/1 |
| Frame count | 24 |
| Duration | 2.000000 seconds |
| File bytes | 64,652 |

Decoded the MP4 at 1 second to `media-smoke/decoded-frame.png` and visually inspected it: legible white “Local render test” text centered on black, no blank/corrupt frame. This proves this simple local composition renders; it does not validate complex audio, footage, 3D, cloud rendering, transcription, or paid services.

`doctor --json` confirms FFmpeg, FFprobe and Chrome available. Its overall `ok:false` is due to optional whisper-cpp/Kokoro/MusicGen missing and Docker not running. None prevented this local render. Doctor notes loudness comparisons are standardized on FFmpeg 8.0.1; do not equate 9.1 loudness numbers with that baseline.

## Reuse without global changes

Set per invocation:

```sh
HYPERFRAMES_NO_TELEMETRY=1
DO_NOT_TRACK=1
HYPERFRAMES_FFMPEG_PATH=/Users/amomajal/.local/share/amo-tools/ffmpeg-9.1/ffmpeg
HYPERFRAMES_FFPROBE_PATH=/Users/amomajal/.local/share/amo-tools/ffmpeg-9.1/ffprobe
```

Then call the absolute pinned CLI above. These are process settings, not shell-profile edits. No persistent preview server was left running. No cloud/paid jobs, auth, cookie import, public uploads, feedback, events, global hooks or Codex configuration changes were performed. Telemetry opt-out flags were passed on every CLI invocation. Prefer this toolkit for editable HTML-based animated video; existing slide tools remain preferable for ordinary presentations.

Acceptance gates satisfied: pinned runtime and source, isolated encoder dependencies, two minimal non-duplicated core skills with safe local policy, actual browser check, actual encoded file, independent metadata probe, decoded-pixel inspection. Keep all installed runtime/source directories in place for the skill references and absolute commands to remain valid.
