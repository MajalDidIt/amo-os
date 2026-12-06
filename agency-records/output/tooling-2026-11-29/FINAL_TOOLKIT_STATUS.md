# Creation toolkit — current installation and test status

Checked 2026-11-29. Supersedes the initial inventory in `TOOLING_REGISTER.md`. Scope: this Mac and Codex, not automatic integration into ChatGPT or Amo Command Center.

## What is available

19 new Codex skill directories are verified on disk: `humanizer`, `i-have-adhd`, `grill-me`, `grilling`, `writing-for-agents`, `marketing-ideas`, `marketing-psychology`, `domain-modeling`, `karpathy-guidelines`, `code-simplification`, `ui-ux-pro-max`, `design-taste-frontend`, `archify`, `impeccable`, `ppt-master`, `diagram-design`, `last30days`, `hyperframes`, and `hyperframes-cli`. This is a selected subset of the multi-skill collections, not every upstream skill. Restart/reopen a chat if new entries do not appear; discovery in a fresh turn remains distinct from file installation.

Existing Superpowers 7.0.1 and Playwright were reused. Firecrawl authentication and a real public GitHub-page scrape passed. No second copy of those tools was installed.

| Requested product | Installed state and actual evidence | Remaining limitation |
|---|---|---|
| Perplexity | Locally patched MCP: clean rebuild, 124 ordinary tests and credential-free protocol check pass; full/production audit now zero | Still inactive pending private API-key setup and authorized live-provider test; one security-trigger regression intentionally not executed |
| Firecrawl | Connected; public documentation scrape succeeded | Broad crawling and extraction quality not benchmarked |
| Playwright | Existing tool; isolated page/button interaction passed | Real-project testing still task-specific |
| Composio | Isolated SDK 0.35.0; import and dependency checks pass | No account/session or Codex MCP connection; use only for a missing native connector |
| Superpowers | Existing 7.0.1 preserved | Default engineering workflow, not repeated alongside another framework |
| Matt Pocock | Four selected skills installed, including grilling dependency | Remaining collection deliberately not bulk-activated |
| Karpathy-inspired skills | `karpathy-guidelines` installed from user-specified source | Third-party guidance, not claimed authored by Karpathy |
| Addy Osmani Agent Skills | `code-simplification` installed; synthetic behavior checks pass | Other overlapping lifecycle skills not activated; examples need behavior review |
| AgentReach | Isolated 1.6.1 CLI; real public Example Domain read passes | Automatic browser-session import path and broad skill withheld; no cookies copied |
| Last30Days | 4.8.1 skill installed; cookie-free mock packaging test passes | Live research/provider onboarding not tested |
| Gstack | Isolated Bun 1.4.4 + production dependencies, compiled browser/design/PDF helpers, generated Codex payload and one `gstack-project` adapter; actual local browser click/export tests pass | Controlled manual runtime install; no hooks/external reviews, paid design or full autonomous-release benchmark; some optional helper builds omitted |
| Headroom | Isolated 0.45.0 core; offline synthetic compression preserves sentinel/user message | No global proxy; token savings estimated, not billed savings or broad quality proof |
| GSD | Stable Core 1.23.0 project-local installation and one `gsd-workflow` adapter; phase/state/plan/artifact checks pass | Core profile, optional agents/full autonomous execution untested; installer hook changes corrected before use; shared config unchanged |
| BMAD | v7 core-tools/method installed with uv runtime and one `bmad-project` adapter; six checks pass including real disposable-project setup/render/ticket routing | Real-project setup requires selected project and actual answers; optional modules/full builds not tested |
| UI/UX Pro Max | Skill + real search/design output pass | Sample dashboard pattern included unsuitable sales/hero advice; review relevance |
| Taste | Skill + positive/negative copy-linter checks pass | Claude-specific hook removed; full UI workflow not tested |
| Archify | Skill + doctor + generated HTML diagram pass | No full real-project architecture or visual-quality benchmark |
| Impeccable | Skill + checksum-verified engine 0.1.32 + context probe pass | No account or hooks; visual audit quality not benchmarked |
| PPT Master | Actual PPTX exported: one slide, 26 native editable shapes nested within one group, 13 text runs; ZIP integrity and reopen pass | Diagnostic fixture, not visually reviewed; native-chart replacement rejected a fixture mismatch; no authored quality gate |
| Diagram Design | Skill + shipped-example self-check/geometry pass | Not a new branded diagram or browser visual benchmark |
| OpenMontage | Isolated source + root Python requirements; dependency check and 41 pipeline contracts pass | Not a registered global skill/plugin; no full production, provider connection, or background service |
| HyperFrames | Isolated CLI 0.9.106 plus two core skills; zero npm advisories; actual H.264 640×360, 2-second/24-frame render passes | Synthetic sample only; Intel FFmpeg/FFprobe use existing Rosetta; telemetry disabled and CLI pinned in local skill adaptation |
| Humanizer | Skill installed; package validator passes | Must preserve facts; not an accuracy checker |
| I Have ADHD | Skill installed; upstream explicit-invocation setting preserved | Opt-in response format, not medical guidance |
| Marketing Skills | Two selected skills installed | Remaining 51 paths not reviewed/installed; no campaign/spending authorization |
| Faster Whisper | Isolated 1.2.1 with PyAV 16.1.0; actual offline English transcription and dependency checks pass | Proper name Amo became ammo; Persian language support confirmed but Persian accuracy untested |
| Kokoro ONNX | Isolated 0.6.1; actual 4.629-second, 24 kHz English speech generated; dependency checks pass | Published voices do not include Persian; no active voice-system integration |

## Preventing duplicate work

Global `/Users/amomajal/.codex/AGENTS.md` now includes the user's one-primary-workflow routing. Original content was retained; the pre-append backup is `AGENTS.before-tool-routing.md`. The user subsequently supplied/accepted the updated instructions. This is assistant guidance, not a mechanically enforced router.

- Ordinary lookup: native search. Extraction: Firecrawl. Recent community trends: Last30Days. AgentReach only for an access gap. Perplexity remains inactive.
- Coding: Superpowers. GSD/BMAD/Gstack are project alternatives, not extra planning layers. Matt/Addy/Karpathy provide bounded techniques.
- UI: one design lead. Impeccable only for a distinct scoped review. Playwright tests implementation.
- Relationships: Graphify discovers; choose Archify OR Diagram Design to explain. Archify unsolicited explainers disabled by on-demand policy.
- Decks: bundled Presentations by default; PPT Master when chosen or distinctly needed. One deck, not parallel competing decks.
- Video: one renderer. HyperFrames renders; OpenMontage orchestrates larger productions without globally activating vendored duplicate skills.
- Voice: Faster Whisper transcribes; Kokoro speaks supported languages. Different jobs, no automatic replacement of existing voice settings. Do not use Kokoro as Persian TTS without verified support.
- Connections: existing native connection first; Composio only for a gap. Headroom is an opt-in experiment, not traffic interception.

## Evidence and acceptance

- [Engineering report](ENGINEERING_TOOLS_REPORT.md): source revisions, selected scope, test script, withheld frameworks.
- Subsequent [Perplexity remediation](PERPLEXITY_REMEDIATION.md), [GSD setup](GSD_SETUP_REPORT.md), [BMAD setup](BMAD_SETUP_REPORT.md), and [Gstack setup](GSTACK_SETUP_REPORT.md) supersede their initial inactive/source-only entries. Three additional narrow adapters bring the installed entry count to 22. See [remaining setup summary](REMAINING_SETUP_STATUS.md).
- [Design report](DESIGN_TOOLS_REPORT.md): source revisions, adaptations, generated artifacts and known relevance limitation.
- [Research report](research/RESEARCH_TOOLS_REPORT.md): isolated runtime paths, exact dependencies, authentication/security limits, tests.
- [OpenMontage report](OPENMONTAGE_TOOLS_REPORT.md): local setup and 41 schema/stage/approval-contract checks.
- [Voice report](VOICE_TOOLS_REPORT.md): versions, model provenance, resolved PyAV incompatibility, real English synthesis/transcription and Persian limits.
- [Voice sample](kokoro-local-smoke.wav) and [editable PPTX sample](design-smoke/ppt-export/fixture.pptx).
- [Media report](MEDIA_TOOLS_REPORT.md): local renderer setup, narrow privacy/pinning adaptation, checks and output evidence.
- [Rendered video sample](media-smoke/local-smoke.mp4).

Acceptance means reviewed identity/pin, no overwrite, bounded installation, actual relevant smoke check, explicit limits, and one selected primary workflow. It does not mean every feature passed or quality improved. No numeric quality score was invented. No paid generation, publishing, credential imports, global proxy, automatic updates or persistent hooks were enabled. Installs are not sandboxes: future tool use still needs the same scope and authorization checks.

Independent final checks repeated the engineering sample, Archify doctor, editable-deck structure/reopen, Headroom offline sentinel test, both voice dependency checks, local Whisper transcription, waveform integrity, and the 17 initial installed entrypoints. The original global instructions remain a byte-preserved prefix. An independent eight-task routing review identified unsolicited Archify explainers and redundant design leads as risks; on-demand and one-lead clarifications address these at the instruction level. These are review cases, not measured future-agent behavior.

The initial blank numbered item had no name; no substitute was invented. All seven repository links supplied one by one were accepted; no links need resending.
