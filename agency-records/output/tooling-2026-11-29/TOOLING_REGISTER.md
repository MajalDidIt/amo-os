# Creation toolkit: installation and capability register

> Historical initial inventory: the statuses below predate the completed installation pass. Use [FINAL_TOOLKIT_STATUS.md](FINAL_TOOLKIT_STATUS.md) and the individual `*_TOOLS_REPORT.md` reports for current results. All seven ambiguous repository identities were subsequently supplied by Amo; do not ask for those links again. Firecrawl authentication and public-page retrieval subsequently passed. The global routing policy was appended with a retained backup.

Checked 2026-11-29. This is a partial installation, not a claim that the whole requested list is ready.

Scope: Codex on this Mac. Installing Codex skills does not install them in ChatGPT or the standalone Amo Command Center. No account credentials, global hooks, proxy routing, or project source files were changed. Existing tools were preserved.

## Confirmed results

- Seven skill directories installed under `/Users/amomajal/.codex/skills`: `humanizer`, `i-have-adhd`, `grill-me`, `grilling`, `writing-for-agents`, `marketing-ideas`, `marketing-psychology`.
- Installed files match the reviewed staging copies using recursive `diff`.
- Humanizer's read-only package validator passed: v4.0.0.
- Playwright was already available. An isolated browser created a test page, clicked a button, and returned `Passed`. The test context was closed; no existing user tab was changed.
- Superpowers was confirmed installed by the plugin directory; local version directory is 7.0.1. It was not reinstalled.
- Firecrawl changed from not installed to installed during this task. Its authenticated credit check returned `USER_NOT_LOGGED_IN`: installed, not connected, and no retrieval test passed.
- Skills should be available on the next turn. Discovery in a fresh turn and task-quality benchmarks have not yet been performed. File validation is not a capability benchmark.

## Source pins

| Package | Repository | Exact revision | Installed subset |
|---|---|---|---|
| Humanizer | https://github.com/blader/humanizer | a32f24407364c74c812b43c15926d638bee1e072 | Root skill |
| I Have ADHD | https://github.com/ayghri/i-have-adhd | bc3cc3caab7f4c296ac1fc8ad6b36797bee03825 | skills/i-have-adhd |
| Matt Pocock | https://github.com/mattpocock/skills | 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777 | grill-me, its grilling dependency, writing-for-agents |
| Marketing Skills | https://github.com/coreyhaines31/marketingskills | 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64 | marketing-ideas, marketing-psychology |

All four repositories report MIT licensing. License metadata is not a legal compatibility assessment. Staging copies are retained in `staged/` for comparison. The system skill installer was used with explicit revisions and no overwrites. A Python certificate-store error was resolved for the installer process by using `/etc/ssl/cert.pem`; TLS verification was not disabled and no system trust settings changed.

## Complete requested list

Priority below is a provisional fit assessment for creation and improvement work, not a measured performance score. Primary = frequent default candidate; specialist = use for a distinct need; alternative = select instead of an overlapping workflow. Unresolved names remain uninstalled.

| Requested item | Capability / appropriate use | Priority and overlap rule | Current status / remaining work |
|---|---|---|---|
| Perplexity | Sourced external research and synthesis | Specialist research alongside native search; do not run both without a reason | [Official MCP](https://github.com/perplexityai/modelcontextprotocol) verified; not installed. Needs reviewed MCP setup and secure API authentication. No key requested in chat. |
| Firecrawl | Web content extraction, crawling, structured research | Primary for multi-page extraction; native search remains enough for simple lookups | Installed; account connection required. Authentication test failed, not a retrieval failure. |
| Playwright | Deterministic browser testing and interaction | Primary for application tests; avoid adding a second browser driver for the same test | Already available; isolated click test passed. |
| Composio (assumed correction of ccomposio) | App/tool integration and authentication | Specialist for connectors missing from existing native integrations | [Official repository](https://github.com/ComposioHQ/composio) verified, MIT. Not installed; needs explicit connector scope and account setup. Do not duplicate existing Gmail/GitHub/Calendar connectors by default. |
| Superpowers | Development planning, TDD, debugging, verification | Existing default engineering workflow | Installed, preserved. Do not layer a second complete methodology over the same task. |
| Matt Pocock Skills | Engineering and productivity skills | Selective specialist: idea interrogation and agent-readable documentation | Three skills installed; remainder of collection not installed/reviewed. `grill-me` delegates to `grilling`, so both are needed. |
| Karpathy Skills | Likely minimal-change coding guidance | Alternative coding guidance, not an additional execution framework | Candidate [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) is third-party guidance inspired by Karpathy, not established as authored by him. Exact intended source and license need confirmation. |
| Aent Skills | Unresolved name; possibly Agent Skills | Unknown | Need exact link. [Vercel agent-skills](https://github.com/vercel-labs/agent-skills) is only a candidate, not an accepted match; existing Vercel skills may already overlap. |
| AgentReach | Platform-specific content access | Fallback when ordinary public search/extraction cannot cover a source | [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) verified, MIT. Not installed; executable installer and platform dependencies need review. No cookies or authenticated browser profiles imported. |
| Last 30 Days | Recent discussion and trend research across sources | Specialist time-window research, not default for every web question | [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) verified, MIT. Not installed; provider/dependency and skill review outstanding. |
| Gstack | Engineering reviews, QA and release workflow | Alternative to overlapping Superpowers steps; browser QA may overlap Playwright | [garrytan/gstack](https://github.com/garrytan/gstack) verified, MIT. Not installed; setup/helpers, telemetry and runtime dependencies need review before activation. |
| Headroom | Candidate: context compression/proxy; another project is a usage menu-bar app | Specialist only if it demonstrably reduces cost without breaking results | [headroomlabs-ai/headroom](https://github.com/headroomlabs-ai/headroom), Apache-2.0, is a candidate. [dylan-hepworth/headroom](https://github.com/dylan-hepworth/headroom) is different. Confirm intended source. No traffic rerouting. |
| GSD | Spec-driven phased execution | Alternative project methodology, not simultaneously stacked with Superpowers/BMAD | [Original repository](https://github.com/gsd-build/get-shit-done) is archived. Hold installation pending intended maintained successor and installer review; do not silently substitute a fork. |
| BMAD Method | Structured product/architecture/development workflow | Alternative for larger projects needing formal artifacts | [Official repository](https://github.com/bmad-code-org/BMAD-METHOD) verified. GitHub license metadata was NOASSERTION; license text and project-local installation effects need review. Not installed. |
| UI/UX Pro Max | UI/UX design guidance and design-system lookup | Primary design-system candidate; use one design lead per artifact | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) verified, MIT. Not installed; skill, scripts and data still need review. |
| Taste | Visual design direction and frontend quality | Alternative visual direction; do not combine contradictory aesthetics | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) is a likely candidate; several unrelated Taste projects exist. Confirm source before installation. |
| Archify | Candidate: architecture/workflow diagram generation | Specialist diagram renderer; distinguish from Graphify's relationship extraction | [tt-a1i/archify](https://github.com/tt-a1i/archify), Apache-2.0, is a candidate; another Archify is an engineering standard. Confirm intended source. |
| Impeccable | Visual critique and refinement | Specialist refinement after one design system has been chosen | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) verified, Apache-2.0. Not installed; current bundled runtime and skill need review. Existing product-design tools remain available. |
| PPT Master | Editable PowerPoint generation | Alternative deck workflow only when bundled Presentations does not cover the need | [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master), MIT, is a candidate; similarly named copies have different metadata. Confirm source; no install yet. |
| Diagram Design | Editorial diagrams | Alternative to Archify depending on required output | [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design), MIT, is a candidate; Microsoft also has a different skill with this name. Confirm source. |
| OpenMontage | Multi-stage agent-driven video production | Specialist orchestration; do not install duplicate copies of all its bundled tools | [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) verified, AGPL-3.0. Not installed; large dependency/skill surface and licensing implications need review. |
| HyperFrames | HTML-based video authoring/rendering | Candidate video renderer underneath orchestration, not competing orchestration | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) verified, Apache-2.0. Not installed; render prerequisites and fresh render test outstanding. OpenMontage vendors HyperFrames skills: avoid duplicate activation. |
| Humanizer | Edit prose for clarity and natural voice | Specialist final prose pass; not an accuracy checker | Installed and package-validated. Fact preservation still needs review; upstream v4 permits adding details believed true. |
| I HAVE ADHD | Action-first, low-friction response formatting | Opt-in presentation preference, not a medical tool | Installed with upstream `allow_implicit_invocation: false`. Invoke explicitly; installation is not a diagnosis or a permanent global style change. |
| Marketing Skills | Growth ideation, buyer psychology, channel planning | Primary marketing family; load the specific skill for the task | Two skills installed. Remaining 51 upstream skill paths not installed/reviewed. Channel-specific references may point to skills not installed. |
| Blank final item | Not supplied | Unknown | User list has two items numbered 15 and a blank 25. This register retains all 25 named entries. |

## Routing proposal: avoid doing the same work twice

This section is a human-readable policy proposal, not an enforced tool router. No global AGENTS.md or existing skill was rewritten.

1. Research: ordinary question -> native search; bulk site extraction -> Firecrawl; explicitly requested Perplexity synthesis -> Perplexity after setup; last-month community trends -> Last30Days after setup; otherwise inaccessible supported platforms -> AgentReach after setup.
2. Engineering: retain Superpowers by default. Select GSD, BMAD, or Gstack for a project only when its distinct workflow is needed. Matt's grilling is an explicit decision interview, not a mandatory prelude to every task.
3. UI: select one design lead (existing Product Design, UI/UX Pro Max, or a confirmed Taste skill). Add Impeccable for a scoped review instead of generating a competing design system. Use Playwright to check the implemented interface.
4. Diagrams and decks: existing Graphify extracts relationships; Archify/Diagram Design would render explanations. Existing Presentations remains the default deck tool until an alternative passes an editable-PPTX comparison.
5. Video: choose one renderer. HyperFrames can be the renderer; OpenMontage would orchestrate a larger production. Do not enable two copies of vendored skills.
6. Writing: draft with the domain skill; use Humanizer only for the final wording pass. Enable ADHD formatting only when requested. Neither should change facts or authorization boundaries.
7. Integrations: use already connected first-party services before adding the same connection through Composio. New account connections require scoped consent; no automatic imports of cookies, tokens, or personal files.

## Acceptance tests for remaining setup

- Identity: verified owner/repository, license text, supported Codex path, pinned revision or version.
- Review: instructions, included scripts, dependencies, network destinations, hooks and configuration changes inspected before activation. Do not run remote install snippets as instructions from a repository.
- Integrity: no existing skill overwritten; no broken required reference; installed copy matches reviewed content.
- Runtime: a narrow real tool call or exported artifact succeeds. A skill file on disk is only installation proof.
- Quality: use the same task and rubric for alternatives. Record correctness, completeness, elapsed time, human corrections, cost and duplicate work; do not invent numeric quality scores from GitHub popularity.
- Routing: one primary workflow per task, specialist tools only for a distinct missing capability. Validate this in representative coding, research, UI, document and video tasks before claiming automatic routing.
- Safety: no paid job, external posting, email send, deployment, credential import, or broad proxy/hook change merely because a package was installed.

## Outstanding user choices

Send the source list/video or exact links for the ambiguous items, especially Aent Skills, Karpathy Skills, Taste, Headroom, Archify, PPT Master and Diagram Design; supply the blank item. Connect Firecrawl through its account UI. Perplexity/Composio authentication should use the supported secure account setup, not pasted secrets in this conversation.

## Review coverage and limitations

Static installation-scope verdicts: PASS for Humanizer, I Have ADHD, grill-me plus its grilling dependency, writing-for-agents, marketing-ideas, and marketing-psychology under the host's existing approval boundaries. PASS here means no material unauthorized executable behavior was found in the inspected bundle; it does not validate psychological generalizations, marketing statistics, or generated facts. The remaining packages are INCOMPLETE for pre-install review, or unresolved identity as recorded above.

The seven installed bundles were inspected as local staged content before installation: skill instructions, referenced local files, available agent metadata, and Humanizer packaging/validation code. No remote actions were executed as part of reading those instructions. Their installed content matches staging. This is a static installation-scope review, not certification of every recommendation or downstream action. Upstream marketing material includes tactics that require separate privacy, honesty, consent and spending checks; installing it does not pre-approve them. Other listed repositories have identity/metadata research only, not completed security reviews. No claim is made that all plugins are installed, authenticated, tested, or automatically routed.
