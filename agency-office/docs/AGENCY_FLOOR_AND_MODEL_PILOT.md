# Next agency pilot: floors, routing and testing

## Reuse the operating discipline, not the database

The separate Agency OS already has versioned approval, idempotent jobs,
manual financial issuance, and a learning gate that waits for sufficient
samples. Its 15 November checkpoint explicitly separates a synthetic
workflow from a real-customer pilot. The live source capabilities register
also separates a simulated provider from verified operations. Use those
patterns here but do not import customer, finance, or credential records.

The next spatial pass starts with Design, QA, and Research. The user's
[VR tour reference](https://www.youtube.com/shorts/e1jEftoLrh0) is titled
“How to build a Luxury Real Estate VR Tour With One Prompt”. The visual
direction is an interactive company walkthrough: elevator arrival, clear
entrance and view of the desks, a selectable station, and a direct way
back to the floor. No copied assets or exact camera behavior are assumed.
Design makes a real artifact, QA opens that artifact, and Research
attaches the provenance. Preserve exact links to the Owner and
keyboard/text access when WebGL is unavailable.

## Local model plan

Hardware checked 2026-12-04: Apple M5, 16 GiB unified memory. The app
currently pins `qwen3.5:4b-q4_K_M`; its drafting, handoff and independent
review are the baseline. A larger model is a candidate until it beats
the baseline on the same tests without destabilizing the Mac.

| Route | Best initial use | Boundary |
|---|---|---|
| Current 4B local model | Small typed drafts, queue guidance, offline operation | No cloud fallback; use source checks and QA |
| [Qwen3.5 9B Q4](https://ollama.com/library/qwen3.5:9b-q4_K_M), 6.6 GB package | First candidate for harder drafts, research synthesis and QA | Measure structured output, Persian text, latency, memory and tool judgment |
| [Gemma 4 12B](https://ollama.com/library/gemma4:12b), 7.7–8.0 GB | Independent local challenger for visual briefs and coding | Candidate only; local capability does not mean the Office has implemented vision |
| [gpt-oss 20B](https://ollama.com/library/gpt-oss:20b), 14 GB package | One-at-a-time reasoning test if memory allows | Tight headroom on a 16 GiB Mac; not the everyday setting |

Model package size is not total running memory. macOS, the browser,
speech models and inference context share the same memory. Start with
one model and a bounded 4K working context; only grow it after observing
memory pressure and actual latency. Don't reload an entire folder for
an assignment; give it a small verified packet. These names do not
grant tools or change the seat's authority.

For Codex-assisted design work, evaluate Luna as a fast ideation or copy
route, Terra for visual or browser checks, Sol for coding/research work,
and Astra for difficult synthesis or a final review. These are starting
roles, not scores or connected local providers. Validate them on the
same inputs before routing production tasks, and get separate approval
for any paid or external action.

### Installed upgrade and observed smoke result

Ollama downloaded and verified `qwen3.5:9b-q4_K_M` (ID
`56671c2ab938`, reported 6.6 GB on disk) on 2026-12-04.
The benchmark used only loopback, one model at a time, 4,096 context
tokens, and the same six synthetic text, QA and routing cases.

| Model | Exact checks | Median after the first request | Ollama-reported allocation on first case |
|---|---:|---:|---:|
| Qwen3.5 4B Q4 | 6/6 | 0.56 s | 3.15 GB |
| Qwen3.5 9B Q4 | 5/6 | 1.60 s | 5.61 GB |

The 9B QA follow-up explained correctly that the launch date was not in
the source, but put the reason code in the verdict field and a sentence
in the reason-code field. Adding allowed values to the two JSON fields
passed that exact case in a separate rehearsal. That is a schema-design
lesson, not evidence that 9B is generally worse or better. The live
office remains on 4B. Use 9B as an installed candidate for the longer
paired workload. Speech pronunciation, multimodal quality and concurrent
load were not tested by this benchmark.

## Tester lab pilot

The first operational pilot is a coworker-profile work order. In the
Robot Office, unlock the Owner console, open **Commission a coworker
profile**, and choose **Tester Lab audience** before submitting. Choose
either a first-time visitor unfamiliar with office shorthand, or a
Persian reader who needs an understandable next step. Standard QA is
still available and older work orders keep their original rules.

The assigned independent QA seat sees the exact rendered artifact and
the Owner's question. It records clear, friction, or inconclusive,
quotes a literal excerpt of that version's next step, and explains the
observation. An unresolved test cannot pass. A Persian “clear” verdict
requires evidence containing an Arabic-script letter; this catches an
English-only excerpt, not bad translation or lack of fluency. The
reviewer must still judge meaning. A language or clarity pass never
overrides a failed approved-name or role check. The local model can
draft a critique but cannot register a verdict itself.

After revision, the Owner can switch artifact versions to inspect the
exact wording, reviewer, result and reason. When available the receipt
compares the prior result for the same work order, lens and rubric.
This is **one synthetic review**, not independent community research,
conversion data, a worker ranking, or proof that real users will agree.

Start inside the existing QA floor before expanding the roster. A Tester
uses the same objective and artifact version the worker received, with a
specific usage constraint such as Persian reading, mobile-only operation,
or a new customer without internal knowledge. Synthetic tester personas
are useful for finding failure modes. They are not members of a real
community and cannot prove audience engagement or conversion.

Ranks should compare matched cases and independent reviews, not raw
output count. Record: execution route, input size and reported tokens,
time, whether facts and requirements passed, rework, and one useful
creative contribution supported by the result. A failed authority,
privacy or source gate excludes a result from rank. Begin with ten paired,
reviewed cases per candidate for a directional pilot; report counts and
uncertainty. A real community test requires a separate ethical sample
and permission, not an agent's prediction or synthetic score.

For Marketing, start with one Owner-selected strategy note from your own
archive. Mark its date, audience, hypothesis, approved evidence, and
what would disprove it. The team drafts two variants; QA checks claims,
and the Tester lab examines comprehension before anyone publishes.
