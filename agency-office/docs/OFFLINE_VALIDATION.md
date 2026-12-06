# Local validation — 2026-11-21

## Browser-path follow-up

### Latest result: Whisper-small installed and selected

Official source: https://huggingface.co/Systran/faster-whisper-small (MIT; converted OpenAI Whisper-small), revision 536b0662742c02347bc0e980a01041f333bce120. Download completed; no package upgrade. Default STT changed from base to small. Model load and transcription verified under offline.sb.

Persian browser retest after normal-launcher restart PASSED for the bounded local-inspection command: recognized `مرکز فرمان را برسی کن.`, invoked inspect_command_center_assets, returned five actual file records and a Persian result, began playback, resumed listening, and stopped. Cold speech-worker run: transcription 1.167s, local inspection 0.00026s, synthesis 9.394s, server total 10.562s; browser last-speech-to-playback event 13.2s. This supersedes the earlier Persian fixture failure with Whisper-base below. Natural pronunciation remains for human listening judgment; this is controlled browser microphone input, not physical-microphone or acoustic verification.

Six Python regression tests pass. A physical microphone permission prompt remains; no physical recording was started. General-purpose local-model reasoning remains unqualified; the demonstrated local tool uses bounded intent routing and real filesystem metadata, not model-generated facts.

Normal app at localhost:8766 exercised with isolated installed Chrome and Chromium's file-backed fake microphone, not by replacing getUserMedia or mocking the endpoint. Fixture generated locally: `runtime/audio/response-585551213f924db7b88704623bf391ec.wav`.

Command: Inspect Command Center files. Recognized correctly; read-only allowlisted inspection returned five real files. Browser automatically ended speech, received endpoint output, started audio playback, resumed listening, and stopped on click. No page errors. First browser run: 16.0s to playback; warm run: 6.3s including the 2.5s endpointing pause (server 3.718s). Competing speech controls disabled during active conversation. Playback event is not physical acoustic measurement.

Persian fixture `response-1862c4b910b34c989a7022e628126029.wav`: intended phrase requested inspection of Command Center; transcription was incorrect. App reported unavailable rather than running a guessed tool. Playback/resume/stop worked, but Persian semantic success FAILED.

Physical browser microphone permission inspected read-only: prompt. No physical microphone recording started. Human next step: select English initially, click Start conversation, allow microphone, say Inspect Command Center files, wait for response and listening to resume, then click Stop conversation. Persian needs separate quality validation.

Read-only local inspection returns paths, sizes and modification times, not project completion claims. General reasoning remains experimental. No referenced project edits, messages, or publication performed.

Implemented: network-restricted normal launcher (loopback permitted), cached-only Whisper, persistent OmniVoice subprocess, explicit Persian/English/auto input selector, server stage timings, dated local excerpts and guarded local-model synthesis.

Cold process startup from normal launcher on 8766 succeeded. This is not a reboot/login test. App and newly launched Ollama inherit offline.sb; direct-IP and DNS outbound probes failed under the same profile, while loopback HTTP succeeded. No machine-wide network setting changed.

English prerecorded query through /api/voice-turn:
- Cold: transcription 0.960s, reasoning fallback 0.0002s, speech 14.576s, total 15.536s.
- Warm, same query/process: transcription 0.354s, reasoning fallback 0.00002s, speech 2.593s, total 2.947s.
- WAV replies: 7.92s and 7.91s of audio. Not measured browser audibility; not a successful reasoning benchmark.
- Transcript was FG-Bot SPC rather than FG Bot SBC. Hyphenated project routing subsequently fixed with a failing-then-passing regression test.

Persian generated query: auto-detection incorrectly produced Hebrew; forced Persian still misrecognized key words. Explicit language control avoids auto-language selection but does not solve pronunciation/recognition quality. Human recording and listening remain needed.

Installed qwen3:4b Q4_K_M, 2.5GB on 16GB M5: short-budget responses contained deliberation; a 1800-token isolated synthesis test took 56.03s and still produced no usable Persian final answer. Output is guarded and falls back to excerpts. This model/configuration is not accepted for production Persian reasoning. No replacement downloaded yet.

Pending: suitable reasoning-model evaluation/replacement, improved Persian speech quality, selectable output voice, user voice sample assessment, browser microphone/echo/cancellation behavioral tests, login persistence. Telegram/Instagram online actions not integrated or tested. Five Python regressions pass; JavaScript syntax checked, not end-to-end browser verified.

## 2026-11-21 physical microphone incident follow-up

The reported English inspection failure remains unconfirmed: native Chrome inspection found two existing Command Center tabs. The original had English selected and a different, generic project-question transcript with capability-unavailable output; the second had the initial empty transcript and Persian selected. Neither retained the reported inspection turn. Activity records deliberately contain no raw request or audio, so they cannot establish its recognition result. No physical microphone was activated during this investigation. Language mismatch and stale frontend remain unproven explanations for the original incident.

Added a bounded correction path, without new intent aliases or expanded file authority: unsupported requests expose clarification guidance and Edit and retry. Clicking it invokes the conversation stop handler, copies the displayed text to the command editor, and requires explicit Assess submission. Recognized inspection requests do not show the correction prompt. No transcript persistence added.

Verification: new clarification regression failed before implementation; all eight Python tests subsequently passed, and app.js/conversation.js passed Node syntax checks. Restarted the verified Command Center process via its normal launcher on 8766. In native Chrome, a hard reload was needed to expose the new frontend controls. Typed unsupported request -> visible transcript and correction button -> editable text with microphone-off status and unchanged result -> explicit corrected inspection -> read-only metadata for five files. This verifies the typed correction workflow, not physical speech recognition, active microphone-track cancellation, or audible playback. The existing stop handler is reused; active-audio interruption was not exercised in this turn.

Smallest missing evidence for the original incident: the exact WHAT I HEARD text and selected input language immediately after a failing spoken inspection turn. Do not classify the physical microphone incident as fixed without that evidence or a successful human retest. Older tabs require a hard refresh to load the correction UI.

### Physical retest evidence and bounded repair (04:21 onward)

Before any refresh, native Chrome showed English selected, microphone stopped, and the exact retained transcript `Inspect the comment center's files.` The updated Edit and retry UI was present. The voice activity record at 04:21:35 reported capability unavailable. Listener PID 51532 was `.venv/bin/python server.py`, started 04:18:44, with cwd this Command Center directory. `/api/status` identified faster-whisper small. No immutable build identifier exists; process identity, working directory, API response and rendered correction controls establish the observed runtime, not a signed build provenance claim.

Cause at the observed boundary: recognition substituted `comment` for `command`; routing then correctly failed its literal target match but gave unhelpful generic speech. Both the supplied article/curly-possessive wording and straight-apostrophe variant already routed correctly. Do not blame possessives, language selection or a stale backend for this captured turn.

Repair: full-phrase bounded `inspect [the] comment center/centre['s] files` now returns a spoken clarification, preserves the original transcript, offers `Inspect Command Center files` for review, and invokes no inspection until the user explicitly submits it. Delete, generic comment-center questions and compound send requests do not receive this suggestion. No fuzzy auto-execution, ASR model change or broader filesystem access added.

Regression for the observed substitution failed before implementation; all 11 tests then passed, with both JavaScript syntax checks passing. Normal launcher restarted the verified server. Native browser test after hard reload: exact observed text -> clarification -> Use suggested command populated editor without changing the original result -> explicit Assess -> five-file inspection. No physical microphone opened by the assistant.

Real `/api/voice-turn` tests with locally generated PCM speech and `X-Speech-Language: en`:
- Intended natural phrase fixture `response-6f768829232e439c9d8d414f564b012f.wav`: heard `Inspect the command center's files.`; five-file inspection; output `response-3ab2c7287ae146df8c401c485f8694cc.wav`; total 6.240s.
- Observed-substitution fixture `response-8e6851ad8c684d618b0716c54f42630c.wav`: heard `Inspect the comment center's files.`; clarification with no tool or sources; output `response-c9e9d2d00e94487db2a87c7c362ccbfc.wav`; total 4.644s.

These prove endpoint transcription/routing/audio generation and the real browser correction workflow, not improved physical recognition accuracy or physical speaker audibility. A fresh human retest is still required to claim hands-free physical acceptance. The captured failure now has a verified clarification path rather than the generic unavailable reply.
