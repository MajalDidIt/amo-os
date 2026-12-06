import tempfile
import unittest
from pathlib import Path

from office import desk


class CouncilWorkTests(unittest.TestCase):
    def setUp(self):
        state = self.enterContext(tempfile.TemporaryDirectory())
        self.path = Path(state) / "ledger"
        ids = ("design/worker-1", "design/observer", "qa/worker-3",
               "design/ceo", "qa/ceo", "research/ceo", "office/head-chef")
        self.keys = {i: self.owner("agent-issue", seat_id=i)["token"] for i in ids}
        self.run = self.owner("profile-start", design_seat=1, qa_seat=3,
                              brief="Draft a coworker profile", name="Nova",
                              profile_role="Design specialist", council={
                                  "question":"Should the reviewed profile be adopted internally?",
                                  "departments":["Design", "QA"]})
        self.send("design/worker-1", artifact={"name":"Nova","role":"Design specialist",
                  "summary":"Drafts interfaces.", "next_step":"Compare to the approved brief."})
        for seat in ("design/observer","qa/worker-3"):
            self.send(seat, artifact_version=self.inbox(seat)[0]["artifact"]["version"])
        self.send("design/ceo", note="Request a decision on the internal pilot.")

    def owner(self, action, **data):
        return desk(dict(action=action, **data), self.path)

    def inbox(self, seat):
        return desk({"action":"agent-inbox"}, self.path, agent_token=self.keys[seat])["assignments"]

    def send(self, seat, decision="advance", note="Checked against the approved brief.", packet=None, **extra):
        task = self.inbox(seat)[0] if packet is None else packet
        return desk(dict(action="agent-decision", id=task["id"], revision=task["revision"],
                         decision=decision, note=note, **extra), self.path, agent_token=self.keys[seat])

    def record(self, **args):
        return self.owner("tower-next", id=self.run["id"], stage="Consultant Room", note="Scope the pilot.", **args)

    def vote(self, seat, decision="endorse", **extra):
        packet = self.inbox(seat)[0]
        fields = {"artifact_version":packet["artifact"]["version"], **extra}
        return self.send(seat, decision, packet=packet, **fields)

    def test_only_invited_ceos_can_contribute_current_artifact(self):
        task = self.inbox("design/ceo")[0]
        self.assertEqual(task["council"]["question"], "Should the reviewed profile be adopted internally?")
        self.assertEqual(task["council"]["artifact_version"], task["artifact"]["version"])
        self.assertEqual(self.inbox("research/ceo"), [])
        self.assertEqual(self.inbox("qa/worker-3"), [])
        with self.assertRaises(PermissionError):
            self.send("research/ceo", "endorse", packet=task, artifact_version=task["artifact"]["version"])
        with self.assertRaises(ValueError):
            self.vote("design/ceo", artifact_version="older-artifact")
        with self.assertRaises(ValueError):
            self.send("design/ceo", packet=task)
        self.vote("design/ceo", "comment")
        other = self.inbox("qa/ceo")[0]["council"]
        self.assertEqual((other["contributions"][0]["actor"], other["contributions"][0]["stance"]),
                         ("design/ceo", "comment"))
        with self.assertRaisesRegex(ValueError, "changed"):
            self.send("qa/ceo", "endorse", packet=task, artifact_version=task["artifact"]["version"])
        self.assertEqual(self.inbox("qa/ceo")[0]["council"]["positions"], {})

    def test_council_requires_quorum_and_preserves_dissent_in_the_owner_packet(self):
        self.vote("design/ceo")
        with self.assertRaisesRegex(ValueError, "Waiting"):
            self.record()
        self.vote("qa/ceo", "dissent", note="The pilot must be limited to Design.")
        with self.assertRaisesRegex(ValueError, "Acknowledge"):
            self.record()
        self.record(acknowledge_dissent=True)
        head = self.inbox("office/head-chef")[0]
        self.assertEqual(head["council"]["positions"]["QA"]["note"],"The pilot must be limited to Design.")
        with self.assertRaises(ValueError):
            self.send("office/head-chef", packet=head)
        bad = [{"department":"Research","title":"Add scope","acceptance":"Check it."}]
        with self.assertRaises(ValueError):
            self.send("office/head-chef", packet=head, roadmap=bad)
        roadmap = [{"department":"Design","title":"Pilot the profile","acceptance":"Compare the displayed fields with the approved brief."}]
        self.send("office/head-chef", packet=head, note="Run a Design-only pilot.", roadmap=roadmap)
        waiting = self.owner("list")["runs"][0]
        self.assertEqual(waiting["status"],"Owner review")
        self.assertNotIn("accepted_roadmap", waiting)
        accepted = self.owner("tower-next", id=self.run["id"], stage="Owner review", note="Approve planning only.")
        self.assertEqual(accepted["accepted_roadmap"][0]["status"],"Planned")
        self.assertEqual(accepted["accepted_roadmap"][0]["title"],"Pilot the profile")
        self.assertEqual(accepted["accepted_roadmap"][0]["artifact_version"],head["artifact"]["version"])
        self.assertEqual(len(self.owner("list")["runs"]),1)

    def test_stop_withdraws_agenda_and_blocks_late_votes(self):
        packet = self.inbox("qa/ceo")[0]
        self.owner("stop", id=self.run["id"])
        self.assertEqual(self.inbox("qa/ceo"), [])
        with self.assertRaises(PermissionError):
            self.send("qa/ceo", "endorse", packet=packet, artifact_version=packet["artifact"]["version"])

    def test_return_preserves_old_round_but_requires_new_positions(self):
        self.vote("design/ceo")
        self.vote("qa/ceo")
        self.record()
        self.send("office/head-chef", "return", note="Clarify next step.")
        self.send("design/worker-1", artifact={"name":"Nova","role":"Design specialist",
                  "summary":"Drafts interfaces.","next_step":"Check the next interface draft with QA."})
        for seat in ("design/observer","qa/worker-3"):
            self.send(seat,artifact_version=self.inbox(seat)[0]["artifact"]["version"])
        new = self.send("design/ceo")
        self.assertEqual(new["council"]["round"], 2)
        self.assertEqual(new["council"]["positions"], {})
        self.assertEqual(len(self.owner("list")["runs"][0]["council_rounds"][0]["positions"]),2)
