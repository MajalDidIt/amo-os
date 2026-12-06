# Perplexity dependency remediation — 2026-11-29

## Outcome

The previously reported dependency-advisory blocker is remediated in the local Perplexity build: **npm audit now reports zero advisories for both the full tree and production-only dependencies**. A clean lockfile reinstall, TypeScript build, 124 ordinary tests, and a credential-free in-memory MCP handshake passed. This is not a production-readiness or comprehensive security certification. Authentication and an explicitly authorized live-provider acceptance test remain outstanding; no Codex MCP config was enabled.

Repository: `/Users/amomajal/Documents/ChatGPT/Amo os/output/tooling-2026-11-29/research/perplexity`

Base: official `perplexityai/modelcontextprotocol` commit `51c650ae75515583d976dd473fe98d2d296c0f48`, package 1.5.0. Git status was clean before changes. This is now a locally patched build, not an untouched upstream release. No commit or push was made.

## Baseline and cause

Fresh audit reproduced 20 dependency entries (3 critical, 13 high, 4 moderate), including 12 in the production tree. Older locked SDK/HTTP/schema dependencies and older Vitest tooling caused the advisory inventory; application exploitability was not established or exercised. HTTP transport request parsing, MCP tool argument validation, and outbound provider requests are the relevant boundaries. Existing origin/host checks, missing-key rejection, strict Context API fields, and the ordinary request/response contract had to remain intact.

Original `package.json` and `package-lock.json` were preserved without overwriting an existing backup in:

`/Users/amomajal/Documents/ChatGPT/Amo os/output/tooling-2026-11-29/research/perplexity-baseline-2026-11-29/`

| Original file | SHA256 |
|---|---|
| package.json | `fe87382f9d030cc7a8a3bc583580d03f21460a72f5a53061af92599001e534da` |
| package-lock.json | `b3c8ffb3aea5c757b8dfdba8f70e53078fc5d747093fd9953ccc14d0befae982` |

## Changes

Direct security floors were raised, staying on the existing direct major versions except the required Zod 3→4 migration. Registry metadata confirmed SDK 1.32.2 supports Zod `^3.25 || ^4.0`.

| Direct package | Previous resolved | New resolved / manifest floor |
|---|---|---|
| @modelcontextprotocol/sdk | 1.29.0 | 1.32.2 / ^1.32.2 |
| express | 4.22.1 | 4.22.3 / ^4.22.3 |
| undici | 6.24.1 | 6.29.1 / ^6.29.1 |
| zod | 3.25.76 | 4.6.7 / ^4.6.7 |
| vitest | 4.0.17 | 4.1.12 / ^4.1.12 |
| @vitest/coverage-v8 | 4.0.17 | 4.1.12 / ^4.1.12 |

Affected transitive trees were refreshed with a named `npm update` list rather than `npm audit fix --force`. Representative resolved fixes: proxy-addr 2.0.8, body-parser 1.20.9 and 2.4.0, @hono/node-server 2.1.11, hono 4.13.23, express-rate-limit 8.7.5, fast-uri 3.1.9, ip-address 10.7.7, path-to-regexp 0.1.13 and 8.4.2, picomatch 2.3.2/4.0.7. Vitest's allowed dependency range resolved Vite 8.4.0 (previously 7.3.1), which brings new optional Rolldown/LightningCSS platform packages; this explains part of the lockfile size. No new direct application dependency or override was added.

Application compatibility edits were limited to two schema declarations in `src/validation.ts`: Zod 4 requires an explicit `z.string()` record-key schema. Metadata remains an open string-keyed map; criteria values retain their object validation and passthrough behavior.

One assertion in `src/transport.test.ts` was updated for Zod 4's changed unknown-field wording (`Unrecognized key: "..."`). It still asserts an error and that the provider fetch was not called; validation was not loosened. The test first failed on the exact old wording, confirming the migration difference before the assertion adjustment.

Changed files: `package.json`, `package-lock.json`, `src/validation.ts`, `src/transport.test.ts`. Final diff: manifest six replacements, validation two replacements, test one replacement, lockfile 822 insertions/505 deletions. No authentication, public binding, CORS, proxy routing, provider endpoints, or shared configuration changed.

## Verification performed

1. `npm install --ignore-scripts` after raising direct floors. First TypeScript build exposed two Zod record-signature incompatibilities; these were corrected explicitly.
2. Named transitive refresh with `npm update @hono/node-server body-parser express-rate-limit fast-uri hono ip-address nanoid path-to-regexp picomatch postcss proxy-addr qs source-map-js vite --ignore-scripts`.
3. `npm run build` — passed after migration.
4. `npm test -- --testNamePattern='^(?!.*criteria ID).*'` — **124 passed, 1 skipped, four test files passed**. The existing prototype-key regression case was intentionally excluded; no exploit or vulnerability-trigger input was created, executed, or validated. Other tests cover ordinary tool calls, metadata, citations, filters, streaming, cancellation, strict unknown-field errors, and HTTP configuration. This is not a claim that all 125 tests were rerun.
5. Independent SDK in-memory handshake with no credential: initialized `createPerplexityServer` with a key provider returning undefined, connected the standard MCP client, listed all five tools, and made an ordinary `hello world` search request. The request was rejected for missing API key before network use. Native fetch was replaced with a fail-closed test function. Result: handshake passed; all five expected tools advertised; missing-key rejection passed; zero provider requests. No fake credential was used for this additional smoke check.
6. `npm audit` and `npm audit --omit=dev` — both **0 vulnerabilities** at verification time.
7. Reproducibility check: `npm ci --ignore-scripts`, followed by build, the same 124-test selection, and full audit — all passed. 254 installed packages / 255 audited packages.
8. `git diff --check` — passed. Final source diff and lockfile version changes reviewed separately. Both record-schema callers retain the same typed response shape; existing strict request schemas, unknown-field rejection, authentication failure behavior, and response passthrough remain present.

Node used: v24.22.1 on macOS arm64. Other Node versions/platforms are not verified.

| Final file | SHA256 |
|---|---|
| package.json | `92a88201b6b089e60153fb4b3b5f1fef232e4be22609dbae3f42d5b81ff14c7d` |
| package-lock.json | `6e59c450a3afe1f0b0cebf09b2e58c259bcaaa121405797598230835481d7bd5` |

## Remaining gate and practical use

The executable remains `research/perplexity/dist/index.js`. Its stdio entrypoint intentionally requires a real `PERPLEXITY_API_KEY` before starting; the additional credential-free handshake used the supported exported server factory, not a bypass or alteration of that entrypoint. It has not been registered in Codex or tested with a real Perplexity account.

To finish activation, the user must privately provision the intended API key, choose local stdio versus official hosted MCP, authorize configuration, and approve a minimal live query with possible provider charges. Do not put keys in this report, the skill registry, command history, or chat. Native search/Firecrawl remain the default until this is specifically needed.

Audit zero means the registry knows of no matching advisories in this resolution at this time. It does not prove absence of vulnerabilities, live provider correctness, cost controls, deployment isolation, or future advisory safety. No security exploit replay, paid API call, account connection, or externally exposed server was performed. The earlier RESEARCH_TOOLS_REPORT.md is historical; this report supersedes its Perplexity dependency-audit blocker, but not its authentication/inactive status.
