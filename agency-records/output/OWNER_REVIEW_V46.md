# Your first management-layer review

Use the isolated preview, not the live Office on port 8766.
Current preview: http://127.0.0.1:49333/office.html?floor=20
Demo-only launch key: `disposable-browser-owner`.
This temporary preview ends when its process stops. The link is not a permanent
installation or remote deployment. All records are scripted synthetic examples;
no workers or models produced these examples and no seat keys were issued.

## First: understand the three different kinds of access

| Item | What it does | What it does not do |
| --- | --- | --- |
| Seat ID, such as office/portfolio-delivery | Identifies the accountable role and its scoped inbox | Does not authenticate anyone or select a model |
| Office seat key | Authenticates to permitted local Office operations | Does not authorize provider models, spending, publishing or access changes |
| Model-provider credential | Authenticates inference requests to a separately approved provider | Does not make the model an Owner or grant Office actions |

None of these should be pasted into a worker's Markdown brief. A reporting
relationship must not silently copy another role's data or credentials.

## Exercise 1 — inspect, do not approve yet

1. On floor 20, select Delivery, Growth, Operations, then Head Chef. Check that
   each selected role has its own identity and a separate workstation.
2. Open the Office console using the demo key. Find **Portfolio coordination**.
3. Find the same-portfolio example. Its coordinator should be Delivery, with
   Design and Web Dev listed. It should still be awaiting coordination, not
   pretending a real manager has worked.
4. Find the cross-portfolio example. Read both **Synthetic Delivery position**
   and **Synthetic Growth position** before the **Synthetic strategy
   recommendation**. Check that disagreement is visible rather than erased.
5. Find the publishing example. Its coordinator should be Amo and its state
   Owner review. The requested publication must not have happened.

Pass: you can explain why the three examples go to different reviewers. If a
label suggests a real model produced these scripted notes, report that defect.

## Exercise 2 — record a decision without launching anything

Only in the synthetic cross-portfolio example, enter an Owner coordination note:
“Planning example accepted; no execution or spending authorized.” Select
**Record planning decision**. It should become Resolved while preserving both
manager positions and Head Chef's recommendation.

Then inspect its source assignment. It must not be automatically launched,
closed, published, or moved forward merely because coordination was resolved.
A planning resolution and an executable task are different records.

Pass: you can locate the original evidence, the recommendation, your decision,
and the unchanged source. A success message alone is insufficient proof.

## Exercise 3 — stop coordination

In the pending same-portfolio example, enter “Stop this synthetic coordination
exercise” in **Owner coordination note**, then select **Stop coordination**.
The case should show Stopped and retain the evidence and reason.

This stops that coordination case, not every unrelated source task. To stop the
underlying assignment, use that assignment's **Stop run** control. Stopping a
source also invalidates pending coordination recommendations. Neither action
proves immediate termination of work in an external model backend.

Pass: you can identify exactly what stopped and what did not. Do not issue keys
or start model runs merely to complete this Owner review.

## What to report back

- **Layout:** can you distinguish the four strategy roles and read their labels?
- **Handoff:** can you follow evidence → managers → Head Chef → Owner?
- **Control:** was it clear whether you were stopping a case or its source?
- **Defects:** name the screen, action, expected result and observed result.

Example: “Growth selection shows Delivery's ID” is actionable; “make it A+”
alone does not identify which interaction failed. You do not have to accept a
design just because its automated tests passed.

This review does not authorize live deployment, API activation, spending,
publishing, new permissions or changes to the occupied floors. The broader
100-capability and live-acceptance gates remain open.
