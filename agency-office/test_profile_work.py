import tempfile
import unittest
from pathlib import Path

from office import desk


class ProfileWorkTests(unittest.TestCase):
    def setUp(self):
        state = self.enterContext(tempfile.TemporaryDirectory())
        self.path = Path(state) / "ledger"
        self.work = self.issue("design/worker-1")
        self.observer = self.issue("design/observer")
        self.qa = self.issue("qa/worker-3")
        self.other_qa = self.issue("qa/worker-4")
        self.ceo = self.issue("design/ceo")
        self.head = self.issue("office/head-chef")
        self.run = self.owner("profile-start", design_seat=1, qa_seat=3,
                              brief="Draft a coworker profile",
                              name="Nova", profile_role="Design specialist")
        self.artifact = dict(name="Nova", role="Design specialist", summary="Turns briefs into interface drafts.",
                             next_step="Send an interface draft for independent review.")

    def owner(self, action, **data):
        return desk(dict(action=action, **data), self.path)

    def issue(self, seat):
        return self.owner("agent-issue", seat_id=seat)["token"]

    def inbox(self, token):
        return desk(dict(action="agent-inbox"), self.path, agent_token=token)["assignments"]

    def decide(self, token, run, decision="advance", **extra):
        return desk(dict(action="agent-decision", id=run["id"], revision=run["revision"],
                         decision=decision, note="Reviewed the profile against the brief.", **extra),
                    self.path, agent_token=token)

    def submit(self, artifact=None):
        proposal = self.decide(self.work, self.inbox(self.work)[0], artifact=artifact or self.artifact)
        observer_inbox = self.inbox(self.observer)[0]
        self.assertEqual(proposal["artifact"]["version"], observer_inbox["artifact"]["version"])
        return self.decide(self.observer, observer_inbox, artifact_version=proposal["artifact"]["version"])

    def test_scoped_profile_flows_to_independent_qa_and_then_owner(self):
        proposal = self.submit()
        self.assertEqual(proposal["status"], "Independent QA")
        self.assertFalse(self.inbox(self.work))
        self.assertFalse(self.inbox(self.other_qa))
        reviewed = self.inbox(self.qa)[0]
        self.assertEqual(reviewed["artifact"]["content"], self.artifact)
        self.assertEqual(reviewed["artifact"]["number"], 1)
        self.assertEqual(reviewed["profile_facts"]["name"], "Nova")
        self.assertNotIn("trail", reviewed)
        updated = self.decide(self.qa, reviewed, artifact_version=reviewed["artifact"]["version"])
        self.assertEqual(updated["status"], "Section CEO")
        self.assertTrue(updated["qa_review"]["passed"])
        self.assertEqual(updated["qa_review"]["actor"], "qa/worker-3")
        self.assertEqual(self.decide(self.ceo, self.inbox(self.ceo)[0])["status"], "Consultant Room")
        self.owner("tower-next", id=updated["id"], stage="Consultant Room", note="Council minutes.")
        self.assertEqual(self.decide(self.head, self.inbox(self.head)[0])["status"], "Owner review")
        done = self.owner("tower-next", id=updated["id"], stage="Owner review", note="Owner accepts.")
        self.assertEqual(done["status"], "Closed")

    def test_portfolio_policy_routine_skips_council_and_head_but_not_qa(self):
        self.owner('stop',id=self.run['id'],note='Replace with a versioned candidate test.')
        self.run=self.owner('profile-start',design_seat=1,qa_seat=3,
                            brief='Routine profile',name='Nova',profile_role='Design specialist',
                            coordination_policy='portfolio-v1')
        proposal=self.submit()
        self.assertEqual(proposal['status'],'Independent QA')
        reviewed=self.inbox(self.qa)[0]
        self.decide(self.qa,reviewed,artifact_version=reviewed['artifact']['version'])
        result=self.decide(self.ceo,self.inbox(self.ceo)[0])
        self.assertEqual(result['status'],'Owner review')
        self.assertFalse(self.inbox(self.head))

    def test_wrong_profile_facts_cannot_pass_even_after_observer_forward(self):
        wrong = dict(self.artifact, role="Publisher")
        v1 = self.submit(wrong)
        with self.assertRaisesRegex(ValueError, "source facts"):
            self.decide(self.qa, v1, artifact_version=v1["artifact"]["version"])
        self.assertFalse(self.inbox(self.ceo))
        returned = self.decide(self.qa, v1, decision="return", artifact_version=v1["artifact"]["version"])
        self.assertFalse(returned["qa_review"]["passed"])
        with self.assertRaisesRegex(ValueError, "change"):
            self.decide(self.work, self.inbox(self.work)[0], artifact=wrong)
        v2 = self.submit()
        self.assertEqual(v2["artifact"]["number"], 2)
        with self.assertRaisesRegex(ValueError, "version"):
            self.decide(self.qa, v2, artifact_version=v1["artifact"]["version"])
        self.decide(self.qa, v2, artifact_version=v2["artifact"]["version"])
        saved = self.owner("list")["runs"][0]
        self.assertEqual([x["content"]["role"] for x in saved["profile_versions"]],
                         ["Publisher", "Design specialist"])
        self.assertEqual([x["passed"] for x in saved["profile_reviews"]], [False, True])

    def test_profile_writer_cannot_advance_without_a_valid_artifact(self):
        worker_task = self.inbox(self.work)[0]
        for data in ({}, {"artifact": {"name": "Nova"}}, {"artifact": dict(self.artifact, shell="bad")}):
            with self.assertRaises(ValueError):
                self.decide(self.work, worker_task, **data)
        with self.assertRaises(ValueError):
            self.owner("tower-next", id=self.run["id"], stage="Worker", note="Skip profile")
        self.assertEqual(self.inbox(self.work)[0]["revision"], worker_task["revision"])

    def test_tester_lab_requires_evidence_from_this_version_and_preserves_return(self):
        self.owner("stop", id=self.run["id"])
        self.owner("profile-start", design_seat=1, qa_seat=3, brief="Introduce Nova.",
                   name="Nova", profile_role="Design specialist", tester_lens="persian-reader")
        v1 = self.submit()
        self.assertEqual(v1.get("tester_lab", {}).get("lens"), "persian-reader")
        first = v1["artifact"]["version"]
        record = dict(outcome="clear", quote="independent review", observation="The action is explicit.")
        for extra in ({}, {"tester_result":record}, {"tester_result":dict(record, quote="invented")}):
            with self.assertRaises(ValueError):
                self.decide(self.qa, v1, artifact_version=first, **extra)
        returned = self.decide(self.qa, v1, decision="return", artifact_version=first,
                               tester_result=dict(record, outcome="friction", observation="The next step is in English."))
        self.assertEqual(returned["qa_review"]["tester_result"]["quote"], "independent review")
        fixed = self.submit(dict(self.artifact, next_step="پیش‌نویس را برای بازبینی بفرستید."))
        second = fixed["artifact"]["version"]
        clear = dict(outcome="clear", quote="برای بازبینی", observation="The reader has a Persian instruction.")
        with self.assertRaises(ValueError):
            self.decide(self.qa, fixed, artifact_version=first, tester_result=clear)
        self.decide(self.qa, fixed, artifact_version=second, tester_result=clear)
        saved = self.owner("list")["runs"][0]
        self.assertEqual([(r["version"],r["tester_result"]["outcome"]) for r in saved["profile_reviews"]],
                         [(first,"friction"),(second,"clear")])

    def test_lab_does_not_accept_unknown_owner_lens(self):
        with self.assertRaises(ValueError):
            self.owner("profile-start", design_seat=1, qa_seat=3, name="Nova", profile_role="Writer",
                       brief="Draft a profile.", tester_lens="measure-real-clicks")

    def test_tester_pass_needs_clear_current_quote_but_does_not_override_source_checks(self):
        self.owner("stop", id=self.run["id"])
        self.owner("profile-start", design_seat=1, qa_seat=3, name="Nova", profile_role="Design specialist",
                   brief="Make next steps clear.", tester_lens="first-visit")
        for role, cases in [
                ("Unapproved", [("clear","independent review")]),
                ("Design specialist", [("clear","not in this profile"), ("friction","independent review"),
                                       ("inconclusive","independent review")])]:
            v = self.submit(dict(self.artifact,role=role))
            version = v["artifact"]["version"]
            for outcome, quote in cases:
                with self.assertRaises(ValueError):
                    self.decide(self.qa,v,artifact_version=version,tester_result=dict(outcome=outcome, quote=quote,
                                observation="Checked next step from this version."))
            self.decide(self.qa, v, decision="return", artifact_version=version, tester_result=dict(outcome="friction",
                        quote="independent review", observation="Who reviews is not clear."))

    def test_local_qa_adviser_sees_pinned_lens_and_cannot_submit_it(self):
        import json
        from seat_runner import run_once
        self.owner("stop", id=self.run["id"])
        self.owner("profile-start", design_seat=1, qa_seat=3, name="Nova", profile_role="Design specialist",
                   brief="Make next steps clear.", tester_lens="first-visit")
        pending = self.submit()
        def scoped(route):
            self.assertEqual(route, "inbox")
            return desk(dict(action="agent-inbox"),self.path,agent_token=self.qa)
        def adviser(messages):
            packet=json.loads(messages[-1]["content"])
            self.assertEqual(packet.get("tester_lab",{}).get("lens"),"first-visit")
            self.assertEqual(packet["artifact"]["version"],pending["artifact"]["version"])
            self.assertNotIn("actor",packet["artifact"])  # submitter is not the profile subject
            self.assertEqual(packet["source_checks"],{"name":True,"role":True})
            return "A new reader may not know who the reviewer is."
        _,receipt=run_once(scoped,adviser,pending["id"])
        self.assertIsNone(receipt)
        with self.assertRaises(ValueError):
            run_once(scoped,adviser,pending["id"],submit=True)
        self.assertEqual(self.inbox(self.qa)[0]["revision"],pending["revision"])

    def test_qa_model_receives_content_and_version_without_submitter_metadata(self):
        import json
        from seat_runner import run_once
        pending = self.submit()
        def scoped(route):
            self.assertEqual(route, "inbox")
            return desk(dict(action="agent-inbox"), self.path, agent_token=self.qa)
        def adviser(messages,schema=None):
            packet = json.loads(messages[-1]["content"])
            artifact = packet["artifact"]
            self.assertEqual(set(artifact), {"content", "version", "number"})
            self.assertEqual(artifact["content"], self.artifact)
            self.assertEqual(artifact["version"], pending["artifact"]["version"])
            return '{"findings":[]}'
        self.assertIsNone(run_once(scoped, adviser, pending["id"],experimental_profile_qa=True)[1])

    def test_stop_blocks_review_from_exact_assigned_qa_seat(self):
        reviewed = self.submit()
        with self.assertRaises(PermissionError):
            self.decide(self.other_qa, reviewed, artifact_version=reviewed["artifact"]["version"])
        self.owner("stop", id=self.run["id"])
        self.assertFalse(self.inbox(self.qa))
        with self.assertRaises(PermissionError):
            self.decide(self.qa, reviewed, artifact_version=reviewed["artifact"]["version"])
