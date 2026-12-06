# Recorded handoff replay

The Office tower now has a **Building traffic / recorded only** panel. Unlock
the Owner station, refresh the ledger, and choose **Play recorded handoff**.
The tower shows a highlighted path and a moving marker. **Pause recorded
handoff** freezes its position; **Next record** cycles through the newest 20
eligible records. Reduced-motion mode shows the destination without animation.
Locking the Owner station clears the route and record details.

Only timestamped, trail-indexed ledger transitions with both endpoints on
known tower desks can replay. The mapped desks include a department Worker,
Observer, Manager and CEO, independent QA on the QA floor, the Consultant Room
on floor 19, and Head-Chef Engine on floor 20. Commissioning, Owner review,
closure and historical notes without enough endpoint evidence remain in the
text handoff timeline rather than being animated as a guessed route.

Verification: `node test_handoff_motion.mjs` checks ledger linkage and floor
mapping. `test_handoff_motion_browser.js` uses a disposable real ledger to
record a Worker → Observer transition, observes tower progress and pause,
tests lock clearing and reduced motion. Existing timeline, workload and Office
keyboard regressions also ran. The live loopback Office loaded the new locked
panel with no browser error; its private authenticated replay was **not**
tested against the live Owner ledger. The running process retains its startup
build ID until a controlled restart; no restart or key rotation was done for
this browser-only addition.
