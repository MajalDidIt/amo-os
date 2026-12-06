# Owner Lobby and seat studio

The root page is the Owner Lobby, not the voice console. It presents the
separate 3D office, decision inbox and roadmap. Voice, incident reporting,
local signals and other supported tools remain available in the Workbench.
The foreground uses a light editorial palette with a local architectural
illustration; no network fonts or images are loaded.

## Agency blueprint

Below the Owner decision desk, the Lobby now shows the typed artifact handoff,
the 20-floor source roster, and the current task-level local/manual model gate.
Choosing a floor in the elevator updates the visible seat addresses. Floor 19
shows the same 18 CEO identities that may be invited to a council; floor 20
shows the single Head-Chef identity. The selection can be changed from either
the roster or elevator without issuing a key.

**Download seat inventory** makes a Markdown snapshot of the 217 distinct
source-directory seats and their home floors. It includes no live profile,
credential, assignment, confidential data, or traffic metric. It is a planning
list, not proof that the seats have active operators or provider access. The
routing card describes the source policy for the bounded local text route; it does not
configure a model or change task classifications.

The disposable browser test `test_owner_inventory_browser.js` checked the
floor-19 identity reuse, floor-20 head seat, exact 217-ID unique export, and
375/390/1440px fit. Existing Owner Lobby and elevator browser checks and the
189-test Python suite still passed. The Owner has not yet graded the whole
entrance A+; its broader walkthrough gate remains open.

## Department claim control (staged)

When a server with the new department-state API is running, the unlocked
Owner desk shows a per-department model-claim pause/resume form. It requires a
reason, cancels active claims on pause, preserves review access, and never
starts work on resume. The new build is running locally; the control remains
hidden while the Owner desk is locked and clears if Owner access is denied.
The authenticated real-ledger action has not yet been exercised or accepted
by Amo. See [the exact contract](DEPARTMENT_PAUSE.md) before treating it as an
operational stop.

## Configure a worker

1. On the Lobby, choose the floor and seat in the **Elevator**. Use
   **Visit selected floor** to open that floor and seat in the separate
   3D window. **Floor overview** opens the room without selecting a desk.
   The Tower has a different wayfinding landmark for every floor.
2. To edit without leaving the Lobby, unlock the Owner desk with the
   private launch key and select **Configure selected seat**. The Tower's
   staff register has the same editor after unlocking it independently.
   The floor link contains no launch key.
3. Set a display name and instructions. Select up to five catalog skills
   and optionally write or paste a reviewed **Skill playbook** for each.
   Keep secrets and executable commands out of playbooks. Plugin selections
   in this editor are catalog references.
4. In the Tower, **Focus avatar** isolates that worker with an exact seat
   identifier. **Back to floor** returns from the portrait. If WebGL is
   unavailable, the floor directory and staff register remain usable.
5. **Walkthrough** changes the cutaway to a perspective view of the same
   room. Use **Entry**, **Landmark**, or **Workstations**, then **Back to
   floor map**. Your selected desk stays selected. It works by keyboard,
   uses no remote media, and honors reduced motion.

Seat records are private to the local ledger and versioned by seat. Local
Qwen gets the worker's saved instructions, selected skill descriptions and
Owner-authored playbooks as context on subsequent work. Playbooks allow up
to 1,500 characters per selected skill and 3,500 total. Removing a skill
removes its playbook when saved; the original Codex skill is not edited.
The managed runner logs the setup revision
it received at claim time. Neither raw skill code nor third-party scripts
are loaded into the runner. A save does not alter credentials, the assigned
work, the owner's permissions or QA requirements.

## Plugin boundary

The picker reads manifest metadata from the Codex plugin cache on this Mac.
This is not a connection audit: entries may be cached, uninstalled in the
current session, disconnected, or unsupported by Amo Office. Attaching one
records a reference for that seat. It does **not** export ChatGPT or Codex
credentials, connect an account, enable plugin tools, or give the local
runner access to Gmail, Figma, GitHub or another service. A real integration
needs a local adapter and separately scoped owner authorization. The
supported local runner does not run arbitrary tools. [Graphify relationships](LOCAL_CONNECTORS.md)
is a separate runnable local adapter, granted explicitly under **Configure seat**.

## Evidence

The browser walkthrough exercises the main landing page at 375, 390, 768
and 1440 px, keyboard unlock, direct Lobby-to-seat navigation, all 20
landmark names, different 3D portraits and persisted seat preferences.
The WebGL-disabled walkthrough verified keyboard floor navigation and seat
setup at 375 px. A disposable managed Qwen run followed a saved skill
playbook and handed over an artifact with its exact setup revision.
No live seat keys or profiles were created during these checks.
