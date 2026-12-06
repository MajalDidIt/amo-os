# Amo Office v39 — browser and backend release consistency

- Candidate build: `8dd1d4424e54`. Source export:
  `amo-office-pinned-build-v39-source.zip`.
- Archive SHA-256: `0a0c6af5c136be7a9896d74c004c627874fba5e9dd31ced49647ff938eb53302`.
  The ZIP integrity check and hashes for all 220 manifest entries passed.
- The backend now captures allowlisted browser assets at startup and hashes
  the exact same bytes it serves. An edit in a disposable extracted tree
  reproduced the original same-build/different-asset bug before the fix;
  after the fix, GET and HEAD continued to describe the startup asset.
- Independent package check: all 45 HTTP asset URLs (44 distinct files)
  matched their archive SHA-256 and carried the running build header.
  The server ran on loopback with a disposable ledger and an outbound
  sandbox policy. The 220-test Python run had 3 skips; six Node checks passed.
- Browser check: the Owner lobby opened its decision inbox at five viewport
  widths, and the Robot Office opened separately. Stopping a synthetic Design
  order through that Office moved it to Stopped. After a reload, opening its
  history exposed the exact saved reason, also confirmed in the fixture ledger.
- The live installation on port 8766 was not restarted. Its ledger checksum
  and process were unchanged. It still runs the older build; do not describe
  the candidate’s asset guarantee as already live there.
- No production data, provider or seat credentials, or permissions were
  modified. In-memory assets do not pin model weights, generated audio,
  live data, or modules an external process starts later. Reopen browser
  tabs after a planned upgrade so older pages are not re-used.
