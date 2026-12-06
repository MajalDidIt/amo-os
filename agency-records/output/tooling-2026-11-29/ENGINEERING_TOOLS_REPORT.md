# Engineering toolkit installation — 2026-11-29

## Result

Three additional skills installed; existing Superpowers 7.0.1 and Matt skills preserved. Three heavyweight frameworks are downloaded, pinned, and isolated as source only, not activated or claimed runtime-ready. No global hooks, updates, account changes, pushes, global configuration rewrites, or project methodology changes were made by this work.

Installed skills become available on the next turn. Discovery and real-project quality are not proven by files on disk.

| Product | Pin | Result |
|---|---|---|
| Matt Pocock `mattpocock/skills` | `255351f0a1d3a3a1b6fcf87200c1110f5e8c5777` | Added `domain-modeling`; existing `grill-me`, `grilling`, `writing-for-agents` unchanged |
| Karpathy-inspired `multica-ai/andrej-karpathy-skills` | `2c606141936f1eeef17fa3043a72095b4765b9c2` | Added `karpathy-guidelines`; third-party guidance, not represented as Karpathy-authored |
| Addy Osmani `addyosmani/agent-skills` | `e997ac5b9a74eab332d5e9793bb38a38c8cfdd74` | Added `code-simplification`; full pack retained in staging |
| Gstack `garrytan/gstack` | `0c47bd777a6d35ff06b34ce1b07932a3856dbe76` | Isolated source; not active |
| Original GSD `gsd-build/get-shit-done` | `bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815` | Archived; README explicitly redirects to Open GSD |
| Successor GSD `open-gsd/gsd-core` | `d945501a7f1930849d84a7a3315dcc32240a390f` | Isolated source v1.23.0, default branch `next`; not active |
| BMAD `bmad-code-org/BMAD-METHOD` | `43f13e1fb9ac9b7207dcb3d4472b7df36e1c69d9` | Isolated current v7 source; not active |

## Paths and review

Installed under `/Users/amomajal/.codex/skills/`: `domain-modeling`, `karpathy-guidelines`, `code-simplification`. The built-in installer was used with exact commits, `--method download`, and process-local `SSL_CERT_FILE=/etc/ssl/cert.pem`. Existing directories were never overwritten. A redundant attempted install correctly refused existing destinations; original successful copies remained intact.

Source checkout root: `/Users/amomajal/Documents/ChatGPT/Amo os/output/tooling-2026-11-29/staged/`. Corresponding directories: `matt-engineering`, `karpathy`, `addy`, `gstack`, `gsd`, `gsd-core`, `bmad`.

Read every file in the three selected bundles before installation. Domain Modeling includes its glossary format, ADR format, and existing OpenAI metadata. The other two bundles contain only SKILL.md. There are no shipped executable scripts in these three selections. Original invocation policies/content were preserved. Recursive comparisons of all three installed directories against reviewed source passed.

Matt, Addy and BMAD MIT license text inspected. Karpathy declares MIT in skill frontmatter (no root LICENSE found in checkout). GSD API reports MIT; no comprehensive licensing assessment performed.

## Routing and omissions

- Superpowers remains the default development workflow. Choose only one main workflow for a job.
- Matt Domain Modeling is a narrow terminology/glossary/ADR specialist. Do not turn ordinary code work into a domain-modeling interview. Remaining Matt collection omitted: competing research/spec/planning/TDD/review/debugging/implementation/PR workflows; setup/hook installers; experimental in-progress workflows; unrelated productivity/migration/exercise skills. Complete upstream source remains available for later targeted selection.
- Karpathy Guidelines is lightweight minimal-change guidance, not an additional execution framework. Avoid separately repeating its planning/verification steps when Superpowers already covers them.
- Addy Code Simplification is for a requested, bounded readability refactor with unchanged behavior. Remaining 25 skills, lifecycle meta-router and plugin hooks were not activated, avoiding a second universal lifecycle and shared-reference portability gaps.
- Gstack, BMAD and GSD are explicit project-level alternatives to Superpowers, not mandatory overlays. Current isolated source is not a usable installed framework yet.

## Runtime blockers and important findings

Gstack advertises experimental Codex support. Its setup manages hooks, update configuration, compiled browser/runtime tools and other host state. Upstream documents default update checks and default outside reviews under the user's login; telemetry itself is off unless opted in. Browser flows can use real logged-in sessions. Bun is not on the inspected PATH. Its 5,254-line setup was not comprehensively reviewed or executed. Existing Playwright remains the browser testing tool. No cookies imported and no external review run.

GSD migration is unambiguous: the archived original README explicitly names `https://github.com/open-gsd/gsd-core`. The successor requires its installer for cross-runtime conversion; copying raw commands is explicitly unsupported. The 16,141-line installer registers Codex hooks and changes configuration; no reviewed no-hooks installation path was established. Node v24.22.1 meets its declared >=24 requirement. No installer, dependencies, hooks or automatic execution enabled. Selecting a stable released pin instead of default `next` and completing install-path review remain prerequisites.

BMAD v7 differs substantially from legacy v6: core-tools plus method modules are required, with project setup and module records. Entry `bmad/SKILL.md` invokes startup checks and may offer updates/setup; the main agent entry cannot safely be installed alone without its dependencies. Python 3.12.10 is present; `uv` is absent on the inspected PATH. Source and entry reviewed, not the full executable/dependency closure. No `_bmad` project initialized and no global skills/harness modified.

Addy's simplification examples are illustrative, not mechanically safe substitutions: removing an async wrapper can turn a rejected promise into a synchronous throw. The local smoke test explicitly reproduces this difference; preserve error behavior and test each actual change. No production code was rewritten.

## Validation

Run `node output/tooling-2026-11-29/engineering-smoke.mjs` from the workspace. It checks three installed skill headers, two required local references, a bounded synthetic simplification across 102 string lengths, invalid-input errors, and the async-wrapper caveat. This is a small deterministic sample, not a fresh-chat invocation benchmark or proof of performance improvement.

Framework setup syntax is checked with `node --check` for the GSD installer and `bash -n` for Gstack setup. Syntax checks do not execute the installer or prove runtime compatibility. Full framework CLI smoke tests were not run because their executable/install surfaces remain incompletely reviewed.

Acceptance for later activation: select one framework and a disposable project; review the full relevant installer/dependency closure; pin a stable version; keep hooks/updates/external reviews off unless separately chosen; verify generated files stay inside the disposable project; invoke a real read-only CLI and one small task; inspect the actual output before rollout. Never label source staging as installation completion.
