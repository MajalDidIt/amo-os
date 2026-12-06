# Project-scoped tower view — live build, Owner acceptance pending

New Owner work orders can carry an optional plain-text project label (maximum
80 characters). The label is immutable context, not a permission grant. It is
included in the assigned worker's inbox. A roadmap follow-up inherits its
parent's project; a different label supplied at follow-up cannot change it.
Older unlabelled work remains visible under **All work**.

In the Robot Office, **Project view** filters tower workload, assigned seats,
avatar dossiers and recorded handoff replay. It does **not** filter the Owner
run list or Owner decision queue. Choosing a project therefore cannot hide an
approval belonging to another project. Locking the Office clears private
project choices.

On 2026-12-05 the prior process was absent. The normal offline launcher
started build `58ef2ce76298`; the read-only feature probe now advertises
project-label support. The locked live page loaded without JavaScript errors,
and the live ledger checksum was unchanged. No Owner key was read or used, so
the authenticated real-ledger project flow and Owner acceptance are still
unverified. No live keys, permissions, services or ledger records were changed
by this activation check.
The later local-only build `86262190ad1c` also matched source and retained the
same ledger checksum; authenticated project-flow acceptance is still pending.

Validation before live activation:

1. On a fresh disposable server, commission two labelled jobs and one
   Owner-only decision. Filter one project: its floor count and avatar work
   narrow, while the other project's Owner decision stays visible.
2. Verify a commissioned project reaches the assigned seat, that invalid
   labels abort a write, and that roadmap follow-ups inherit the parent label.
3. Check project labels submitted by the Owner forms and the locked/old-server
   feature gate in a real browser.
4. With the Owner's key supplied privately in the UI, repeat the flow on the
   live process with safe temporary work only, verify the ledger backup, and
   obtain Owner acceptance before checking capability 66. The build identity
   has already been matched to the running source.

The free-text label is not a canonical project registry; spelling variants
can split the view. Project identity and cross-project permissions remain
separate future decisions.
