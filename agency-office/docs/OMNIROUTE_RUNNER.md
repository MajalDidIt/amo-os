# v48 bounded isolated text rehearsal

Launch with the existing Office Python environment: `python -B runner_preview.py`.
The launcher binds loopback49335 only and uses a private v48 SQLite snapshot;
live8766 and v47 are not modified. It requires the already enrolled Keychain and
workbook credentials; no credentials are distributed in source.

Owner console exposes two single-use demonstration slots: at most ten main text
requests and one separate in-flight Stop request. A restart holds incomplete
work rather than retrying. Completed slots remain spent. Model evidence is
advisory and does not create formal human-QA or Owner approval.

Every dispatch requires an out-of-band operator proof via
`approve_runner_dispatch.py`, after inspecting current actual provider controls.
There is deliberately no browser/API billing-approval endpoint. Do not fabricate
observations or issue proofs without verifying subscription-only conditions.
The proof expires after60seconds and binds the exact pending dispatch. The
gateway's soft account pin is not a hard failover prohibition. Additional or
unverified accounts, paid credits, unknown tier or exhausted quota require HOLD.

Creator Studio supports draft rules and existing route metadata only. Saving a
rule does not grant credentials, tools or execution. All media generation is
prohibited. Do not enter secrets in rule fields.

The local Stop button closes the owned transport and prevents late commits and
future stages; upstream cancellation or quota refunds are not guaranteed.
Private source revision and Design/QA pause state are checked in the same SQLite
transaction as result commit. No database lock is held during network inference.

Run unit checks with `python -B -m unittest discover`. Four pre-existing opt-in
checks remain skipped unless explicitly enabled. Source-only export uses
`owner_export.py --output /absolute/new/archive.zip`; never package private runtime.
