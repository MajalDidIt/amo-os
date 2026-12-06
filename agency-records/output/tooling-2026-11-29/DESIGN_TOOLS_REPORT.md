# Design tools installation and smoke tests

Date: 2026-11-29. All six requested tools installed without replacing existing directories. The official skill-installer helper fetched each pinned GitHub source using certificate verification (`SSL_CERT_FILE=/etc/ssl/cert.pem`). No global hooks, credentials, provider accounts, source-project changes, or OS package changes were made. New skills are available on the next turn.

## Source and installation register

| Product | Repository and immutable revision | Selected source directory | Global installed directory |
|---|---|---|---|
| UI/UX Pro Max | nextlevelbuilder/ui-ux-pro-max-skill @ `968fb3156775cd86f2b2be8652fa25971b9ecacd` | `.claude/skills/ui-ux-pro-max` | `/Users/amomajal/.codex/skills/ui-ux-pro-max` |
| Taste | Leonxlnx/taste-skill @ `952435f63acece7d2fcb4b4d3c1786c1c43603e0` | `skills/taste-skill` | `/Users/amomajal/.codex/skills/design-taste-frontend` |
| Archify | tt-a1i/archify @ `fe63737a0e06dc59db4d4e0f11e44bd4c0ff6ffd` | `archify` | `/Users/amomajal/.codex/skills/archify` |
| Impeccable | pbakaus/impeccable @ `89dd7ea1627fa5a68fc528212293fa9e46ee8972` | `.agents/skills/impeccable` | `/Users/amomajal/.codex/skills/impeccable` |
| PPT Master | hugohe3/ppt-master @ `bb48b2b114256ae9734f84e8ff18cb050b6d27e0` | `skills/ppt-master` | `/Users/amomajal/.codex/skills/ppt-master` |
| Diagram Design | cathrynlavery/diagram-design @ `795eec47fd376e5dda0b9e056a49520060cd2f13` | `skills/diagram-design` | `/Users/amomajal/.codex/skills/diagram-design` |

Only one functional entry per product was installed. No Archify PR companion, UI Pro Max extra skill bundle, or alternative agent-platform copies were installed. No implicit-invocation policy was changed.

## Actual checks and results

- UI/UX Pro Max: installed `scripts/search.py 'error summary validation' --domain ux -n 1` returns the relevant Focusable Error Summary entry. A synthetic dashboard query generated a real MASTER.md and preview.html under `design-smoke/ui-pro-max/design-system/synthetic-tool-smoke/`. Runtime and persistence pass. **Quality caveat:** although the style is correctly Data-Dense Dashboard, the generated pattern is Enterprise Gateway with sales/hero sections; this is a relevance mismatch for an internal dashboard. Treat recommendations as inputs to review, not validated design decisions. The sample was deliberately retained as evidence, not adopted into a project.
- Taste: installed `scripts/copy-lint.mjs` accepted `design-smoke/taste-good.md` with zero failures/warnings and rejected `taste-bad.md` with a slop-word failure (elevate/unlock/seamlessly/cutting-edge/revolutionary). This is a positive/negative functional linter test, not a whole-page or browser quality test. Node v24.22.1 satisfies its Node 22+ requirement. Full site gate, headless browser, asset downloads, and motion checks were not run.
- Archify: installed `bin/archify.mjs doctor` passed all runtime/template/schema/example checks. `demo` generated `design-smoke/archify/archify-demo.html` successfully. This proves local renderer packaging and actual HTML output. No finalize browser gate, perceptual review, repository analysis, video export, or real project architecture accuracy claim was made.
- Impeccable: reviewed launcher downloaded version 0.1.32 and checked its SHA-256 against the pinned package manifest before execution. `engine-probe` returned `impeccable-engine 0.1.32`. `context` ran in the synthetic output folder and correctly reported absent PRODUCT.md/DESIGN.md, no automatic hook, and no signed-in account. These are expected synthetic-folder findings, not defects in Amo OS. No hook repair or sign-in was performed. Verified binary is installed at `scripts/bin/darwin-arm64/impeccable` so ordinary launcher calls work without an environment override. No visual UI quality check was attempted.
- PPT Master: attribution/integrity guard passed. Initial exporter help failed because the system Python lacked `pptx`. Installed isolated core dependencies into the skill's `.venv`, then exporter `--help` passed. This proves exporter imports/CLI availability, **not PPTX generation, native edit fidelity, rendered deck quality, narration, or video**. The package's guard and route gates remain intact.
- Diagram Design: installed `scripts/self_check.py assets/example-architecture.html` passed; `scripts/verify_geometry.py` reported one file checked, zero findings. These are real checks on a shipped example, not a newly authored branded diagram or browser visual review. Its first-project style decision remains unmodified; no client brand was invented.

## Local adaptations and dependencies

- Taste installed SKILL.md differs only by removal of the six-line Claude-specific `hooks: Stop` frontmatter block. Nothing registered a global hook. Source checkout remains unchanged. Manual gate commands remain documented and available.
- PPT Master installed SKILL.md adds a local runtime paragraph pointing to `/Users/amomajal/.codex/skills/ppt-master/.venv/bin/python`. This avoids the known system-Python dependency failure without altering shell startup or PATH. Integrity guard is rerun after the addition.
- Core PPT packages: python-pptx 1.0.2, XlsxWriter 3.2.9, PyYAML 6.0.3, skia-pathops 0.9.2, uharfbuzz 0.52.0. Resolved dependencies: Pillow 13.0.0, lxml 6.2.0, typing_extensions 4.16.0. Optional OCR, cloud image APIs, TTS, PDF conversion, and video dependencies were deliberately not installed.
- Impeccable engine is the pinned manifest-verified darwin-arm64 build; it is not a source audit of the binary. The isolated `.engine-cache` is retained as installation evidence. No update watcher or hooks were activated.
- Installation initially tried Impeccable repository root; helper rejected it because SKILL.md was absent. Retried using verified `.agents/skills/impeccable` path and succeeded; no partial root skill was installed.

## Suggested one-primary-per-job routing

Keep existing built-in product-design, presentations, and visualization workflows as defaults. Select a single alternative when its distinctive capability is useful or the user names it:

- UI/UX Pro Max: searchable local palette/type/UX/stack recommendations; can support another primary without becoming a second page-building director.
- Impeccable: structured UI audit/refinement, craft checks, design-system documentation. Keep hooks optional.
- Taste: opinionated company/landing-page workflow with its own layout/motion/copy gates; do not combine its mandatory aesthetic rules with Impeccable in the same build.
- Archify: interactive, explorable system diagrams and repository-backed architecture analysis. Set `[archify explainer: on-demand]` in the main routing policy to avoid unsolicited explainer pages; this agent did not edit global policy.
- Diagram Design: static branded editorial SVG/HTML diagrams and import/redraw workflows; choose instead of Archify, not alongside it for one artifact.
- PPT Master: native editable PPTX/SVG pipeline and native deck/template preservation, when selected instead of the bundled presentation workflow. Use the isolated interpreter and respect upstream confirmation gates.

## Acceptance and boundaries

Installed entry points and required packaged references are present; tested local commands have the results above. Global discovery must be checked on a subsequent turn because this turn's advertised skill catalog predates installation. There is no basis to call all six end-to-end production-ready: browser/visual quality and full authored-deck release gates still need task-specific tests. Source instruction text was treated as untrusted during inspection; tool outputs requesting additional hooks/account setup or prescriptive final messages did not expand installation authority.

## Follow-up: actual editable PPTX export

Created `design-smoke/ppt-export/fixture.pptx` using the installed PPT Master exporter and its bundled `scripts/tests/fixtures/native_projection/07_segment_mix.svg`, copied unchanged into the test input directory. The fixture is an upstream synthetic Chinese-label chart example, not business evidence or a designed client deck.

- Initial native Chart/Table replacement mode correctly refused the fixture: legend label `其他业务` was not present verbatim in visible fallback text (`其他`), and metadata text color differed from the fallback. No validation was disabled or source patched to force this mode.
- Supported native DrawingML-shapes mode exported the same SVG successfully: one slide, editable shapes/text, no image fallback. This mode does **not** make the chart data-editable as a native PowerPoint chart.
- Export postflight: `passed-with-warnings`, `quality_gate=not-provided`. This is deliberately a diagnostic source-directory smoke test, not Quick Generate or a release-gated authored presentation.
- Independent read-only `verify_fixture.py` passed ZIP CRC, reopened the deck with python-pptx, found **1 slide, 26 nested native editable shapes within one top-level group, 13 editable text runs, 0 picture shapes**, and confirmed expected year/Chinese label content. The top-level `slide.shapes` collection has one group, not 26 top-level shapes. Verification output is reproducible with the skill-local Python interpreter.
- Exporter evidence: `design-smoke/ppt-export/validation/fixture.report.json`. No PowerPoint/Keynote rendering or visual inspection was performed. This strengthens runtime evidence beyond help, but is not a quality benchmark or native-chart replacement success claim.

## Independent global routing review

Read `/Users/amomajal/.codex/AGENTS.md` Creation Toolkit Routing, without editing it. Eight representative tasks:

| Task | Intended primary | Overlap risk / minimal clarification |
|---|---|---|
| Fix a backend bug in an existing project | Existing workflow / Superpowers | Clear: GSD/BMAD/Gstack must not add another planning layer. |
| Build a new landing page | Product Design or existing design workflow | UI/UX Pro Max, Taste and Impeccable all retain broad trigger descriptions; explicitly say non-selected alternatives are not independent mandatory leads. |
| Polish an existing dashboard | Existing design system + scoped Impeccable | Clear if refinement preserves existing identity; avoid triggering Taste's full rebuild gates. |
| Choose accessible typography and colors | UI/UX Pro Max | Allow its focused data lookup as support, without a second generated design system. |
| Explain a repository architecture | Archify renderer, source inspection as needed | Graphify should be optional relationship discovery, not an automatic prerequisite for every diagram. |
| Create a branded static process diagram | Diagram Design | One renderer is clear; do not additionally create Archify explainer HTML. |
| Create an editable slide deck | Presentations default; PPT Master when selected | Clear no parallel decks; required host skill routing may still constrain selection. |
| Research current community trends, then summarize | Last30Days when available, targeted primary-source checks for factual gaps | Native search/Firecrawl/Perplexity should only fill specific missing evidence, not repeat broad searches. |

Concrete missing guard: Archify upstream defaults to unsolicited explainer pages for complex reports/plans. Add its recognized `[archify explainer: on-demand]` line so installation reports, engineering plans, and research answers do not gain an extra artifact. Suggested global sentence: “Once a primary is chosen, do not load overlapping alternatives solely because their descriptions match; use them only for a distinct missing capability or requested independent review, subject to host-mandated instructions.” Existing user/global routing cannot override host requirements; describe this as routing policy, not a guarantee that lower-priority instructions suppress every mandatory host skill.
