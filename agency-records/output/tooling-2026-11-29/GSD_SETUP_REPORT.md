# GSD Core isolated installation — 2026-11-29

## Result

**Installed and locally smoke-tested GSD Core 1.23.0**, using the official supported Codex project-local core profile. A narrow Codex entry is available as `$gsd-workflow` on the next turn. It activates for a GSD-selected project, not as a duplicate pipeline on top of Superpowers. Automatic invocation policy remains at the host default; no explicit-only metadata was added.

No shared Codex configuration, global hooks, shell profiles, credentials, account settings, services, or production project files changed. No hook, external reviewer, autonomous coding loop or model API call was executed. The full autonomous GSD lifecycle is not proven; the actual tests cover its local state/planning/artifact tooling.

## Identity and pin

The archived original `gsd-build/get-shit-done` README explicitly redirects to [open-gsd/gsd-core](https://github.com/open-gsd/gsd-core). The [official latest release](https://github.com/open-gsd/gsd-core/releases/tag/v1.23.0) was verified through GitHub's release API: `v1.23.0`, not prerelease, published 2026-11-23. Unlike the earlier default-next snapshot, this installation uses the stable tag:

- Git tag commit: `e3dcca27e73c3b50d9063192f67fc159769c9f9a`.
- npm package: `@opengsd/gsd-core@1.23.0`.
- Registry tarball: `https://registry.npmjs.org/@opengsd/gsd-core/-/gsd-core-1.23.0.tgz`.
- npm integrity: `[private identifier]+mJ1yim82tDYasOx5g==`.
- Registry tarball size: 6,255,609 bytes; unpacked size: 21,941,789 bytes.
- Node: v24.22.1.

Used `npm pack --ignore-scripts`, then inspected archive paths and extracted the release. No npm lifecycle script or dependency installation ran. The release already contains compiled CLI support; it did not require running the repository's build or prepare scripts.

## Locations

All framework content is under `/Users/amomajal/.local/share/amo-tools/gsd-core/`:

| Location | Purpose |
|---|---|
| `source-v1.23.0/` | Detached exact-tag source worktree for inspection |
| `release-1.23.0/` | Extracted official npm release |
| `test-project/.codex/` | Successfully installed project-local Codex core profile |
| `test-project/.planning/` | Disposable phase/state/plan fixture |
| `test-project/result.txt` | Bounded sample artifact |
| `state/.gsd/` | Isolated defaults via supported GSD_HOME override |
| `partial-install-01/`, `partial-install-02/`, `codex-profile/` | Incomplete custom-global attempts retained as evidence, not runtime entrypoints |

Only new global skill: `/Users/amomajal/.codex/skills/gsd-workflow/SKILL.md`. This small locally authored adapter links to the isolated runtime; it does not copy the eight GSD workflows into global discovery. It passed the built-in skill validator using the existing isolated Python environment with PyYAML. The system Python initially lacked PyYAML; no system package was installed to fix that.

The installed core profile contains eight local skills (`discuss-phase`, `execute-phase`, `help`, `new-project`, `phase`, `plan-phase`, `surface`, `update`) and generated 20 local agent role files. Updates and profile expansion are not routine entry actions. The core readiness query reports optional missing agent roles: this is not a full-profile install and not a claim that every specialist workflow is ready.

## Scoped review and observed installer behavior

Review verdict: **PASS for the bounded local install and smoke-test path after the explicit hook cleanup; REVIEW for unbounded installation/update or full autonomous execution.** Reviewed the stable installer CLI dispatch, profile selection, local/global path resolution, runtime artifact writer, staging/temp handling, GSD_HOME defaults writer, Codex config/hook registration and finalization, selected CLI command bodies, upstream Codex adapter/help, and the new narrow entry. This was not an audit of every GSD skill, optional provider, agent or transitive dependency.

Three important findings from actual execution:

1. The installer stages filtered files in OS temporary directories. Initial Node write restrictions blocked that temporary write. Scoped permission was added only for `.../T/gsd-profile-*`, after inspecting the staging implementation. Partial outputs were retained under clearly named directories, not overwritten as user content.
2. **`--global --config-dir <isolated path>` still tried to write `/Users/amomajal/.agents/skills`.** Node's filesystem permission boundary refused the write. This was an ordinary supported-install test, not a security exploit test. The supported **`--local`** path was then used inside the disposable framework workspace, and succeeded. Do not use the custom-global path as an isolation guarantee.
3. **The installer changed preseeded `hooks=false` to `hooks=true` and generated a SessionStart update-check registration.** Although one helper appeared to preserve the setting, the actual full installation did not. Before any Codex session or hook invocation, the isolated config was explicitly restored to `hooks=false` and the isolated `hooks.json` replaced with `{"hooks":{}}`. Hook script files remain inert on disk. No hook ran. A future reinstall/update must re-check this invariant before any use.

The shared `/Users/amomajal/.codex/config.toml` SHA-256 before and after is identical:
`bb2a964d7710701a0539378c6bdd93a5431de93fb52d9e4e4c6a026f92f5593b`.
No `gsd-*` entries were found under `/Users/amomajal/.agents/skills`; `/Users/amomajal/.gsd` was absent. Defaults were written under the isolated GSD_HOME, despite upstream log messages displaying the generic `~/.gsd` shorthand.

## Actual installation command

Executed from `/Users/amomajal/.local/share/amo-tools/gsd-core/test-project`:

```sh
GSD_HOME=/Users/amomajal/.local/share/amo-tools/gsd-core/state \
node --permission --allow-fs-read='*' \
  --allow-fs-write=/Users/amomajal/.local/share/amo-tools/gsd-core \
  --allow-fs-write='/var/folders/2g/p6sv_lzs52931rdn851tv_1r0000gn/T/gsd-profile-*' \
  /Users/amomajal/.local/share/amo-tools/gsd-core/release-1.23.0/bin/install.js \
  --codex --local --profile=core --no-legacy-cleanup
```

The temporary path is machine-specific evidence, not a portable recommendation. The successful command exited 0. Node filesystem permissions constrained writes; child-process execution was not permitted. This is not a network-isolation proof. The examined install path required no network calls; network access earlier was package/source retrieval only.

The successful installation was followed immediately by hook/config cleanup described above. Re-running the raw installer is not a safe substitute for preserving that final state.

## Real state/plan workflow test

Only GSD drove this disposable fixture; no second framework was run over it. Test inputs were authored locally to GSD's installed templates. This is a synthetic planning test, not a production feature build or an independent model-quality benchmark.

Executed the installed CLI with the same GSD_HOME and bounded Node write permissions:

1. `init new-project` returned the correct disposable project paths, missing-planning state and core agent readiness.
2. Created a bounded PROJECT/ROADMAP/STATE/config fixture; `commit_docs=false`, `auto_advance=false`, no git repository or services.
3. `phase add 'Local planning smoke test'` **created phase 1**, its directory, and roadmap progress entry through GSD's own code.
4. Authored one template-conformant `01-01-PLAN.md` with requirement SMOKE-01 and a local text-file task. Ran `verify plan-structure <plan>`: **valid=true; errors=[]; warnings=[]; task_count=1**.
5. `state load` returned the actual fixture state and confirmed `commit_docs=false`, `auto_advance=false` and runtime Codex.
6. Created the bounded local `result.txt` artifact and ran its exact-content assertion: passed. Ran `verify artifacts <plan>`: **all_passed=true; 1/1 artifact**.
7. `roadmap analyze` returned phase_count=1, total_plans=1, disk_status=`planned`, zero completed phases and zero summaries. This correctly distinguishes a validated plan from a completed GSD phase. No completion claim was fabricated.

Plan location:
`/Users/amomajal/.local/share/amo-tools/gsd-core/test-project/.planning/phases/01-local-planning-smoke-test/01-01-PLAN.md`.

## Use and remaining limitations

Ask Codex to use `$gsd-workflow` for a named project. The adapter loads only the chosen installed GSD workflow and runs its CLI from the actual target project's directory with isolated GSD_HOME. Superpowers remains the default for unrelated work. No shell PATH change is needed.

The local CLI and planning artifacts are proven usable. Fresh-turn skill discovery, typed agent dispatch, full autonomous implementation, external review lanes, all optional agents and production integration remain untested. The current host may require the upstream generic-agent workaround; the adapter documents this honestly and does not grant authority to run external agent processes. Real project writes still need to be within the user's selected task. No auto-update, deployment, git push or credentials are implied by installation.

Acceptance before broader adoption: select one real project; retain GSD as its sole primary process; verify workflow-specific agents and host tools; exercise an approved small change end-to-end; inspect actual test and artifact evidence; confirm hooks remain disabled and shared configuration unchanged. Upgrades require renewed inspection of the two observed installer boundary issues.
