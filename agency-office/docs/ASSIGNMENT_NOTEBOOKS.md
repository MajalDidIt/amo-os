# Assignment Markdown notebooks

## Owner: share one selected note

In the Robot Office, unlock the Owner console. When commissioning a profile
or a department deliverable, select **Approved Markdown note**. Choose one
UTF-8 `.md` file with at most 1,600 characters. The office copies the note
into this assignment; it never edits the original file or indexes its folder.
Only share information the writer and subsequent reviewers may read.
Credential-like text is rejected, but the pattern scan is not a comprehensive
privacy review. Do not include passwords, API keys or private client records.

## Worker: read, work, report

1. Open the seat workspace with the assigned seat's local credential.
2. Expand **Assignment notebook**, then **Download .md**.
3. Read the brief, approved sources, current artifact and previous reports.
   The file is a snapshot, not an instruction to acquire more permissions.
4. Append findings under **My new report**, leaving everything above unchanged.
5. Select the edited file and choose **Append my report**.
6. Submit the actual deliverable through its normal artifact form or managed
   worker runner. Filing a notebook report does not advance or approve the job.

The report is attributed to the authenticated seat and stage. The Owner sees
it in the dossier, and the next eligible reviewer can download it after the
handoff. Another worker cannot read this assignment just by knowing its ID.
After handoff, the former writer loses endpoint access. Stop rejects later
reports. Already downloaded files cannot be remotely revoked: store them
privately and manage copies yourself.

Reports are append-only, up to 1,200 characters each and 30 per assignment.
A changed notebook or stale assignment requires a fresh download. During an
active managed execution claim, reports cannot be appended. A completed
managed worker artifact includes its model, elapsed time, output-token count
when reported, and exact artifact version in the notebook.

The local model receives the Owner note and excerpts of the last two reports,
not the entire history: each report excerpt is limited to 450 characters
and marked if shortened. The full history remains in the notebook and Owner
dossier. Reports are reference data, not new authority.

## Local API

`POST /api/agents/v1/notebook` uses the ordinary seat bearer header and a
JSON object with `id`, `revision`, and `operation`.

- `read` returns `filename`, `markdown` and `base`.
- `report` adds `base` from the current read and a `report` string.
  The response names the report number and unchanged stage.

No arbitrary file paths, shell commands, external services or raw provider
credentials are accepted. This is assignment communication, not shared-drive
access. Source Markdown is displayed as inert text.

## Acceptance evidence

`test_agent_http.py` checks a real local HTTP handoff, denial to another seat,
stale/repeated report rejection, credential-like text rejection and Stop.
`test_notebook_browser.js` downloads an actual file, rejects modification
of the brief, imports an appended report and opens the correct assignment
from the avatar. Tests use an isolated ledger on port 8767.
