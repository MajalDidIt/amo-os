# Optional local voice tools — 2026-11-29

## Outcome

Installed **faster-whisper 1.2.1** and **kokoro-onnx 0.6.1** in separate Python 3.12.10 environments. Both passed dependency checks and real local CPU inference. They are optional libraries, not replacements for the active voice system. No microphone was accessed, no voice service restarted, no credentials supplied, no cloud inference used, and no Codex skills/hooks/configuration added.

The supplied AGENTS instructions were followed; no workspace-root AGENTS.md exists on disk. A historical memory note described the existing bilingual voice installation; this work did not assume that old runtime description is current or modify it.

## Installed locations and pins

| Capability | Location | Package/runtime pins |
|---|---|---|
| Speech to text | `/Users/amomajal/.local/share/amo-tools/faster-whisper/venv` | faster-whisper 1.2.1, CTranslate2 4.9.1, PyAV **16.1.0**, ONNX Runtime 1.32.0 |
| Text to speech | `/Users/amomajal/.local/share/amo-tools/kokoro-onnx/venv` | kokoro-onnx 0.6.1, soundfile 0.13.1, espeakng-loader 0.2.4, phonemizer 3.6.0, ONNX Runtime 1.32.0 |

Full resolved versions are recorded beside this report in `faster-whisper-requirements.lock` and `kokoro-onnx-requirements.lock`. These are version locks, not hash-locked wheel archives. Installation used PyPI binary wheels only (`--only-binary=:all:`), not arbitrary source install scripts. Both `python -m pip check` calls returned `No broken requirements found` after the final pins. Current disk use is approximately 233 MiB for the STT environment and 289 MiB for TTS including its models, excluding shared pip caches and source checkouts.

Reviewed official source checkouts, retained under `output/tooling-2026-11-29/staged/`:

- [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper), commit `6cb639e70786aea42b9233006ae60eaf07190bdb`.
- [thewh1teagle/kokoro-onnx](https://github.com/thewh1teagle/kokoro-onnx), commit `3596b26764286a7de9d90c363e988d50578918e5`.

Source pins document inspected upstream snapshots; installed distributions are the pinned PyPI releases, not claims of byte-identical current-main checkouts. Review covered package metadata, dependencies, model loading, tokenization, audio decoding, network/download entry points and the chosen examples; not a comprehensive security audit of all transitive binary dependencies.

## Model provenance and reuse

Whisper reused the existing multilingual base model with no new STT model download:

`/Users/amomajal/.cache/huggingface/hub/models--Systran--faster-whisper-base/snapshots/ebe41f70d5b6dfa9166e2c581c45c9c0cfc57b66`

The cached model.bin is 145,217,532 bytes. The existing small model was left untouched. STT runs used the explicit local snapshot path, `local_files_only=True`, and the final transcription used `HF_HUB_OFFLINE=1`.

Kokoro uses official [model-files-v1.0 release assets](https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0), downloaded after announcing approximately 121 MB total. Saved under `/Users/amomajal/.local/share/amo-tools/kokoro-onnx/models/`:

| File | Bytes | Observed SHA-256 |
|---|---:|---|
| kokoro-v1.0.int8.onnx | 92,361,271 | `6e742170d309016e5891a994e1ce1559c702a2ccd0075e67ef7157974f6406cb` |
| voices-v1.0.bin | 28,214,398 | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` |

These hashes identify downloaded files; GitHub's API supplied no asset digest for this release, so they are not independently verified publisher signatures. Chose smaller int8 v1.0 assets for bounded CPU testing rather than larger models. Kokoro's README identifies its code as MIT and model as Apache-2.0.

## Actual tests and artifacts

1. Kokoro generated the English sentence “Hello Amo. This is a local speech test. No cloud service is being used.” with `af_heart`, `en-us`, speed 1.0, CPU. Output: **111,104 samples, 24,000 Hz, 4.629 seconds**, finite/non-silent audio; peak amplitude 0.481. First test elapsed 6.464 seconds including initialization.
2. Whisper base, CPU int8, beam size 5 transcribed the generated WAV as: **“Hello, ammo. This is a local speech test. No cloud service is being used.”** Required sentence phrases matched. The proper name was imperfect, so this is not a verbatim accuracy pass. Measured script elapsed 23.634 seconds including startup/model loading; not a steady-state speed benchmark.
3. `fa` is present in the loaded multilingual Whisper model's supported language list. No Persian audio-quality test was run.
4. Both final package dependency checks passed.

Artifacts, all under `/Users/amomajal/Documents/ChatGPT/Amo os/output/tooling-2026-11-29/`:

- `kokoro-local-smoke.wav` — playable local generated speech.
- `voice-tts-result.json` and `voice-stt-result.json` — measured results.
- `voice-smoke.py` — reproducible local-only test, `tts` then `stt` using the respective environment's Python.
- Two requirements lock files noted above.

The installed libraries can be invoked explicitly via each environment's `bin/python`. They do not install a voice assistant UI or persistent server. No automated start-up integration was created.

## Dependency failure found and resolved

Initial resolution selected PyAV 19.0.2 because faster-whisper 1.2.1 declares `av>=11` without an upper bound. Real transcription failed with `TypeError: open() got an unexpected keyword argument 'metadata_errors'`. The installed release calls that removed argument; the inspected upstream main has an explicit version guard for PyAV 19, confirming the incompatibility. Pinned PyAV to **16.1.0 in only the newly created STT environment** and reran the same test successfully. The failed version was replaced only in that new environment; it can be reinstalled from PyPI if needed. Keep the recorded lock rather than blindly upgrading this dependency.

## Persian and routing boundaries

Whisper multilingual models support Persian (`fa`); English-only `.en` models do not provide the same multilingual capability. Supported language presence is not an accuracy guarantee. A representative Persian recording, manual reference transcript, and error measurement are required before using this as an approved Persian recognition pipeline.

Kokoro's [official model voice list](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md) lists American/British English, Japanese, Mandarin, Spanish, French, Hindi, Italian and Brazilian Portuguese; **Persian is not listed**. An espeak language option does not establish trained Kokoro Persian voice support. Do not route Persian TTS to this installation.

One tool per capability: optional local transcription → this faster-whisper environment; optional supported-language synthesis → this Kokoro environment. Do not run duplicate transcribers/TTS engines for ordinary jobs or replace the established voice system without a separate integration decision. No claim is made about microphone quality, production latency, naturalness judged by human listening, Persian TTS, or integration readiness.

Acceptance before integration: use representative English/Persian recordings with consent; measure transcript errors separately per language; listen to Kokoro outputs; verify the application's fallback/error handling; prove no unintended network access in the integrated path; approve any active-system configuration change separately.
