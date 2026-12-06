import tempfile
import unittest
import hashlib
import json
from pathlib import Path
from unittest.mock import patch

from office import desk
from department_work import CONTRACTS, contrast_ratio, checks


CASES = {
    "research-source": ("Research",
        dict(subject="Local onboarding", source_title="March notes", source_date="2026-03-01",
             source_text="The local setup has three owner-controlled steps."),
        dict(source_title="March notes", source_date="2026-03-01",
             excerpt="three owner-controlled steps", claim="The setup has three steps.",
             limitation="Only one source was provided."), "excerpt","No review is required."),
    "web-preview": ("Web Dev",dict(subject="Intake preview", headline="Local intake", action_label="See details"),
        dict(headline="Local intake", intro="Collect approved work.", action_label="See details",
             sections=["Enter a brief.","Review it before submitting."]),
        "headline","Public payment collection"),
    "marketing-draft": ("Marketing",dict(subject="Launch copy", audience="Internal staff", approved_claim="Runs locally"),
        dict(audience="Internal staff", claim="Runs locally", copy="Runs locally. Read the internal guide.",
             verify="Check the restriction with QA."),"claim","Guaranteed to run on all devices"),
    "content-plan": ("Marketing",dict(subject="Synthetic office education", audience="Internal staff",
        objective="Identify one unclear office label", approved_claim="Runs locally", approved_action="Mark one unclear label."),
        dict(audience="Internal staff", objective="Identify one unclear office label",
             positioning="A small internal clarity experiment, not a public launch.",
             pillars=["Understand seat roles", "Read review evidence", "Practice safe Stop"],
             calendar=["Day 1 | role explainer | staff | clarity check", "Day 3 | review example | staff | comprehension check",
                       "Day 5 | Stop exercise | staff | observed result"],
             message="Runs locally. Mark one unclear label.",
             measurement="Count reviewed unclear-label reports; baseline unknown, no uplift claim.",
             limitations="Synthetic plan only; audience impact untested."),"objective","Sell a paid subscription"),
    "ops-procedure": ("Operations",dict(subject="Triage", trigger="Brief received", escalation="Ask the owner"),
        dict(trigger="Brief received", inputs=["Approved brief"], steps=["Read the brief.","Route to the assigned section."],
             on_failure="Ask the owner"),"on_failure","Send the brief externally"),
    "knowledge-brief": ("Knowledge",dict(subject="Reference", source_title="Guide",
        source_text="The owner approves all assignments."),
        dict(source_title="Guide", excerpt="owner approves", guidance="Get an owner decision.",
             limitation="Only applies to the office."),"excerpt","Submit without approval"),
    "accessibility-findings": ("Accessibility",dict(subject="Keyboard walk", target="Owner inbox", criterion="Focus is visible"),
        dict(target="Owner inbox", criterion="Focus is visible", observed="Focus outline visible on the Inbox button.",
             remedy="Recheck the focused state after switching tabs."),"target","Publishing tool"),
    "accessibility-audit": ("Accessibility",dict(subject="Owner inbox audit", target="Owner inbox button",
        keyboard_goal="Reach and activate Inbox with Tab and Enter", foreground="#777777", background="#FFFFFF", text_size="normal"),
        dict(target="Owner inbox button", keyboard_goal="Reach and activate Inbox with Tab and Enter",
             keyboard_steps=["Press Tab to focus Inbox.","Press Enter to open Inbox."],
             keyboard_observed="Focus was visible and Enter opened Inbox in the disposable browser.",
             keyboard_outcome="pass", foreground="#777777", background="#FFFFFF", text_size="normal",
             ratio_milli=4478, contrast_outcome="fail", finding="Text contrast fails the normal-text threshold.",
             next_check="Measure rendered colors and repeat with a screen reader."),"ratio_milli",4500),
    "data-totals": ("Data Analysis",dict(subject="Manual intake totals", dataset="Approved sample", values=[3,7,12]),
        dict(dataset="Approved sample", total=22, method="Add values listed in the owner sample."),
        "total",25),
    "support-draft": ("Customer Experience",dict(subject="Draft response", case_id="CASE-01", resolution="Review the request locally"),
        dict(case_id="CASE-01", resolution="Review the request locally",
             reply="Thanks for the details. Review the request locally before sending.", internal_note="Confirm the name."),
        "case_id","CASE-02"),
    "docs-revision": ("Documentation",dict(subject="Guide revision", source_step="Open the seat inbox"),
        dict(before="Open the seat inbox", after="In Seat Workspace, select Open seat.",
             verify=["Open the workspace.","Check that assignments are scoped."], caveat="Needs a seat key."),
        "before","Enter an owner password"),
    "localization-draft": ("Localization",dict(subject="Translate a label", language="English", glossary=["Seat key","Owner Desk"],
        source_text="Use the seat key to access your work. Review pending decisions in the owner desk."),
        dict(language="English", translation="Use the Seat key for your work. View pending decisions in Owner Desk.",
             caveat="English phrasing was simplified."),"translation","Use the old dashboard."),
}


class DepartmentWorkTests(unittest.TestCase):
    def setUp(self):
        state = self.enterContext(tempfile.TemporaryDirectory())
        self.path = Path(state) / "ledger"

    def owner(self, action, **data):
        return desk(dict(action=action, **data), self.path)

    def issue(self, seat):
        return self.owner("agent-issue", seat_id=seat)["token"]

    def inbox(self, token):
        return desk({"action":"agent-inbox"},self.path,agent_token=token)["assignments"]

    def send(self, token, task, decision="advance", **extra):
        return desk(dict(action="agent-decision",id=task["id"],revision=task["revision"],
                         decision=decision,note="Reviewed against the commissioned sources.",**extra),
                    self.path,agent_token=token)

    def test_department_qa_model_receives_content_without_submitter_metadata(self):
        from seat_runner import run_once
        department, facts, valid, *_ = CASES["data-totals"]
        worker = self.issue("data-analysis/worker-2")
        observer = self.issue("data-analysis/observer")
        qa = self.issue("qa/worker-4")
        order = self.owner("work-start", template="data-totals", worker_seat=2,
                           qa_seat=4, brief="Review the exact synthetic total.", source=facts)
        submitted = self.send(worker, self.inbox(worker)[0], artifact=valid)
        self.send(observer, self.inbox(observer)[0], artifact_version=submitted["artifact"]["version"])
        def scoped(route):
            self.assertEqual(route, "inbox")
            return desk({"action":"agent-inbox"}, self.path, agent_token=qa)
        def model(messages):
            packet = json.loads(messages[-1]["content"])
            self.assertEqual(set(packet["artifact"]), {"content", "version", "number"})
            self.assertEqual(packet["artifact"]["content"], valid)
            return "No arithmetic discrepancy in the supplied artifact."
        self.assertIsNone(run_once(scoped, model, order["id"])[1])

    def test_all_templates_hold_wrong_deliverable_until_corrected(self):
        qa = self.issue("qa/worker-4")
        for kind, (department, facts, valid, field, wrong) in CASES.items():
            with self.subTest(kind=kind):
                slug=department.lower().replace(" ","-")
                producer=self.issue(slug+"/worker-2")
                observer=self.issue(slug+"/observer")
                unrelated=self.issue("design/worker-2")
                order=self.owner("work-start", template=kind, worker_seat=2, qa_seat=4,
                                 brief="Prepare this local artifact.", source=facts)
                self.assertEqual(order["section"],department)
                self.assertFalse(self.inbox(unrelated))
                for content, passes in ((dict(valid, **{field:wrong}),False),(valid,True)):
                    work=self.inbox(producer)[0]
                    self.assertEqual(work["source"],facts)
                    draft=self.send(producer,work,artifact=content)
                    version=draft["artifact"]["version"]
                    self.send(observer,self.inbox(observer)[0],artifact_version=version)
                    received=self.inbox(qa)[0]
                    self.assertEqual(received["artifact"]["content"],content)
                    if not passes:
                        with self.assertRaisesRegex(ValueError,"Required checks"):
                            self.send(qa,received,artifact_version=version)
                    state=self.send(qa,received,decision="advance" if passes else "return",artifact_version=version)
                    self.assertEqual(state["qa_review"]["passed"],passes)
                self.assertEqual(state["status"],"Section CEO")
                self.assertEqual(state["artifact"]["number"],2)
                self.owner("stop",id=order["id"])

    def test_contract_selection_and_source_are_validated_by_owner_api(self):
        for template, source in (
            ("made-up",{"subject":"x"}),
            ("research-source",dict(CASES["research-source"][1],source_date="2026-02-31")),
            ("data-totals",dict(CASES["data-totals"][1],values=[1,True])),
        ):
            with self.subTest(template=template),self.assertRaises(ValueError):
                self.owner("work-start",template=template,worker_seat=1,qa_seat=1,brief="Local draft",source=source)
        self.assertEqual(self.owner("list")["runs"],[])

    def test_marketing_requires_the_approved_action_in_copy_not_in_the_qa_question(self):
        _,source,artifact,_,_=CASES["marketing-draft"]
        action="Mark one unclear label."
        worker=self.issue("marketing/worker-2")
        observer=self.issue("marketing/observer")
        qa=self.issue("qa/worker-4")
        self.owner("work-start",template="marketing-draft",worker_seat=2,qa_seat=4,
                   brief="Write a short internal reminder.",source=dict(source,approved_action=action))
        for copy,passes in (("Runs locally. Mark unclear labels.",False),
                            ("Runs locally. "+action,True)):
            task=self.inbox(worker)[0]
            self.assertEqual(task["source"]["approved_action"],action)
            draft=self.send(worker,task,artifact=dict(artifact,copy=copy,verify="Confirm the copy says: "+action))
            version=draft["artifact"]["version"]
            self.send(observer,self.inbox(observer)[0],artifact_version=version)
            assigned=self.inbox(qa)[0]
            if not passes:
                with self.assertRaisesRegex(ValueError,"Copy contains approved action"):
                    self.send(qa,assigned,artifact_version=version)
            reviewed=self.send(qa,assigned,decision="advance" if passes else "return",artifact_version=version)
            self.assertEqual(reviewed["qa_review"]["checks"]["Copy contains approved action"],passes)
        self.assertEqual(reviewed["status"],"Section CEO")

    def test_content_plan_contract_is_available_to_marketing_workers(self):
        self.assertIn("content-plan",CONTRACTS)
        _,source,content,_,_=CASES["content-plan"]
        worker=self.issue("marketing/worker-2")
        self.owner("work-start",template="content-plan",source=source,worker_seat=2,qa_seat=4,
                   brief="Plan a synthetic internal experiment, do not publish.")
        task=self.inbox(worker)[0]
        self.assertEqual(task["source"]["objective"],"Identify one unclear office label")
        for field in ("pillars","calendar"):
            for entries in ([],["Only one item"],["One","Two"]):
                with self.subTest(field=field,entries=entries),self.assertRaises(ValueError):
                    self.send(worker,task,artifact=dict(content,**{field:entries}))
        self.assertEqual(self.inbox(worker)[0]["revision"],task["revision"])

    def test_department_model_receives_source_checks_for_the_actual_output_field(self):
        from seat_runner import run_once
        for kind,field in (("marketing-draft","copy"),("content-plan","message")):
            with self.subTest(template=kind):
                _,source,content,_,_=CASES[kind]
                source=dict(source,approved_action="Mark one unclear label.")
                worker=self.issue("marketing/worker-2")
                order=self.owner("work-start",template=kind,source=source,worker_seat=2,qa_seat=4,
                                 brief="Draft only using the exact message constraints.")
                def client(route):
                    self.assertEqual(route,"inbox")
                    return desk(dict(action="agent-inbox"),self.path,agent_token=worker)
                def model(messages,schema):
                    packet=json.loads(messages[-1]["content"])
                    self.assertEqual(packet.get("required_source_checks"),[
                        dict(field=field,rule="contains_source",source_field="approved_claim"),
                        dict(field=field,rule="contains_optional_source" if kind=="marketing-draft" else "contains_source",
                             source_field="approved_action")])
                    self.assertEqual(packet["source"]["approved_action"],"Mark one unclear label.")
                    self.assertEqual(packet["fixed_source_fields"]["audience"],"Internal staff")
                    self.assertIn(field,schema["properties"])
                    return json.dumps({k:v for k,v in content.items() if k not in packet["fixed_source_fields"]})
                draft,receipt=run_once(client,model,order["id"])
                self.assertEqual(draft,content)
                self.assertIsNone(receipt)
                self.owner("stop",id=order["id"])

    def test_content_plan_claim_and_action_must_be_in_campaign_message(self):
        self.assertIn("content-plan",CONTRACTS)
        _,source,content,_,_=CASES["content-plan"]
        worker=self.issue("marketing/worker-2"); observer=self.issue("marketing/observer"); qa=self.issue("qa/worker-4")
        self.owner("work-start",template="content-plan",source=source,worker_seat=2,qa_seat=4,
                   brief="Draft, review, correct. No public action.")
        for message,passes in (("Runs locally.",False),("Mark one unclear label.",False),(content["message"],True)):
            draft=self.send(worker,self.inbox(worker)[0],artifact=dict(content,message=message,
                measurement="Runs locally. Mark one unclear label. Count reviewed reports."))
            version=draft["artifact"]["version"]
            self.send(observer,self.inbox(observer)[0],artifact_version=version)
            task=self.inbox(qa)[0]
            if not passes:
                with self.assertRaisesRegex(ValueError,"Required checks"):
                    self.send(qa,task,artifact_version=version)
            result=self.send(qa,task,decision="advance" if passes else "return",artifact_version=version)
        self.assertEqual(result["status"],"Section CEO")
        self.assertEqual(result["artifact"]["number"],3)

    def test_accessibility_audit_rejects_invalid_colors_and_text_class(self):
        _,source,_,_,_=CASES["accessibility-audit"]
        for change in ({"foreground":"transparent"},{"background":"#FFF"},{"text_size":"tiny"}):
            with self.subTest(change=change),self.assertRaises(ValueError):
                self.owner("work-start",template="accessibility-audit",worker_seat=2,qa_seat=4,
                           brief="Audit the supplied target.",source=dict(source,**change))
        self.assertEqual(self.owner("list")["runs"],[])

    def test_accessibility_audit_cannot_claim_false_contrast_pass_or_missing_keyboard_evidence(self):
        _,source,content,_,_=CASES["accessibility-audit"]
        self.owner("work-start",template="accessibility-audit",worker_seat=2,qa_seat=4,
                   brief="Audit the supplied target.",source=source)
        worker=self.issue("accessibility/worker-2")
        observer=self.issue("accessibility/observer")
        qa=self.issue("qa/worker-4")
        task=self.inbox(worker)[0]
        with self.assertRaises(ValueError):
            self.send(worker,task,artifact=dict(content,keyboard_steps=[]))
        for bad in (dict(content,contrast_outcome="pass"),dict(content,ratio_milli=4500)):
            version=self.send(worker,self.inbox(worker)[0],artifact=bad)["artifact"]["version"]
            self.send(observer,self.inbox(observer)[0],artifact_version=version)
            with self.assertRaisesRegex(ValueError,"Required checks"):
                self.send(qa,self.inbox(qa)[0],artifact_version=version)
            self.send(qa,self.inbox(qa)[0],decision="return",artifact_version=version)
        version=self.send(worker,self.inbox(worker)[0],artifact=content)["artifact"]["version"]
        self.send(observer,self.inbox(observer)[0],artifact_version=version)
        passed=self.send(qa,self.inbox(qa)[0],artifact_version=version)
        self.assertEqual(passed["status"],"Section CEO")
        self.assertTrue(passed["qa_review"]["passed"])
        self.assertEqual(passed["artifact"]["content"]["contrast_outcome"],"fail")

    def test_accessibility_contrast_uses_unrounded_threshold_and_large_text_exception(self):
        _,source,content,_,_=CASES["accessibility-audit"]
        self.assertAlmostEqual(contrast_ratio("#000000","#FFFFFF"),21)
        self.assertLess(contrast_ratio("#777777","#FFFFFF"),4.5)
        fake={"source":source,"contract":CONTRACTS["accessibility-audit"],"template":"accessibility-audit"}
        self.assertTrue(all(checks(fake,content).values()))
        large_source=dict(source,text_size="large")
        large_content=dict(content,text_size="large",contrast_outcome="pass")
        fake["source"]=large_source
        self.assertTrue(all(checks(fake,large_content).values()))

    def test_non_design_department_can_convene_its_own_council(self):
        kind="ops-procedure"
        _,source,content,_,_=CASES[kind]
        run=self.owner("work-start",template=kind,source=source,worker_seat=3,qa_seat=5,
                       brief="Confirm the local operating procedure.",council={
                           "question":"Should Operations pilot the procedure?","departments":["Operations","QA"]})
        work=self.issue("operations/worker-3"); observer=self.issue("operations/observer")
        qa=self.issue("qa/worker-5"); ceo=self.issue("operations/ceo"); identity=self.issue("design/ceo")
        version=self.send(work,self.inbox(work)[0],artifact=content)["artifact"]["version"]
        self.send(observer,self.inbox(observer)[0],artifact_version=version)
        self.send(qa,self.inbox(qa)[0],artifact_version=version)
        result=self.send(ceo,self.inbox(ceo)[0])
        self.assertEqual(result["council"]["sponsor"],"operations/ceo")
        self.assertEqual(result["council"]["artifact_version"],version)
        self.assertEqual(self.inbox(identity),[])
        self.assertEqual(run["section"],"Operations")

    def test_existing_order_keeps_commissioned_contract_after_catalog_change(self):
        _,source,content,_,_=CASES["data-totals"]
        worker=self.issue("data-analysis/worker-1")
        self.owner("work-start",template="data-totals",worker_seat=1,qa_seat=3,
                   brief="Add the supplied values.",source=source)
        changed={**CONTRACTS["data-totals"],"fields":{"new_field":["New field","line",30]}}
        with patch.dict(CONTRACTS,{"data-totals":changed}):
            task=self.inbox(worker)[0]
            self.assertIn("total",task["contract"]["fields"])
            self.assertEqual(self.send(worker,task,artifact=content)["status"],"Observer")

    def test_owner_can_export_reviewed_artifact_and_receipt_without_source_packet(self):
        _,source,content,_,_=CASES["data-totals"]
        order=self.owner("work-start",template="data-totals",worker_seat=1,qa_seat=3,
                         brief="Add the supplied values.",source=source)
        worker=self.issue("data-analysis/worker-1")
        obs=self.issue("data-analysis/observer")
        qa=self.issue("qa/worker-3")
        v1=self.send(worker,self.inbox(worker)[0],artifact=content)["artifact"]["version"]
        with self.assertRaisesRegex(ValueError,"passing independent QA"):
            self.owner("artifact-export",id=order["id"],artifact_version=v1)
        self.send(obs,self.inbox(obs)[0],artifact_version=v1)
        self.send(qa,self.inbox(qa)[0],artifact_version=v1)
        exported=self.owner("artifact-export",id=order["id"],artifact_version=v1)
        encoded=json.dumps([order["id"],1,content],ensure_ascii=True,sort_keys=True).encode()
        self.assertEqual(exported["artifact"]["version"],hashlib.sha256(encoded).hexdigest())
        self.assertEqual(exported["qa_receipt"]["version"],v1)
        self.assertEqual(exported["qa_receipt"]["actor"],"qa/worker-3")
        self.assertNotIn("source",exported)
        self.assertNotIn("trail",exported)
        with self.assertRaises(PermissionError):
            desk(dict(action="artifact-export",id=order["id"],artifact_version=v1),self.path,agent_token=worker)
