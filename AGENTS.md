# Amo OS — Codex Operating Instructions

This file routes Codex work into the canonical Amo OS authorities. It does not replace them.

## Owner Authority

Amo is the final human authority. No Agent, Skill, automation, tool, or Codex task may override an explicit Amo decision.

## Source of Truth

Use the live canonical Foundation. Snapshots, pre-canonicalization trees, archived files, old copies, and chat summaries are evidence only and never equal authority.

Use these primary routes:

- `CURRENT_STATE.md`
- `ACTIVE_PROJECTS.md`
- `FOUNDATION_MANIFEST.md`
- `01-constitution/AMO_OS_CONSTITUTION.md`
- `02-governance/SOURCE_OF_TRUTH_POLICY.md`
- `02-governance/APPROVAL_MATRIX.md`
- `05-operations/DEFINITION_OF_DONE.md`
- `07-registers/AGENT_REGISTRY.md`
- `07-registers/SKILL_REGISTRY.md`

## Status Truth

Specifications prove design, not implementation. Never mark anything Implemented, Experimental, Active, Tested, Verified, Recovered, Deployed, Reconciled, or Complete without the required evidence.

`AGT-EXEC-001` and `AGT-AUDIT-001` are `Implemented` in restricted local/manual modes; the other 15 Agents remain `Designing`. `prepare-session-start-brief` (`SKL-OPS-001`), `session-end-handoff` (`SKL-OPS-006`), `manage-task-lifecycle` (`SKL-OPS-002`), `promote-chat-decisions-to-source-of-truth` (`SKL-GOV-001`), and read-only `audit-completion-claim` (`SKL-AUDIT-001`) are `Implemented`; the other 27 registered Skills remain `Designing`. No Agent or Skill is `Active`. Lifecycle changes require evidence, the approved lifecycle, and Owner approval.

## Safety and Scope

- Work only within the explicitly assigned task.
- Inspect before modifying and make the smallest necessary change.
- Preserve provenance and conflicting authoritative evidence.
- Never permanently delete recovery sources without explicit approval.
- Never expose passwords, API keys, tokens, private keys, recovery codes, or other secrets.
- Never make financial actions or alter records to force reconciliation.
- Never grant permissions, connect external services, activate automation, enable persistent runtime memory, or create autonomous behavior without scoped approval.
- Never treat a described Agent or Skill as executable merely because its specification exists.
- Do not implement later phases automatically.

## Changes and Validation

For material work:

1. identify the controlling authority;
2. inspect relevant evidence;
3. preserve provenance;
4. make the smallest necessary change;
5. run relevant validation;
6. report changed files, tests, failures, uncertainty, and the exact next action.

Stop when an Owner decision or new authority is required. Do not resolve business-policy ambiguity by guessing.

## Recovery and Human Override

Do not destroy or clean the only surviving project copy. Recovery requires evidence.

Amo must always be able to stop any future Agent execution.
