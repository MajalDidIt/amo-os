# Staged v44 notebook verification

Candidate build: ea0fff661877. Checks used a synthetic seeded ledger at
loopback port 52593, not the live Office on 8766.

- 375px roadmap commissioning retained the exact selected Markdown note.
- Task-level routing remained manual-only for the declared long-document need;
  commissioning started no model.
- Assigned Research worker read returned HTTP 200; an unrelated Research worker's
  direct notebook read returned HTTP 403.
- Appending the first report kept the assignment at Worker; reusing the old
  notebook base was rejected with HTTP 400.
- Browser downloaded the actual .md file and checked that it included the note.
  Uploading an altered original was refused. Uploading the unchanged original
  plus an appended report saved report 2 and left the stage at Worker.

- Lock-during-file-read: a fresh synthetic instance on port 53064 paused
  File.arrayBuffer deterministically, cleared the Owner key via its input
  event, then resumed the read. The dialog closed, no commissioning POST
  was observed, and an independent ledger read found zero new follow-ups.

- Boundary checks in the disposable browser attempted blank, oversized,
  invalid UTF-8 and synthetic credential-like attachments. The form remained
  open with an error and an independent ledger query found no follow-up order.
- Exported amo-office-roadmap-notebook-v44-source.zip with 222 approved files.
  ZIP integrity passed; SHA-256:
  b6a9f9cfca0ad4d1d8721794364af3caf3ddd3e9840a54bba63a1821f4d2386c.
  Fresh full regression: 223 Python tests, three skipped; six Node checks passed.

- Fresh package extraction passed its complete SHA-256 manifest and booted
  build ea0fff661877 on disposable port 53403. The 375px commissioning test
  passed again against that instance, including exact note persistence and
  manual-only routing. The Owner work dossier displayed the exact selected note.

- Extracted package Owner history displayed the assigned Research worker's
  report after refresh; the order remained Worker.
- The existing complete roadmap browser regression passed on a fresh staged
  instance (53982): no-attachment commissioning, uncertain-receipt recovery,
  dependency holds, returned v1, accepted v2, version-linked release, and
  layout at 1440/768/390/375px. No model launched automatically.

Scope limitation: not every boundary test was rerun on the extracted ZIP;
the extracted smoke and staged full regression are separate evidence. This is not a
complete release or an additional accepted capability. No gateway key was used.
