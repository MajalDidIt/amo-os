# Atlas rebuild: 100 capability targets

This is the delivery register, not a feature count. **Checked** means the
named behavior has evidence in the upgrade register or the matching test;
an unchecked row remains open even if a related screen already exists.
The first release path runs from 1–8 through 11, 21–29, 42–45, and 51–54.
Prioritize complete, safe department loops over adding more seats.

## 01–10 · Seat authority

- [x] 01. Seat directory resolves 217 unique identities without issuing keys.
- [x] 02. Owner issues a one-time credential from the selected avatar.
- [x] 03. Rotation rejects the original credential on the next call.
- [x] 04. Revocation rejects the seat key without deleting the assignment.
- [x] 05. Agent inbox excludes work assigned to another seat or department.
- [x] 06. Actual authentication excludes owner actions and council approval.
- [x] 07. Credential storage and directory never reveal plaintext keys.
- [x] 08. Browser lock clears the seat credential and removes the inbox.
- [x] 09. Owner can match issuance, rotation and revocation to an audit timeline. Verified through the selected seat in `test_access_history_browser.js`; isolation, event ordering and pagination in `test_agent_access.py`.
- [x] 10. Credential expiry denies a key at a verified time boundary. New keys live 24 hours; one second before expiry succeeds and the exact boundary denies. Directory labels expired keys; old three-column rows are preserved but fail closed. Verified in `test_agent_access.py` using a disposable ledger; no live keys were issued or server restarted.

## 11–20 · Assignment control

- [x] 11. Owner commission binds an explicit writer, QA worker and approved facts.
- [x] 12. Stopping an assignment prevents a late commit.
- [x] 13. Concurrent submissions advance a revision only once.
- [x] 14. Returned work rejects the previous revision even at the same seat.
- [x] 15. Claim leases prevent two managed runners from starting the same work unit.
- [x] 16. Expired claims recover without silently accepting late results.
- [x] 17. Reassignment removes the prior seat's access and records the reason.
- [x] 18. A dependency holds a successor until an approved predecessor completes.
- [x] 19. A deadline warning reveals work at risk without turning it into approval.
- [x] 20. Staged pull-based scheduled queue: an Owner UTC not-before time survives restart; the assigned seat cannot claim or submit early or while its floor is paused. Roadmap prerequisites remain independent; resume or reaching the date makes work eligible but never launches it. Verified by fresh-process SQLite, roadmap, and disposable Owner browser tests. No background scheduler or live scheduled run was activated.

## 21–30 · Artifact production and QA

- [x] 21. Design submits a typed profile; missing or extra fields block submission.
- [x] 22. Browser renders the exact assigned profile for the authenticated QA seat.
- [x] 23. Observer and QA decisions cannot cite an older artifact version.
- [x] 24. A source-name or role mismatch cannot pass independent QA.
- [x] 25. QA returns work with a finding visible to the original writer.
- [x] 26. Correction creates a new artifact; rejected content remains inspectable.
- [x] 27. Unchanged rejected content is not resubmitted as a new version.
- [x] 28. QA receipt records the assigned reviewer, findings and fact checks.
- [x] 29. A CEO cannot receive a failed profile via normal advancement.
- [x] 30. A reviewed artifact exports with a verifiable version and receipt.

## 31–40 · Department deliverables

- [x] 31. Research submits a source table with claim, date and supporting excerpt.
- [x] 32. Web Dev submits a locally previewable page tied to acceptance checks.
- [x] 33. Marketing submits draft campaign copy with claims awaiting validation.
- [x] 34. Operations submits a procedure with trigger, inputs, and failure handling.
- [x] 35. Knowledge submits a source-linked internal reference brief.
- [x] 36. Accessibility submits a keyboard and contrast findings report. A disposable browser exercised Tab/Enter on the Office unlock control, measured its rendered opaque colors and normal text size, then carried a report through Accessibility worker, Observer, QA and CEO. This is one sampled state, not VoiceOver or whole-app conformance. The new source build is live, but no authenticated real-ledger accessibility order was exercised in this check.
- [x] 37. Data Analysis submits reproducible local calculations with input provenance.
- [x] 38. Customer Experience submits a support draft without delivering it externally.
- [x] 39. Documentation submits a before/after guide with a tested procedure. The Owner stop lesson was exercised against a disposable run: stored Stop reason, removed seat assignment and rejected stale decision. The Documentation worker's revised guide passed Observer and QA to its Section CEO. This does not claim a live stop or immediate model-compute termination.
- [x] 40. Localization submits a translation with approved terminology and glossary.

## 41–50 · Model execution and evidence

- [x] 41. Worker runner opens only an explicit assigned task.
- [x] 42. Local Qwen creates a typed profile that reaches the Observer.
- [x] 43. Scoped QA runner drafts advice from the actual artifact and source facts.
- [x] 44. Model-based reviewers cannot auto-approve a decision through the runner.
- [x] 45. Unparseable typed model output does not advance the assignment.
- [x] 46. Run receipt captures model ID, elapsed time, input source fingerprint and output version.
- [x] 47. Smoke check distinguishes a listed model from a model that can generate.
- [x] 48. A failed local generation appears as a recoverable task error in the office.
- [x] 49. Owner can set an approved task-specific token and time ceiling.
- [x] 50. The shipped runner has no cloud fallback and exposes this route policy to the owner.

## 51–60 · Owner and council

- [x] 51. Owner queue surfaces a genuine profile awaiting council minutes.
- [x] 52. Queue links target the versioned profile dossier.
- [x] 53. Head-Chef recommendation reaches but does not close Owner review.
- [x] 54. Owner can close or stop without impersonating a worker or reviewer.
- [x] 55. A council agenda groups dependencies requiring multiple departments.
- [x] 56. Council contributions identify each CEO and the source artifact version.
- [x] 57. Unresolved dissent is included in the owner handoff.
- [x] 58. Strategy acceptance creates roadmap items, not external actions.
- [x] 59. An owner rejection records the cause and a revised acceptance condition.
- [ ] 60. An approved external action uses a separately confirmed, just-in-time step.

## 61–70 · Spatial operating view

- [ ] 61. The full building exposes department occupancy and reserved floors. Current 20-floor roster uses floors 1–18 for named departments and 19–20 for meetings/strategy; none is genuinely reserved. Do not relabel an occupied floor as empty without an Owner organization decision.
- [x] 62. Floor entry preserves spatial orientation and offers a clear return path.
- [x] 63. Live assignment signals distinguish a queue from active execution.
- [x] 64. Avatar inspection links to actual seat membership and current assignments. Server membership matches scoped inbox eligibility; tested across handoff/Stop in `test_agent_access.py` and avatar-to-dossier focus in `test_notebook_browser.js`.
- [x] 65. The tower replays timestamped, trail-indexed ledger transitions between known desks as a highlighted 3D path and moving marker. A visible control pauses and resumes; reduced motion shows the destination without animation, and locking clears private route details. Pure route mapping and disposable real-HTTP/browser checks pass. Owner-review/closure routes without tower endpoints remain in the text timeline; authenticated live-ledger replay was not attempted.
- [ ] 66. A floor filter isolates a project without hiding outstanding owner decisions. Project labels, inheritance, scoped tower counts/avatars/replay and global Owner decisions pass disposable API/browser checks. The new live build advertises project-label support, but an authenticated safe live flow and Owner acceptance remain before this can be checked. See `PROJECT_VIEW_STAGING.md`.
- [x] 67. A cross-floor dependency view names both owners and the blocking artifact.
- [x] 68. The repeated tower shell uses one instanced draw with per-floor colors, workload lights, selection and floor picking. The live 20-floor scene rendered with instanced draws and a canvas click entered floor 13; an isolated 100-floor, 2,200-instance scene rendered in one call. This is geometry scalability, not a 100-department roster/API test or a claim that the current office has 100 floors.
- [x] 69. WebGL failure leaves a functional text-first roster and work controls.
- [x] 70. Floor navigation, selection and inspection work without a mouse.

## 71–80 · Owner workspace quality

- [x] 71. QA workspace stays usable without horizontal overflow at 390 and 1440 px.
- [x] 72. Owner can switch between failed and passing profile versions in-browser.
- [x] 73. Decision inspector prioritizes pending approvals and shows what can wait.
- [x] 74. Global desk search finds an exact seat, deliverable or run. Exact IDs, saved names, Persian current-artifact content and floor/type filtering pass `test_desk_search.mjs`; separate-window dossier focus, approval-first ordering, mobile and lock clearing pass `test_desk_search_browser.js`. Pagination and failed-refresh recovery pass `test_desk_search_refresh_browser.js`.
- [x] 75. A readable relative timeline pairs each newly recorded handoff with its absolute timestamp; older missing times remain explicitly unknown. Real ledger flow/return/Stop/council/dependency tests in `test_work_timeline.py` and `test_roadmap_work.py`; relative/UTC rendering, artifact label, pagination, keyboard and mobile in `test_handoff_timeline_browser.js`.
- [x] 76. Stop has immediate visible feedback and a persisted reason where available.
- [x] 77. A live, clearly marked disconnect state replaces stale status claims. Owner heartbeat locks and clears private work on a failed check; health, briefing, incident feed and Seat Setup clear or close after failed or timed-out reads. Older responses and late speech cannot restore invalid claims. Disposable browser regressions cover recovery, races, deadlines and 390px visibility; the heartbeat uses an existing read-only ledger connection. This does not prove all separate floor tabs synchronize a lost Owner connection.
- [x] 78. Empty, offline, unauthorized, returned and stopped states share one visual system. `office-state.js` and `office-state.css` provide the same labeled, bordered state treatment on Owner, Office and Seat surfaces. Returned work retains handoff evidence in Owner and worker views; stopped work retains the Owner reason without action controls. Disposable browser tests cover empty, failed/denied access, actual return/stop transitions and 390px fit. Live build `3b4216778305` served both assets, rendered an unauthorized Owner state without page errors and left the ledger unchanged. Secondary status widgets are not yet all migrated.
- [ ] 79. Keyboard and screen-reader review validates every critical workflow. First-pass browser checks now cover visible Office skip navigation, Seat/Office unlock and lock focus, worker handoff and Owner Stop focus, and accessible run/decision article names. See `ACCESSIBILITY_AUDIT_2026-12-04.md`. Actual VoiceOver reading order and announcements across all critical paths remain unverified; browser role checks do not complete this gate.
- [ ] 80. Owner walkthrough verifies hierarchy, legibility, speed and visual cohesion.

## 81–90 · Safe operation

- [x] 81. Static route allowlist excludes local runtime logs, source and directories.
- [x] 82. HTTP replay with a previously successful decision returns a stable receipt. Supported Owner mutations and seat decisions use principal-bound UUIDv4 request IDs; the receipt and write commit together. Duplicate, concurrent, changed-payload, stage-changed and actual loopback HTTP cases pass `test_request_replay.py`. Owner Office, seat desk, roadmap follow-up and Tester Lab ballot lost-response browser rehearsals recover the original receipt only on an explicit click. The latter two cover lock during an in-flight write, a definitive 403, and a board-wide ballot mutex. Page reload still loses pending in-memory recovery state; see `REQUEST_REPLAY.md`.
- [x] 83. Ledger backup restores artifacts, key-revocation history and version links. `ledger_backup.py` supports explicit private snapshots and isolated, checksum-bound restores without overwriting existing/live ledgers. `test_ledger_backup.py` verifies actual artifact/revocation roundtrip, complete SQL dump equivalence, revoked-key rejection, WAL consistency and CLI behavior. Live promotion is intentionally separate and was not performed.
- [ ] 84. Isolated agent process cannot use the owner session or ambient integrations. The supervised model child no longer inherits Owner/provider environment variables, proxy configuration, or Python import paths. A real child regression and local Qwen smoke pass. OS-level isolation from same-user files, key stores and other processes remains unverified.
- [x] 85. Integration cards show app configuration, account authentication and end-to-end testing independently. All four current services truthfully show not configured / not verified / not run; a legacy local status note is not promoted into present access in either Owner or Robot Office. Verified through `test_integration_evidence.py`, disposable browser cards and an old-API monitor response. This is status separation, not a connected integration or an account-level probe.
- [ ] 86. Any provider credential is separated from seat keys and stored via an approved method.
- [ ] 87. Running-process cancellation is measured, not inferred from absence of a commit. A disposable real-model rehearsal measured the client child reaped 4 ms after Stop and the Ollama request-end log visible after 5 ms; late submission was rejected. Per-request backend/GPU quiescence remains unverified. See `LOCAL_WORK_EXECUTION.md`.
- [x] 88. Explicit refusal, truncation, malformed results, and timeout each produce a distinct receipt.
- [x] 89. Local Owner source export includes only explicitly listed regular files, refuses symlinks and private-data paths, checks common credential signatures before writing, never overwrites an existing ZIP, and includes per-file SHA-256 provenance. Six export tests and a 188-source real export with byte-for-byte archive verification passed. This is a local release guard, not proof that unknown secret formats are absent; Owner review before sharing remains required.
- [x] 90. Startup diagnostics catch missing local dependencies without installing them. The Owner Workbench separates ledger readability, Ollama model listing, faster-whisper core files and the actual OmniVoice Python/package/weight path; missing or alternate-cache cases are covered in `test_startup_diagnostics.py`, the missing-model/manual path and 390/1440 px layout in `test_startup_health_browser.js`. Live build `fd8e6b77fa1b` returned all four read-only states without changing the ledger. This is post-boot diagnosis, not a clean-machine install or microphone/generation/playback proof.

## 91–100 · Office scale and release

- [x] 91. Appending a department in `departments.json` updates the roster API, lobby elevator, inventory, Robot Office directory and Owner search. The 100-department browser rehearsal and existing 217-identity inventory regression pass. Floors 19/20 remain meeting rooms; additional departments have directory addresses, not modeled interiors. Synthetic departments were not added live.
- [x] 92. A 100-department test confirms stable section lookup, role scoping and pagination. The disposable browser rehearsal verifies 1,201 IDs, 102 addresses, two correctly scoped worker assignments, last-department deep links and floor-filtered search; the JavaScript test verifies 984 unique paginated matches. `test_department_scale.py` compares the actual inbox results for all 1,201 registered seat identities against independently specified audiences for 1,000 synthetic assignments. It covers Observer, CEO, invited Council delegates, designated QA, Head-Chef and hidden stages. This is post-authentication access logic, not a 1,201-credential issuance or throughput test.
- [ ] 93. Department pause prevents new claims while retaining evidence and review access. Owner-only implementation cancels current claims atomically, rejects new claims, preserves inbox/notebook and Observer/QA review, and requires explicit resume; disposable API/browser checks pass. Current build `86262190ad1c` is live and matches source, but no authenticated real-ledger pause/resume or Owner acceptance has occurred, so this remains open. See `DEPARTMENT_PAUSE.md`.
- [x] 94. Staged Owner retirement requires a current preview, exact seat confirmation and a reason. The same transaction quarantines dependent work, cancels held claims, revokes the seat key and archives the identity; reissuance and new dependent work are blocked. Disposable API/HTTP cases cover stale previews, rollback on failure and roadmap prerequisites. No live retirement was performed.
- [x] 95. Work-order templates can be versioned without rewriting in-flight jobs.
- [x] 96. A CEO/Head-Chef roadmap recommendation cannot lower its source work order's Owner-declared difficulty, data sensitivity, or capability needs when the Owner commissions follow-up work. Missing declarations inherit the source floor; stronger declarations are allowed. `test_roadmap_work.py` verifies inheritance, rejection without a partial commission, and stronger manual-only routing; current local build `86262190ad1c` matches source. Roadmap proposals remain inert text and are not permission grants; legacy unclassified source orders cannot provide a verified classification floor.
- [x] 97. Source bundle includes setup and reproducible browser checks but no private runtime state.
- [ ] 98. Clean-machine package validation confirms the install and local launch path.
- [x] 99. Cross-department release rehearsal records artifact, independent QA and owner decision.
- [ ] 100. Complete audit maps every shipped capability to live evidence and user acceptance.
