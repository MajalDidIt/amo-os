# AMO OS FOUNDATION

**Here to run the agency? [Install the 3D Agency Office on your Mac](agency-office/README.md#install-on-another-mac-from-github).** The manual office needs Git and Python 3.12, but no API keys. To move existing assignments instead of starting with an empty office, follow the [private backup restore guide](agency-records/README.md).

Version: 0.4
Status: Canonical Active Draft  
Canonicalization Date: 2026-08-07  
Owner: Amo

## Purpose

Amo OS Foundation is the operating framework and prerequisite for Amo's project portfolio. It defines authority, governance, operating controls, continuity, registers, templates, and Agent and Skill capabilities. A minimum local runtime provides Foundation health checks, five manually invoked restricted Skills, and two independent restricted Agents.

It is not a normal portfolio project and does not compete with Atlas, Morteza Carwash, Tarane Tattoo, or Alireza / Personal Platform in project priority rankings.

## Start Here

Read these root files first:

1. `README.md` — orientation.
2. `CURRENT_STATE.md` — verified present state and explicit unknowns.
3. `ACTIVE_PROJECTS.md` — approved portfolio order and project boundaries.
4. `FOUNDATION_MANIFEST.md` — canonical authority and validation result.
5. `FOUNDATION_V1_INVENTORY.md` — exact canonical document inventory.

## Canonical Structure

- `01-constitution/` — Owner authority, identity, ethics, override, and emergency rules.
- `02-governance/` — decision, data, knowledge, change, and quality governance.
- `03-finance/` — approved financial-control principles.
- `04-organization/` — roles, project lifecycle, and capability-creation standards.
- `05-operations/` — daily work, tasks, communication, incidents, completion, and delivery.
- `06-continuity/` — backup, recovery, and handoff controls.
- `07-registers/` — authoritative organizational records.
- `08-templates/` — approved reusable templates.
- `09-agents/` — detailed Agent specifications.
- `10-skills/` — detailed Skill specifications and deferred capability placeholders.
- `amo_os/` — minimum local Python runtime, five explicit Skill implementations, and two explicit Agent mappings.
- `tests/` — deterministic local runtime and safety tests.
- `archive/` — protected canonicalization evidence and historical sources; not current authority.

Generated runtime evidence is written under `.amo-os/runs/` and `.amo-os/sessions/`. The `.amo-os/` tree is ignored by Git and is not canonical authority.

## Authority Rules

- Amo remains final human authority.
- `01-constitution/AMO_OS_CONSTITUTION.md` is the primary constitutional authority.
- `CURRENT_STATE.md` contains current verified truth and labeled uncertainty.
- `ACTIVE_PROJECTS.md` contains portfolio-level project truth.
- Registers contain the detailed organizational record for their subject.
- Detailed Agent and Skill specifications control capability identity.
- Archived and superseded files are evidence, not current authority.

## Capability Truth

`AGT-EXEC-001` — Chief Executive Agent is `Implemented` for local, manual, restricted coordination. `AGT-AUDIT-001` — Internal Systems Auditor is `Implemented` for local, manual, read-only, restricted completion-claim audits. The other 15 Agents remain `Designing`, and no Agent is `Active`.

`prepare-session-start-brief` (`SKL-OPS-001`), `session-end-handoff` (`SKL-OPS-006`), `manage-task-lifecycle` (`SKL-OPS-002`), `promote-chat-decisions-to-source-of-truth` (`SKL-GOV-001`), and `audit-completion-claim` (`SKL-AUDIT-001`) are `Implemented` for local, manual, restricted invocation. The audit Skill is read-only. The other 27 registered Skills remain `Designing`; no Skill is `Active`. Deferred placeholders are zero-byte and are not implemented capabilities.

## Minimum Local Runtime

Requirements:

- Python 3.9 or later;
- no external Python dependencies;
- run commands from the repository root.

Health check:

```bash
python3 -m amo_os doctor
```

Start a manual session:

```bash
python3 -m amo_os skill prepare-session-start-brief
```

The start run creates an explicit local session ID and a generated context
template under `.amo-os/sessions/`. Record only the current session's
non-secret work context there, or provide an equivalent JSON file explicitly.

End the current manual session:

```bash
python3 -m amo_os skill session-end-handoff
```

Optional controlled context input:

```bash
python3 -m amo_os skill session-end-handoff --context-file /path/to/context.json
```

The runtime copies validated context into ignored generated evidence. It does
not automatically update `CURRENT_STATE.md` or any Register.

Run a manual, read-only completion-claim audit:

```bash
python3 -m amo_os agent internal-systems-auditor \
  --request-id REQ-AUDIT-001 --requester Amo \
  --objective "Audit an Agent status claim." \
  --audit-id AUD-ORG-001 \
  --claim "AGT-EXEC-001 is Implemented but not Active." \
  --subject AGT-EXEC-001 --claimed-status Implemented \
  --audit-evidence 07-registers/AGENT_REGISTRY.md \
  --audit-evidence 09-agents/chief-executive-agent/AGENT_SPEC.md
```

This route evaluates supplied local evidence and writes only ignored generated
audit evidence. It cannot change a Registry, Task, Decision, finding, or other
canonical source.

Preview a controlled Task Register transition (this never writes):

```bash
python3 -m amo_os skill manage-task-lifecycle \
  --task-id TSK-ORG-2026-001 \
  --target-status Waiting \
  --reason "Waiting for the recorded dependency."
```

An apply requires a prior preview's exact `Before SHA-256` value and explicit
intent. The runtime may write only `07-registers/TASK_REGISTER.md`, snapshots
the before-state under ignored `.amo-os/transactions/`, and rejects concurrent
changes:

```bash
python3 -m amo_os skill manage-task-lifecycle \
  --task-id TSK-ORG-2026-001 \
  --target-status Waiting \
  --reason "Waiting for the recorded dependency." \
  --apply --expected-sha256 <preview-before-sha256>
```

Propose a human-supplied decision (this never writes canonical sources):

```bash
python3 -m amo_os skill promote-chat-decisions-to-source-of-truth \
  --decision "Amo OS remains in restricted local runtime mode." \
  --promotion-target current-state \
  --source-reference "Owner review" \
  --owner-approval-intent "Amo approval will be supplied before apply."
```

Only an exact reviewed proposal hash can be applied. The Skill never reads a
chat automatically, cannot edit arbitrary Markdown, and records the Decision
Log plus a permitted Current State or Active Projects update as one transaction:

```bash
python3 -m amo_os skill promote-chat-decisions-to-source-of-truth \
  --decision "Amo OS remains in restricted local runtime mode." \
  --promotion-target current-state \
  --source-reference "Owner review" \
  --owner-approval-intent "Amo explicitly approved this proposal." \
  --apply --proposal-hash <proposal-hash>
```

Run deterministic tests:

```bash
python3 -m unittest discover -s tests -v
```

The runtime does not create Agents, network connections, databases, schedules, automation, financial actions, or persistent AI memory.

Run the restricted Chief Executive Agent manually. It routes only the four
implemented Skills and cannot apply a controlled write:

```bash
python3 -m amo_os agent chief-executive \
  --request-id REQ-EXAMPLE-001 --requester Amo \
  --objective "Give me the current Amo OS session situation." \
  --operation session-brief
```

## Privacy Boundary

General Foundation documents must not contain passwords, tokens, recovery codes, exact private balances, private-location details, or account-recovery material.

Registers may hold non-secret metadata and references to protected evidence. Sensitive financial, security, provider, and identity evidence belongs in future purpose-specific protected sources.

## Validation

Foundation verification evidence is recorded under `archive/`.

The live canonical Foundation contains:

- 74 populated Markdown documents;
- 15 zero-byte deferred placeholders;
- 89 canonical Markdown documents excluding archive evidence.

The runtime source and tests are repository-controlled files outside that canonical Markdown count.
