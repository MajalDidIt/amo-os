# OpenMontage local setup

Checked 2026-11-29. Official source: https://github.com/OpenMontageInc/OpenMontage, commit `2e003e65fa99a0f329478a2c1cdcf26bc481933a`, AGPL-3.0.

Location: `/Users/amomajal/.local/share/amo-tools/openmontage`. Python dependencies are isolated in its `.venv`. This is a local source/runtime installation, not a registered Codex plugin or a running production service.

## Verified

- Read the dependency list and setup recipe before installation. Did not execute the broad `make setup` recipe, which also installs alternative rendering/voice components and copies environment configuration.
- Installed core Python dependencies separately. No account keys, `.env`, paid provider calls, Remotion installation, local voice-model installation, or project source changes were made by this setup.
- Subsequently installed the full root Python `requirements.txt` into the same isolated environment. Exact resolved versions are retained in `openmontage-installed-freeze.txt`. This does not install optional external renderers or activate any SDK account.
- Ran the two reviewed upstream contract modules with `OPENMONTAGE_ALLOW_NETWORK=0`: `tests/contracts/test_pipeline_catalog.py` and `tests/contracts/test_pipeline_manifest_categories.py`.
- Result: **41 passed in 1.14 seconds**. This validates shipped pipeline schemas, declared stage order, and resolution of declared approval gates. It does not exercise a real video production or validate all tool implementations.
- Upstream pytest socket guard remained enabled. These selected tests do not call provider APIs.

## Routing and limits

OpenMontage is for a larger staged production. HyperFrames is the selected candidate local renderer, tested separately. Do not globally copy OpenMontage's hundreds of vendored `.agents/skills` entries or install its duplicate HyperFrames skills. When an OpenMontage production is selected, read its `CODEX.md`, `AGENT_GUIDE.md`, `PROJECT_CONTEXT.md`, the selected manifest, and stage-specific instructions; retain approvals and budget gates. Its repository-local instructions do not become global instructions for unrelated videos.

The Python dependency installation is not proof that every optional tool, provider, render engine, dashboard or production pipeline works. No background server started. No full-pipeline output or quality benchmark is claimed. AGPL suitability must be assessed before distributing or hosting a modified derivative; this setup is not a licensing opinion.
