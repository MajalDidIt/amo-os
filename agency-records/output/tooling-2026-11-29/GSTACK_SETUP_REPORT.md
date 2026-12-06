# Gstack controlled local setup — 2026-11-29

## Installed

- Official source `garrytan/gstack` revision `0c47bd777a6d35ff06b34ce1b07932a3856dbe76`, version 1.104.5, cloned from the previously verified local snapshot to `/Users/amomajal/.local/share/amo-tools/gstack`.
- Official Bun macOS ARM64 package `@oven/bun-darwin-aarch64@1.4.4`, isolated under `/Users/amomajal/.local/share/amo-tools/bun-runtime`; installed with npm scripts disabled. Registry integrity: `sha512-zW/hxwc8sJAILGwB5eTC4i48ouGXf0V4lrxmEOk3JIE6JkYVW1TZh1E2pIempqsezgW1sckTIIDudFON8bJ2Mw==`. Bun version command passed. [Official installation documentation](https://bun.sh/docs/installation) documents npm/direct binary installation; no shell-profile or OS-package changes made.
- Gstack production dependencies installed from the retained Bun lock using `bun --no-env-file --config=/dev/null install --production --frozen-lockfile --ignore-scripts`. 146 packages installed. Post-install scripts were not enabled.
- Official generator produced Codex-specific workflows with `--host codex --install-root /Users/amomajal/.local/share/amo-tools/gstack`. Payload stays in its isolated `.agents/skills` tree, outside global discovery.
- Compiled the actual `browse`, `design` and `make-pdf` CLI entrypoints using Bun with both `--no-compile-autoload-dotenv` and `--no-compile-autoload-bunfig`. They live at `browse/dist/browse`, `design/dist/design`, and `make-pdf/dist/pdf` in the installation.
- Registered one local Codex integration at `/Users/amomajal/.codex/skills/gstack-project/SKILL.md`, which passes the skill validator. No competing bare review/QA/ship commands were registered globally. Discovery in a fresh turn remains to be confirmed.

This is a controlled source/runtime installation, not execution of the broad upstream setup script. The setup's global migrations, automatic hooks, extra platform renders, browser/font installers and host registration are intentionally not run. The `find-browse` and `gstack-global-discover` native helpers were subsequently compiled successfully, without invoking global discovery. Optional diagram-render build and the Windows server bundle were not built. The tested Mac browser and HTML export paths do not need them; do not claim every upstream feature is provisioned.

## Privacy and routing

`/Users/amomajal/.local/share/amo-tools/gstack-state/config.yaml` explicitly disables telemetry, automatic upgrades/update checks, outside-model reviews, proactive routing, artifact sync/removals, remote pairing, shadow predictions, hooks and automatic Impeccable handoffs. This is isolated configuration, not a modification of existing user Gstack or Codex settings.

`sh /Users/amomajal/.local/share/amo-tools/gstack/run-local.sh browse|pdf|design ...` supplies the pinned runtime path, isolated state and existing system Chrome. No logged-in profile or cookies were imported. No API keys, cloud generation, external reviews, deployment or publishing were used. Compiling design does not authorize or prove paid image generation.

The local adapter deliberately skips generic startup/onboarding helpers that may propose changing these settings. It reads task-specific generated workflow instructions only after Gstack is selected. This preserves one main workflow: existing project choice first, Superpowers by default, Gstack as a selected alternative. Ordinary browser tests still use the existing Playwright tool unless the Gstack workflow is selected; do not duplicate a check across both without a distinct verification reason.

## Actual tests

1. Bun version: 1.4.4.
2. Three native CLI compilations succeeded. Browse help returned successfully; design/PDF printed command documentation, but `--help` is not a supported success command for those two, so their help output alone is not a runtime pass.
3. Local browser test served only synthetic `gstack-smoke/index.html` on `127.0.0.1:47831`. With an explicit project-local `BROWSE_STATE_FILE`, the compiled browser started a separate Chrome context, navigated with HTTP 200, clicked `#check`, and returned `Local workflow testRun testPassed`. The test browser daemon then stopped successfully. No existing tab/session touched.
4. The compiled make-pdf CLI rendered `gstack-smoke/sample.md` into a self-contained `sample.html` with `--to html --strict`, exit 0. This verifies markdown-to-HTML export, not a PDF print or complex diagram output.
5. `bun audit --production`: **No vulnerabilities found, 170 packages checked**. This is current registry advisory matching, not an exhaustive security certification.
6. Narrow adapter `quick_validate.py`: passed. Independent forward-use evidence is in `GSTACK_FORWARD_TEST.md`.
7. Independent forward-use passed with a separate browser state. Its review found the upstream Aside fallback and implicit end-of-task learning/sync helpers; the wrapper now sets `GSTACK_SKIP_ASIDE=1`, and the adapter explicitly skips Aside probes plus skill-end/global-learning writes. Main stopped the synthetic HTTP fixture server after both browser sessions had stopped. No test server remains intentionally running.

## Limits and acceptance

Source instructions, relevant setup/build/generator paths, runtime state resolution and selected CLI configuration were inspected for installation scope. The entire very large workflow library and transitive binaries have not received a comprehensive security review. No vulnerability-triggering tests were run. No whole autonomous release, paid provider, login import, Windows target, full test suite or design-quality benchmark is claimed.

Useful installed paths and actual browser/export results replace the earlier source-only status. Keep runtime directories in place. Future selected workflows may have extra prerequisites; review the selected workflow before execution, and keep account/public/spending approvals separate.
