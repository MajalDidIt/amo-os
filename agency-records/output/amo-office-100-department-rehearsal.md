# Amo Office — 100-department rehearsal

Source: verified v26 archive, unpacked into a disposable folder. The original 18 department entries were retained in order; 82 synthetic labels, `Scale Test 019` through `Scale Test 100`, were appended **only to the extracted copy's** `departments.json`. The app ran using the sandboxed `browser_fixture.py` listener on loopback port 8767 with a temporary ledger and empty profile. No seat keys or provider keys were issued.

| Surface | Observed | Result |
|---|---|---|
| Static department configuration | HTTP serves exactly 100 departments | Pass |
| Owner directory API | 1,201 distinct IDs: 12 per department and one Head-Chef; every credential status was `not issued` | Pass |
| Owner assignment lookup | Worker 10 assignments in departments 099 and 100 each list only their respective seat ID | Pass for these two worker cases; not an authenticated seat-isolation audit |
| Unfiltered Owner search | 984 matches for `scale test`, all 984 unique across 12-result pages | Pass |
| Owner search filtered to floor 100 | Zero results for `scale test`; expected 12 if the added department is mapped to that floor | Fail |
| Lobby elevator | 20 entries, unchanged from the original hard-coded list | Fail |
| Robot Office directory | 20 entries; top entry is `20 Scale Test 020`, not Head-Chef; the two meeting rooms are absent from this directory | Fail |

## Reproduce the split

1. Extract the v26 archive into an empty folder. Append the 82 labels above to the copied JSON array, keeping the original 18 in order.
2. With the existing Python 3.12 and no added dependencies, start `browser_fixture.py` from the copied folder with the packaged `offline.sb` and an empty disposable profile. Use the fixed fixture Owner principal documented in that script only on port 8767.
3. Use the Owner-only `agent-directory` action. Check the unique count and that all statuses are `not issued`. Open a synthetic `tower-start` on worker 10 of each of departments 099 and 100, then inspect `assigned_seats` from the `list` action. No seat login is needed for this check.
4. Open the copied lobby and Robot Office in a browser. Count `#elevator-floor option` and `#directory button`; inspect the top directory entry. Use `searchDesk` with the returned roster to count unique `scale test` results across offsets in increments of 12 and then apply floor filter 100.
5. Stop the disposable fixture. Do not copy the synthetic roster or ledger to the live Office.

## Repair boundary

Keep the current physical floors 1–18 and the two meeting-room addresses at 19 and 20 stable. Use one validated configuration for membership and floor lookup across the API, lobby, tower directory and search. Treat appearance presets separately from membership; lack of a custom interior must not make a valid department disappear. A backend roster count alone does not close gates 91 or 92. A passing reassessment must preserve existing seat IDs and meeting links, identify each additional department in the applicable directory, and prove lookup, scoping and pagination at the 100-department scale without changing the live organization.
