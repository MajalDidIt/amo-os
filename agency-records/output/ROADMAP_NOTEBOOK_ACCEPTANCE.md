# Roadmap Markdown handoff — implementation acceptance

Current state: incomplete. Inspected staged v44 source has no file input in
the roadmap commissioning dialog and no call to the existing attachment
reader in its submit handler. Regular Office orders already use that reader.
No v44 completion or deployment is claimed.

## Required behavior

Reuse notebook-view.js attachment(form), not a new filesystem connector.
Expose one optional reviewed UTF-8 .md excerpt, bounded by the existing
1,600-character limit. The Owner selects it explicitly. No folder grant,
automatic retrieval, raw workbook, or credential import is involved.

## Red/green browser acceptance

1. Against the unmodified candidate, opening an accepted roadmap item's
   commissioning dialog must fail to find the attachment control. Record
   that failure before implementing it.
2. With the control implemented, attach a synthetic note, commission an
   eligible Research follow-up, and verify the exact note in the assigned
   worker's actual notebook download.
3. Give another disposable seat a credential. Its attempt to read that
   assignment notebook must be denied. Do not equate an empty inbox alone
   with a tested direct-read denial.
4. Change an original notebook line and attempt upload: reject it. Append
   only a report to the current download: preserve the original note and
   show the report in the Owner history. Reporting must not advance stage.
5. Race an asynchronous file read with locking or closing the Owner desk.
   No POST may occur after the old form generation loses authority. Block
   duplicate submit while reading and recheck the form generation before
   dispatch. Reset busy state without unlocking an uncertain prior write.
6. Exercise blank, oversized and invalid UTF-8 input; reject locally without
   creating work. Credential-like text must also be rejected server-side.
7. Check 375px layout, keyboard access, ordinary no-attachment commissioning,
   and original-receipt recovery after an uncertain submission.

## Delivery gate

Run the complete package tests, export to a new source ZIP, verify its hash
manifest, and repeat the handoff on an extracted instance with a temporary
ledger. Preserve production files and the live ledger. Record actual observed
results, not only the presence of tests. Do not increment the capability count
until the behavior is verified. No paid inference or VPS change is required.
