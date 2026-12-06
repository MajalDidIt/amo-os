# Office accessibility audit — first pass

Capability 79 remains **open**. Browser keyboard and accessibility-role tests
are useful evidence, but they are not a VoiceOver or other screen-reader review
of every critical workflow.

| Critical path | Verified in disposable browser | Still required |
|---|---|---|
| Owner entrance → unlock → decision inbox | Labeled key and status; Owner decision articles now identify job and brief (`test_owner_decision_article_name_browser.js`) | VoiceOver reading order, dynamic announcement, first decision navigation, unauthorized/recovery flow |
| 20-floor directory → Owner station | First Tab exposes a visible skip link, Enter focuses the Owner station (`test_office_skip_link_browser.js`); floor buttons and walkthrough have keyboard checks (`test_walkthrough_browser.js`) | VoiceOver floor/seat orientation, 3D fallback equivalence, floor 19 specialist and floor 20 roadmap navigation |
| Office unlock → local work → Stop | Unlock focuses Refresh; disconnect moves focus to the visible key; Stop focuses the updated run (`test_office_keyboard_focus_browser.js`, `test_office_decision_focus_browser.js`) | VoiceOver announcement of the Stop receipt, independent review and high-risk approval dialogs |
| Seat unlock → assignment → handoff → lock | Unlock focuses the seat heading; handoff focuses the receipt; lock or rejected key focuses login (`test_seat_keyboard_focus_browser.js`, `test_seat_handoff_focus_browser.js`) | VoiceOver artifact fields, QA finding/return, council contribution and receipt recovery |
| Run navigation | Owner and Seat run articles have accessible names (`test_run_article_name_browser.js`); shared state labels are visible and text-based | Screen-reader landmark/article navigation with several similar runs and long Persian text |

Manual acceptance before checking capability 79: test the current live build
with VoiceOver in Safari and at least one other browser, keyboard-only with no
pointer, 200% zoom and narrow viewport. For each critical path, confirm the
focus order, control names, state announcements, error recovery, and return of
focus after a dialog or removed card. Use a disposable ledger for action tests;
do not issue live seat keys or perform a real high-risk approval. Record the
browser, macOS version, exact task, observed announcement, and pass/fail for
each path. Automated checks alone are not a pass.
