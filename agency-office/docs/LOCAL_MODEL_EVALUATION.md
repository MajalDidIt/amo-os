# Local assistant evaluation — 2026-11-21

## Scope and acceptance

Amo Command Center only. User wants a genuinely local model to select validated tools, read permitted evidence and answer unseen English/Persian questions with contextual follow-ups. No social actions, referenced-project edits, arbitrary shell commands, credential access or source writes. Runtime acceptance requires fresh facts and changed-fixture answers, not merely valid JSON or successful model loading.

Hardware observed: Apple M5, 16 GiB unified memory, approximately 208 GiB disk free before candidate downloads. Ollama 0.40.16. Existing model: Qwen3 4B Q4_K_M, manifest digest `359d7dd4bcdab3d86b87d73ac27966f4dbb9f5efdfcc75d34a8764a09474fae7`.

## Primary-source comparison

| Component | Primary source / license | Decision and limits |
|---|---|---|
| Qwen3.5 4B Q4_K_M | [Qwen upstream](https://github.com/QwenLM/Qwen3.5), [official weights](https://huggingface.co/Qwen/Qwen3.5-4B), Apache-2.0; [Ollama package](https://ollama.com/library/qwen3.5:4b-q4_K_M) | First new candidate: 3.3 GB package, bounded 8K runtime context. More headroom alongside speech than 9B. Quality and latency must be measured locally; not universally best. |
| Qwen3.5 9B Q4_K_M | Same upstream; [package](https://ollama.com/library/qwen3.5:9b-q4_K_M), 6.6 GB | Possible later quality candidate, but greater unified-memory pressure with concurrent speech. Not installed or benchmarked here. |
| Qwen2.5 7B | [upstream](https://github.com/QwenLM/Qwen2.5), [weights/license](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct), Apache-2.0 | Earlier 4.7 GB candidate download stopped after user requested current-generation research first. About 558 MiB partial data retained; not installed or tested. |
| Ollama / MLX | [Ollama](https://github.com/ollama/ollama), [MLX LM](https://github.com/ml-explore/mlx-lm), MIT | Keep installed Ollama API and explicit llama.cpp Q4 tag for this test. MLX is a credible Apple-Silicon alternative; no comparative speed claim without a benchmark. |
| OmniVoice | [upstream](https://github.com/k2-fsa/OmniVoice), Apache-2.0; [Persian language entry](https://github.com/k2-fsa/OmniVoice/blob/master/docs/languages.md) | Retain installed MPS output worker. Persian listed upstream; human naturalness remains unverified. Qwen3-TTS's [documented languages](https://github.com/QwenLM/Qwen3-TTS) do not include Persian, so it is not a suitable replacement for this requirement. |
| Speech recognition | [faster-whisper](https://github.com/SYSTRAN/faster-whisper), MIT; [whisper.cpp](https://github.com/ggml-org/whisper.cpp), MIT; [MLX Whisper](https://github.com/ml-explore/mlx-examples/tree/main/whisper), MIT | Keep installed faster-whisper 1.2.1/small CPU baseline for this integration. Whisper.cpp offers Metal/Core ML acceleration and MLX Whisper is Apple-native; neither newly installed nor benchmarked here. One physical English homophone failure is documented, so recognition is not declared solved. |

The Qwen GitHub URL now redirects to Qwen3.8; its release history identifies Qwen3.5 small models and official weight origin. Do not confuse newer 27B-class releases with a sensible simultaneous voice workload on 16 GiB.

## Implemented runtime

`model_runtime.py` uses two local inference passes: structured plan, then source-grounded answer. Tools are list, read, and search over a fixed catalog of selected Command Center files, previously approved project records, and top-level Markdown in this app's `knowledge/` directory. Source IDs are validated; arbitrary paths, unknown tools and symlinks are refused. Reads are bounded and reload current data. Search requires all query words somewhere in the file and returns matched lines plus surrounding context. Credential-like lines and private-key documents are withheld; this is not a comprehensive secret scanner.

Answers include model, selected tool, arguments, source paths, modification times, line excerpts, citations and timing. Source-ID validation does not prove every generated assertion true. Memory is process-local, bounded to four exchanges per session, with a 30-minute TTL. There is no write, shell, messaging or external-account tool. A legitimate agent action here means actual validated filesystem read/search, not a claim that a source was changed.

The normal app routes both typed commands and voice turns to this runtime. The voice confirmation wrapper can execute the already-approved fixed five-file inspection after a single-use, session-bound yes. No cancels it. Unrelated next reply, 120-second expiry or Stop discards it; late turns cannot recreate stopped confirmation sessions. Manual correction remains.

## Observed tests

- 31 Python regressions passed; app.js and conversation.js passed Node syntax checks.
- Hands-free browser test using synthetic audio streams, real MediaRecorder and real HTTP/STT/TTS: clarification -> `Yes, please.` -> five-file inspection; clarification -> `No thanks.` -> cancellation. Both resumed listening and stopped, with no page errors. These ran before model-driven routing integration; rerun is required for the selected final model.
- Installed Qwen3 4B: a simple constrained-JSON Persian fact test passed in 2.562 seconds. It then failed broader normal API tests: unrelated file selection, incorrect sample task count, and malformed/invalid responses. This configuration was rejected, despite the successful smoke test.
- Improved retrieval/catalog previews helped Qwen3 4B answer the synthetic sample count (17) and elliptical owner (Mira), but another follow-up bypassed fresh evidence and an app-purpose answer used only file metadata. These are not sufficient grounding acceptance.

## Current candidate status

Qwen3.5 4B Q4_K_M download in progress, not yet installed or accepted. Download uses a temporary loopback Ollama service on 11435 with cloud inference disabled; the normal inference endpoint remains 11434 and the app remains outbound-network restricted under its launcher. Stop the temporary download service once installation finishes.

Registry manifest verified at `https://registry.ollama.ai/v2/library/qwen3.5/manifests/4b-q4_K_M`:
- projector: `sha256:e56a899b1540860385465756dd308c84417410b94dbc1c380adffd20a921ca60`, 675569120 bytes;
- model: `sha256:a9d0a3e1d8c91732a3812becd31f8d4a8ff57414903f226306069f0437e2ac50`, 2648593216 bytes;
- runner: llama.cpp; format: GGUF.

Pending acceptance: complete download/hash verification; live installed-model identity; English/Persian unseen tool questions; elliptical follow-up with fresh evidence; mutate only the synthetic sample from 17 to a different number and verify the live answer changes; normal browser source display; final-model hands-free browser loop; physical microphone and pronunciation remain a distinct human acceptance gate.
