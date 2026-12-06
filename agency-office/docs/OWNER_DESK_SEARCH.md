# Find a worker or a delivered artifact

The Owner desk searches its loaded Office snapshot. It does not crawl your
folders, send a prompt to a model, or contact a provider. The same Owner
unlock used for your inbox controls this search.

## Use it

1. Open the lobby, enter the current private launch key and refresh the inbox.
2. Pending decisions appear first. Under them, use **Find office work**.
3. Enter an exact seat ID such as `research/worker-2`, a saved display name,
   an assignment ID, words from its brief, or text in its current artifact.
   Persian text is supported. Filter by home floor or by seats/work.
4. Open a result. It opens the separate Office window at the worker or exact
   assignment dossier. That window requires its own Owner unlock for private
   work; no key is placed in its URL.

Results load in groups of 12. Changing the query or filters resets the page.
An empty query does not list private records. Erasing/changing the launch key
clears the snapshot and search immediately. A failed inbox refresh clears it;
refresh again once the local app is available.

## What the result means

- Seat results show the home floor and role; a CEO is not duplicated as a
  second identity because it is eligible for a floor 19 meeting.
- Work results show the current stage and, when available, artifact version.
  Searching a name does not prove that the worker generated any work.
- Search is an explicit snapshot, not live monitoring. The timestamp is the
  successful load time, not the last time the server or worker was active.
- Briefs and current artifacts are indexed; old artifact versions, raw source
  packet bodies, notes and credentials are not search inputs. Historical
  artifacts remain available through their normal dossier controls.
- Existing Owner decisions stay above search and are not filtered by it.
  A floor filter means department/home floor, not a project or a meeting room.
- Results may contain private information already visible to the Owner.
  Keep the dashboard private. Search does not expand any seat's authority.

## Verification

Run `node test_desk_search.mjs`. For the browser, launch the existing
`browser_fixture.py` using the project's Python environment on port 8767,
then run `test_desk_search_browser.js` in Playwright against that disposable
ledger. Start a fresh fixture for a repeat. The companion
`test_desk_search_refresh_browser.js` checks pagination, query reset,
connection failure and recovery. No real Owner key or provider is needed.

Acceptance: exact worker and work IDs resolve; current Persian artifact
text resolves to the same dossier; queue ordering and contents remain
independent; 390px layout does not overflow; lock and failed refresh remove
the private search state; reconnect can load it again.
