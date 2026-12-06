# Candidate management and isolation implementation plan

Approved designs: AGENCY_REMAINING_ACCEPTANCE.md, Owner explicit approval in
this chat. Candidate only; no live deployment, credentials, spending, or grants.
Primary workflow: Superpowers executing-plans with test-first changes.

1. Restricted request process: worker_isolation.py owns validated executable,
   runtime and script allowlisting and sandbox command construction;
   model_request_child.py owns only bounded loopback HTTP via stdin/stdout.
   Test actual sentinel denial, denied network/process/write, permitted imports,
   response limits, failure on unsupported platform, and cancellation. Integrate
   controlled_local_qwen without weakening lease/receipt checks.
2. Portfolio policy: coordination.py maps all 18 existing floors to three
   unique managers, routes routine/same-portfolio/cross-portfolio/Owner cases,
   and validates versioned evidence, actor, revisions and independent review.
   Test each precedence branch and invalid inputs before implementation.
3. Integrate new coordination records and identities into candidate Office API,
   preserving existing workflow versions. No key issuance during startup.
   Add Owner/seat evidence views; managers propose, Owner retains reserved acts.
4. Verify disposable real HTTP/browser workflows, pause/Stop race, isolation
   probes, synthetic local inference and full Python/Node regressions. Export
   source through the existing scanner/manifest, then verify the archive.

Review focus: stale artifact/revision; a reviewed coordinator selecting itself;
unknown departments/risks; sandbox unavailable or overbroad runtime paths;
Stop between routing and dispatch. Fail closed, preserve evidence, never
silently downgrade to legacy unsandboxed execution.

Status: candidate implementation and scoped verification completed; see
V46_CANDIDATE_VERIFICATION.md for fresh test counts, review findings/fixes,
package hash, browser evidence and limitations. No live rollout. A new role
address is not an activated model, permission grant, or authority to spend.
Do not equate these tests with complete OS isolation or overall goal completion.
