# Candidate portfolio coordination and isolated execution

Candidate only. No live migration, provider key activation, spending or grants.
The directory adds three distinct portfolio-manager addresses (220 total).
Floor 20 shows those three alongside Head Chef at separate workstations.
Floor 19 continues to reuse invited CEO identities.

The Owner Office has a Portfolio coordination panel. Pick a source assignment,
involved departments, risk, evidence and options. A single-floor routine request
creates no case. Same-portfolio dependencies route to that manager; cross-
portfolio dependencies route to Head Chef. High/unknown risk, reserved actions
and review-subject concerns go directly to Owner. QA and assurance are never
required to obtain the reviewed subject's permission to escalate.

For cross-portfolio work, each affected manager records one version-bound
position first. Head Chef sees both positions only after they are complete;
it cannot skip that consultation or contribute as its own subordinate.

Managers see only explicitly assigned case evidence in their scoped seat inbox.
They submit a recommendation, not an executable action. Owner records the final
planning decision. This neither spends money nor changes permissions. A case
pins the source revision and artifact version when available. Source changes,
pause or Stop deny recommendation and resolution. Owner can stop coordination
independently. Existing artifact histories and legacy workflow semantics remain.

New Owner-UI typed commissions use `coordination_policy: portfolio-v1`. After
independent QA and the floor CEO, routine work goes to Owner review without
mandatory council or Head Chef. Explicitly invited specialist councils retain
their version/dissent gates. Old/API clients without the new explicit policy
retain legacy semantics; there is no silent migration.

The managed local-model request now launches a request-only Python child using
macOS sandbox-exec with deny-by-default rules, isolated startup (-I -S), empty
environment, no writable files, and no Office imports or credentials. Read
access is limited to the Python runtime, system libraries and that script;
metadata inspection remains allowed. Network is restricted to localhost:11434.
The child has no generic file/tool command or provider fallback. Missing sandbox
support blocks execution; manual Office work remains available.

The Python executable itself must be executable to start the child; this is not
a VM or a claim that arbitrary hostile native code is safely contained. The
Ollama daemon and the parent Office process are outside this child sandbox.
Input facts intentionally sent to Ollama remain visible to that local daemon.
No cross-device or Keychain-service penetration test has been claimed.

Tests use only synthetic temporary records/credentials and sentinel files.
They cover routing, wrong actors, stale revisions, duplicate cases, source Stop,
independent review bypass, routine QA preservation, separate strategy desks,
denied unrelated reads/writes/external programs/network and actual child reaping.
One sandboxed local Qwen request returned READY with reported usage (17 input,
2 output tokens). That smoke test proves connectivity, not model quality.
Full suite and exported/browser verification are recorded in the project output
evidence; do not treat this document alone as proof of deployment or completion.
