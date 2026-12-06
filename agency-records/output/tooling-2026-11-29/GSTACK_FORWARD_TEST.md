# Gstack independent forward test

## Charter

User scenario: use Gstack to check a simple local page without another browser tool or a logged-in profile.

Target: `http://127.0.0.1:47831/`. Expected: initial visible result `Ready`; clicking the observed `Run test` button changes it to `Passed`. Inspect console and capture screenshot. No product edits, external targets, paid APIs, cookie imports, hooks, or shared workflow changes. Stop only this test's browser; preserve the parent-owned HTTP server.

Isolation: own `output/tooling-2026-11-29/gstack-forward/.gstack/browse.json` state file, Gstack's installed wrapper and headless driver, with `GSTACK_SKIP_ASIDE=1`. Adapter startup/telemetry exclusions take priority over generated upstream preambles. The one-off browse workflow applies, not a broad QA audit.

## Result: DONE_WITH_CONCERNS

The actual Gstack browser passed the button-flow check on 2026-11-29. No alternative browser-control tool was used. The HTTP fixture server was left running for its owner.

| Probe | Observed result |
|---|---|
| `browse goto http://127.0.0.1:47831/` | Fresh server started; HTTP 200; own session opened tab 2 |
| `browse snapshot -D` | Heading `Local workflow test`, button `Run test` at `@e3`, result `Ready` |
| `browse click @e3` then `snapshot -D` | Diff changed only result paragraph from `Ready` to `Passed` |
| `browse console --errors` | One resource error: `Failed to load resource: the server responded with a status of 404 (File not found)` |
| Read-only browser resource timings | `[{"name":"http://127.0.0.1:47831/favicon.ico","status":404}]`; missing favicon, not a button-flow failure |
| `browse network` | Target document GET 200; no external page request recorded |
| `browse screenshot .../gstack-forward/result.png` | Screenshot saved and visually inspected: heading, button and `Passed` visible |
| `browse stop` with same isolated state path | `Server stopped`; own browse.json state file subsequently absent |

Screenshot: [result.png](gstack-forward/result.png).

Every invocation used the absolute installed wrapper `/Users/amomajal/.local/share/amo-tools/gstack/run-local.sh`, `BROWSE_STATE_FILE=/Users/amomajal/Documents/ChatGPT/Amo os/output/tooling-2026-11-29/gstack-forward/.gstack/browse.json`, and `GSTACK_SKIP_ASIDE=1`. The wrapper supplies the installed Bun path, isolated Gstack state roots, Chrome executable, automatic-upgrade-off and `DO_NOT_TRACK=1`. No cookie/profile import, saved-session load, authentication handoff, upstream skill-start/end, telemetry helper, external model, setup/upgrade, or hooks were invoked. The browser uses Chrome's executable through Gstack, not Chrome's signed-in user profile. This is execution evidence, not a network-packet audit of the browser process.

## Adapter review and usable paths

Read the full adapter and generated `gstack-browse/SKILL.md`; the one-off browse workflow is the appropriate scope for this scenario. The generated `gstack-qa-only` workflow is available but unnecessary for a single deterministic button check. The adapter's absolute generated-workflow path and wrapper work in this installation. Do not mistake generated references to `~/.codex/skills/gstack` for a second required installation.

The global skill inventory search found only `gstack-project/SKILL.md` in the Gstack/review/QA name family. The adapter explicitly keeps Superpowers as the default, honors existing project selection, and does not layer Gstack on GSD/BMAD/Superpowers or duplicate browser verification. That policy was usable in this explicit Gstack scenario. This test did not verify behavior of every other workflow or all host discovery mechanisms.

### Wording concerns for the adapter owner

1. Generated browse and QA browser setup prefer Aside, the user's signed-in browser, and ask for an automatic readiness probe. The adapter instead directs Gstack's own browser, but does not explicitly name the conflict or set `GSTACK_SKIP_ASIDE=1`. This test safely supplied that flag and skipped Aside entirely because the scenario forbade another browser/profile. Recommend adding an explicit prohibition on Aside probes and signed-in profile use unless separately requested, plus the skip flag in the local boundary. No adapter/framework changes were made by this test agent.
2. Generated preambles include automatic skill-end telemetry/artifact sync and operational-learnings logging as well as skill-start. The adapter forbids telemetry/sync and automatic skill-start, so these were skipped. Explicitly listing skill-end and automatic learning/global writes as skipped would reduce interpretive ambiguity. These are source-instruction conflicts, not observed unauthorized execution.

## Limits and acceptance

Accepted: local isolated Gstack navigation, observed-element click, visible before/after evidence, screenshot inspection, console inspection, own-browser cleanup, and no second browser workflow. Concern: harmless fixture favicon404 and the instruction-boundary clarifications above. Not proven: authenticated browsing, external sites, release/shipping workflows, paid services, comprehensive QA, or production readiness. No shared files or underlying framework were edited. Durable finding retained in this report only: generated browser guidance defaults to Aside and needs the local isolation override.
