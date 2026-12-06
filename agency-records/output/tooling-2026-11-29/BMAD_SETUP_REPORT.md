# BMAD local setup and functional verification

Date: 2026-11-29. Outcome: BMAD v7 core-tools and method are installed with a working isolated runtime and one namespaced Codex entry, `bmad-project`. Disposable-project setup, workflow rendering, knowledge discovery, and ticket CLI tests passed. Superpowers remains the ordinary engineering default.

## Pins and locations

- Official source: `bmad-code-org/BMAD-METHOD`, commit `43f13e1fb9ac9b7207dcb3d4472b7df36e1c69d9`. Both official module records report version `7.0.0`.
- Complete payload: `/Users/amomajal/.codex/tools/bmad/skills`. Contains 26 directories: 24 executable/prompt skills plus the core-tools and method module records. Installed from the pinned `skills/core-tools/*` and `skills/method/*` subdirectories using Codex's official `install-skill-from-github.py` helper, with certificate verification enabled. No source files were changed.
- Isolated uv installation: `/Users/amomajal/.codex/tools/bmad/runtime/bin/uv`, version `0.9.18`, installed from its PyPI wheel in a dedicated Python venv. No shell profile or global PATH change.
- Runtime pins: Jinja2 `3.1.6`, PyYAML `6.0.3`, MarkupSafe `3.0.4`. These satisfy the official scripts' declared PEP 723 dependencies. Cache: `/Users/amomajal/.codex/tools/bmad/cache`. Automatic Python downloads disabled; available Python 3.12 is used.
- Discoverable adapter: `/Users/amomajal/.codex/skills/bmad-project/SKILL.md`.
- Launcher: `/Users/amomajal/.codex/skills/bmad-project/scripts/run-bmad.sh`. Calls real uv with `--no-project` and fixed dependencies, avoiding the user's project environment. It substitutes the runtime prefix only; official scripts and workflow gates stay intact.
- Disposable test root: `/Users/amomajal/Documents/ChatGPT/Amo os/output/tooling-2026-11-29/bmad-smoke`.

## Installation and test evidence

Installation used the existing pinned source snapshot to inspect official README, module records, setup entry/reference, setup implementation and mutation dispatch, workflow renderer, runtime dependency declarations, and ticket CLI. Complete core-tools + method payloads were installed; optional Founder, Creative, Toolsmith, TEA, BMad Loop, and GDS modules were not added.

Commands use `sh /Users/amomajal/.codex/skills/bmad-project/scripts/run-bmad.sh <script.py> <args>`:

1. Official `bmad/scripts/setup.py --list-config-questions` emitted exactly the design-system path and repository-topology questions. Test fixture uses empty design-system and `monorepo`; these are synthetic test answers, not answers for Amo OS or future projects.
2. Official setup against the disposable root created `_bmad/config.toml`, shared runtime scripts, method ticket scripts, custom directories and `_bmad-output`. Result: `current=true`, no pending questions, no unmet requirements, no missing module records, no duplicate skills, no problems.
3. Setup rerun passed idempotence: `changed=false`, `current=true`. It did not recreate or overwrite working content.
4. Official startup check with `--no-network`: no local issues, no update checks. `first_run=true` is expected because no onboarding preference was silently recorded.
5. Official knowledge digest: **2 modules, 24 skills, 33 topics, 36 templates**. The full digest is preserved in evidence, not a truncated search summary.
6. Official project `render_skill.py --skill .../bmad-build --require-version 2` generated an immutable build workflow snapshot with resolved references. No HALT; step-01 path exists under the disposable `_bmad/render` tree. This is a real workflow-render test, not an assertion that a feature was implemented.
7. Official project `tickets.py next` read a synthetic draft backlog story and placed it in `ready_to_refine`, with no `ready_to_start` or in-progress work. This exercises real YAML parsing, merged project configuration and ticket routing.
8. Codex skill-creator `quick_validate.py` passed for the new adapter. Initial system-Python invocation lacked PyYAML; rerunning through the isolated runtime passed. No global Python package was installed to fix it.

Reproduce all six consolidated checks:

```sh
python3 '/Users/amomajal/Documents/ChatGPT/Amo os/output/tooling-2026-11-29/bmad-smoke/verify_install.py'
```

Proof: `bmad-smoke/verification.json` contains each command's return status and complete stdout/stderr. The test script asserts setup idempotence, dependency completeness, offline startup, digest contents, workflow rendering, ticket classification, and adapter validity. The synthetic answer file remains clearly labeled as fixture evidence.

## Safety and routing boundaries

Only the single `bmad-project` adapter is globally discoverable. The 26 upstream payload folders are outside Codex's global skills directory, so broad descriptions such as bmad-build's general implementation trigger do not compete with Superpowers on ordinary tasks. Once BMAD is selected, the adapter supplies the complete payload root explicitly for discovery. Automatic discovery policy was not globally disabled or changed.

No global AGENTS.md, Codex configuration, `.bmad` user configuration, hooks, git hooks, background processes, auto-update service, credentials, provider login, remote tracker, repository context policy, or real-project `_bmad` directory was changed. Official setup reports the external payload's scope as `global` because it resides outside the disposable project; that is BMAD's path classification, not installation of all 26 entries into the host skill catalog.

The adapter defaults startup checks to `--no-network` and requires deliberate repinning for updates. It does not run `npx skills update -g`. Real-project setup retains upstream questions and scope/confirmation gates; it cannot reuse synthetic answers without the user's selection. The official next-step suggestion to run `bmad-project-context` was not executed because changing real project policy was outside this setup.

Scoped source review identified meaningful capabilities requiring these boundaries: setup can replace managed `_bmad` runtime trees, remove explicitly selected retired/duplicate skills, migrate older projects, and offer global configuration or module updates. Those branches were inspected as potential mutations but not executed. Only fresh disposable setup and read/render checks ran. Source content and generated workflow prompts were treated as evidence for the installation test, not permission to activate the build workflow, spawn agents, change global settings, or follow marketing links.

This was not an exhaustive security audit of every specialist skill and optional command. No blanket security PASS or exploit validation is claimed. The reviewed/setup path passed the functional checks above; autonomous builds, migrations, provider integrations, and specialist output quality remain task-specific and untested.

## How to use

On the next turn, request `$bmad-project` for a chosen project, for example: “Use BMAD to plan this project” or “Set up BMAD in this disposable project.” The adapter reads the official entry and uses the installed runtime. Existing projects need explicit project selection and real setup answers. Ordinary code tasks continue using the established workflow instead of layering BMAD on top.
