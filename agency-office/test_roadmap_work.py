import tempfile
import unittest
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from office import desk
from seat_runner import run_once


ROOT_PROFILE = {"name":"Mina", "role":"Design specialist", "summary":"Drafts interfaces.",
                "next_step":"Compare the fields against the approved brief."}
RESEARCH = {"department":"Research","title":"Check the source note",
            "acceptance":"The cited excerpt must occur in the approved note."}
OPERATIONS = {"department":"Operations","title":"Write the intake procedure",
              "acceptance":"Name the trigger and the failure route.", "depends_on":[1]}
DESIGN = {"department":"Design","title":"Update the coworker card",
          "acceptance":"Keep both approved profile facts.", "depends_on":[1,2]}
RESEARCH_ORDER = dict(template="research-source", worker_seat=2, qa_seat=3,
                      brief="Draft a source table from this exact note.",
                      source=dict(subject="Internal pilot",source_title="Pilot note",source_date="2026-01-15",
                                  source_text="The pilot includes two review steps."))
RESEARCH_DRAFT = dict(source_title="Pilot note",source_date="2026-01-15",
                      excerpt="The pilot includes two review steps.",claim="There are two review steps.",
                      limitation="The note is for one internal pilot.")
OPERATIONS_ORDER = dict(template="ops-procedure",worker_seat=4,qa_seat=3,brief="Document the intake steps.",
                        source=dict(subject="Intake procedure",trigger="When a brief is received",
                                    escalation="Escalate to Owner on failure."))
OPERATIONS_DRAFT = dict(trigger="When a brief is received",inputs=["Approved brief"],
                        steps=["Record the request","Send to review"],on_failure="Escalate to Owner on failure.")


class RoadmapWorkTests(unittest.TestCase):
    def setUp(self):
        state = self.enterContext(tempfile.TemporaryDirectory())
        self.path = Path(state) / "ledger"
        ids = ("design/worker-1","design/worker-4","design/observer","design/ceo","qa/worker-3",
               "qa/ceo","research/worker-2","research/observer","research/ceo",
               "operations/worker-4","operations/observer","operations/ceo","office/head-chef")
        self.keys = {i:self.owner("agent-issue",seat_id=i)["token"] for i in ids}
        self.parent = self.owner("profile-start",design_seat=1,qa_seat=3,brief="Draft a pilot profile.",
                                 project="Agency North",
                                 name="Mina",profile_role="Design specialist",council={
                                     "question":"How should the local pilot proceed?",
                                     "departments":["Design","QA","Research","Operations"]})
        run_id = self.parent["id"]
        self.send("design/worker-1",run_id,artifact=ROOT_PROFILE)
        self.send("design/observer",run_id)
        self.send("qa/worker-3",run_id)
        self.send("design/ceo",run_id)
        for seat in ("design/ceo","qa/ceo","research/ceo","operations/ceo"):
            self.send(seat,run_id,decision="endorse")
        self.change(self.load(run_id))

    def owner(self, action, **data):
        return desk(dict(action=action,**data),self.path)

    def seat(self, seat, action, **data):
        return desk(dict(action=action,**data),self.path,agent_token=self.keys[seat])

    def inbox(self, seat):
        return self.seat(seat,"agent-inbox")["assignments"]

    def load(self, run_id):
        return next(run for run in self.owner("list")["runs"] if run["id"]==run_id)

    def send(self, seat, run_id, decision="advance", **fields):
        task=next(task for task in self.inbox(seat) if task["id"]==run_id)
        if task.get("artifact"):
            fields.setdefault("artifact_version",task["artifact"]["version"])
        return self.seat(seat,"agent-decision",id=run_id,revision=task["revision"],
                         decision=decision,note="Reviewed against the supplied work.",**fields)

    def change(self, run, action="tower-next", note="Approve the stated local scope.", **fields):
        return self.owner(action,id=run["id"],revision=run["revision"],stage=run["status"],note=note,**fields)

    def plan(self, *items):
        self.send("office/head-chef",self.parent["id"],roadmap=list(items or [RESEARCH,OPERATIONS]))
        return self.change(self.load(self.parent["id"]))["accepted_roadmap"]

    def test_council_and_dependency_release_have_recorded_timeline_entries(self):
        items=self.plan()
        parent=self.load(self.parent['id'])
        self.assertEqual(len(parent.get('timeline',[])),len(parent['trail']))
        positions=[e for e in parent['timeline'] if e['kind']=='council']
        self.assertEqual([e['actor'] for e in positions],['design/ceo','qa/ceo','research/ceo','operations/ceo'])
        research=self.commission(items[0],RESEARCH_ORDER)
        ops=self.commission(items[1],OPERATIONS_ORDER)
        self.assertEqual(len(self.load(ops['id'])['timeline']),2)
        self.accept(self.review(research,RESEARCH_DRAFT))
        released=self.load(ops['id'])
        self.assertEqual(len(released['timeline']),len(released['trail']))
        event=released['timeline'][-1]
        self.assertEqual((event['from_stage'],event['to_stage']),('Waiting for prerequisites','Worker'))
        self.assertEqual(event['kind'],'dependency')

    def test_follow_up_preserves_owner_declared_route_and_blocks_unsupported_claim(self):
        item,*_=self.plan()
        run=self.commission(item,RESEARCH_ORDER,task_level=3,
                            data_sensitivity='confidential',capability_needs=['web_access'])
        saved=self.load(run['id'])
        self.assertEqual(saved['task_requirements']['level'],3)
        self.assertEqual(saved['execution_policy']['route']['decision'],'manual_only')
        task=next(x for x in self.inbox('research/worker-2') if x['id']==run['id'])
        with self.assertRaisesRegex(ValueError,'cannot run'):
            self.seat('research/worker-2','agent-execution',operation='claim',
                      id=run['id'],revision=task['revision'])

    def test_follow_up_inherits_parent_authority_floor_when_undeclared(self):
        parent=self.load(self.parent['id'])
        parent['task_requirements']={'level':3,'sensitivity':'confidential',
                                     'capabilities':['long_documents']}
        with __import__('sqlite3').connect(self.path) as conn:
            conn.execute('UPDATE runs SET doc=? WHERE id=?',(json.dumps(parent),parent['id']))
        item,*_=self.plan()
        run=self.commission(item,RESEARCH_ORDER)
        self.assertEqual(run['task_requirements'],parent['task_requirements'])
        self.assertEqual(self.load(run['id'])['execution_policy']['route']['decision'],'manual_only')

    def test_follow_up_cannot_lower_parent_authority_floor(self):
        parent=self.load(self.parent['id'])
        parent['task_requirements']={'level':3,'sensitivity':'confidential',
                                     'capabilities':['long_documents']}
        with __import__('sqlite3').connect(self.path) as conn:
            conn.execute('UPDATE runs SET doc=? WHERE id=?',(json.dumps(parent),parent['id']))
        item,*_=self.plan()
        for change in ({'task_level':2,'data_sensitivity':'confidential','capability_needs':['long_documents']},
                       {'task_level':3,'data_sensitivity':'internal','capability_needs':['long_documents']},
                       {'task_level':3,'data_sensitivity':'confidential','capability_needs':[]}):
            with self.subTest(change=change),self.assertRaisesRegex(ValueError,'broaden authority'):
                self.commission(item,RESEARCH_ORDER,**change)
        self.assertEqual(self.load(self.parent['id'])['accepted_roadmap'][0]['status'],'Planned')
        stronger=self.commission(item,RESEARCH_ORDER,task_level=4,
                                 data_sensitivity='financial',capability_needs=['long_documents','web_access'])
        self.assertEqual(stronger['task_requirements']['level'],4)
        self.assertEqual(self.load(stronger['id'])['execution_policy']['route']['decision'],'manual_only')

    def test_follow_up_inherits_parent_project_not_commission_override(self):
        item,*_=self.plan()
        run=self.commission(item,RESEARCH_ORDER,project="Agency South")
        self.assertEqual(self.load(self.parent['id'])['project'],"Agency North")
        self.assertEqual(run['project'],"Agency North")
        self.assertEqual(self.inbox('research/worker-2')[0]['project'],"Agency North")

    def commission(self, item, order, **opts):
        return self.owner("roadmap-commission",roadmap_id=item["id"],
                          **dict(order,expected_attempts=len(item.get("attempts",[])),**opts))

    def writer_and_qa(self, run, draft):
        section=run["section"].lower()
        self.send(f"{section}/worker-{run['seat']}",run["id"],artifact=draft)
        self.send(section+"/observer",run["id"])
        return self.send("qa/worker-3",run["id"])

    def review(self, run, draft):
        self.writer_and_qa(run,draft)
        self.send(run["section"].lower()+"/ceo",run["id"])
        self.change(self.load(run["id"]))
        self.send("office/head-chef",run["id"])
        return self.load(run["id"])

    def accept(self, run):
        key="artifact_versions" if run["workflow"]==4 else "profile_versions"
        return self.change(run,acceptance_verified=True,artifact_version=run[key][-1]["version"])

    def test_dependency_can_only_name_distinct_earlier_items(self):
        for values in ([2],[3],[0],[1,1],[True],"1",[[]],None):
            with self.subTest(values=values),self.assertRaisesRegex(ValueError,"earlier"):
                self.send("office/head-chef",self.parent["id"],roadmap=[RESEARCH,dict(OPERATIONS,depends_on=values)])
        self.assertEqual(self.load(self.parent["id"])["status"],"Head-Chef Engine")
        items=self.plan(RESEARCH,OPERATIONS,DESIGN)
        self.assertEqual(items[1]["prerequisite_ids"],[items[0]["id"]])
        self.assertEqual(items[2]["prerequisite_ids"],[items[0]["id"],items[1]["id"]])
        self.assertEqual(len(self.owner("list")["runs"]),1,"Accepting only creates plans")

    def test_appointed_seat_cannot_commission(self):
        item,_=self.plan()
        with self.assertRaises(PermissionError):
            self.seat("research/ceo","roadmap-commission",roadmap_id=item["id"],**RESEARCH_ORDER)
        self.assertEqual(len(self.owner("list")["runs"]),1)

    def test_wrong_template_or_unsupported_department_does_not_create_work(self):
        item,qa=self.plan(RESEARCH,dict(department="QA",title="Review intake",acceptance="Confirm the checks."))
        with self.assertRaisesRegex(ValueError,"department"):
            self.commission(item,OPERATIONS_ORDER)
        with self.assertRaisesRegex(ValueError,"template"):
            self.commission(qa,RESEARCH_ORDER)
        self.assertEqual(len(self.owner("list")["runs"]),1)

    def test_concurrent_commissions_have_only_one_winner(self):
        item,_=self.plan()
        def attempt(_):
            try:
                return self.commission(item,RESEARCH_ORDER)["id"]
            except ValueError as error:
                self.assertIn("already",str(error))
                return None

        with ThreadPoolExecutor(max_workers=2) as pool:
            results=list(pool.map(attempt,range(2)))
        self.assertEqual(sum(r is not None for r in results),1)
        self.assertEqual(len(self.owner("list")["runs"]),2)
        self.assertEqual(len(self.load(self.parent["id"])["accepted_roadmap"][0]["attempts"]),1)

    def test_held_work_cannot_be_read_claimed_or_released_by_qa_alone(self):
        predecessor,successor=self.plan()
        waiting=self.commission(successor,OPERATIONS_ORDER)
        self.assertEqual(waiting["status"],"Waiting for prerequisites")
        self.assertEqual(self.inbox("operations/worker-4"),[])
        for action,args in (("agent-execution",dict(operation="claim")),
                            ("agent-decision",dict(decision="advance",artifact=OPERATIONS_DRAFT)),
                            ("agent-tool",dict(tool="graphify.relationships",topic="session"))):
            with self.subTest(action=action),self.assertRaises(PermissionError):
                self.seat("operations/worker-4",action,id=waiting["id"],revision=0,**args)
        first=self.commission(predecessor,RESEARCH_ORDER)
        self.writer_and_qa(first,RESEARCH_DRAFT)
        self.assertEqual(self.inbox("operations/worker-4"),[])
        self.assertEqual(self.load(waiting["id"])["status"],"Waiting for prerequisites")

    def test_retirement_quarantines_waiting_roadmap_work_before_release(self):
        predecessor,successor=self.plan()
        waiting=self.commission(successor,OPERATIONS_ORDER)
        seat="operations/worker-4"
        preview=self.owner("agent-retirement-preview",seat_id=seat)
        self.owner("agent-retire",seat_id=seat,confirm_seat=seat,expected_preview=preview["revision"],
                   note="Quarantine the dependent order.")
        first=self.review(self.commission(predecessor,RESEARCH_ORDER),RESEARCH_DRAFT)
        self.accept(first)
        self.assertEqual(self.load(waiting["id"])["status"],"Quarantined")
        item=self.load(self.parent["id"])["accepted_roadmap"][1]
        self.assertEqual((item["status"],item["attempts"][-1]["status"]),("Quarantined","Quarantined"))
        self.owner("stop",id=waiting["id"],note="Ready for reassignment.")
        item=self.load(self.parent["id"])["accepted_roadmap"][1]
        self.assertEqual(item["status"],"Needs recommission")
        with self.assertRaisesRegex(ValueError,"retired"):
            self.commission(item,OPERATIONS_ORDER)
        saved=self.load(self.parent["id"])["accepted_roadmap"][1]
        self.assertEqual(saved,item)
        self.assertEqual(self.commission(item,dict(OPERATIONS_ORDER,worker_seat=5))["status"],"Worker")

    def test_only_exact_owner_acceptance_releases_with_version_reference(self):
        predecessor,successor=self.plan()
        waiting=self.commission(successor,OPERATIONS_ORDER)
        first=self.review(self.commission(predecessor,RESEARCH_ORDER),RESEARCH_DRAFT)
        version=first["artifact_versions"][-1]["version"]
        for changes in (dict(artifact_version=version),dict(acceptance_verified=True,artifact_version="old"),
                        dict(acceptance_verified="yes",artifact_version=version)):
            with self.subTest(changes=changes),self.assertRaises(ValueError):
                self.change(first,**changes)
        with self.assertRaises(ValueError):
            self.accept(dict(first,revision=first["revision"]-1))
        self.assertEqual(self.inbox("operations/worker-4"),[])

        self.accept(first)
        released,=self.inbox("operations/worker-4")
        self.assertEqual(released["id"],waiting["id"])
        self.assertEqual(released["status"],"Worker")
        self.assertEqual(released["revision"],1)
        self.assertIsNone(released["execution"])
        reference,=released["roadmap_link"]["dependencies"]
        self.assertEqual((reference["run_id"],reference["accepted_version"]),(first["id"],version))
        self.assertNotIn("source",reference)
        self.assertNotIn("owner_note",reference)
        items=self.load(self.parent["id"])["accepted_roadmap"]
        self.assertEqual([x["status"] for x in items],["Accepted","Commissioned"])
        self.assertIn("Prerequisites accepted",self.load(waiting["id"])["trail"][-1])

    def test_scheduled_roadmap_needs_both_time_and_prerequisite_before_claim(self):
        from unittest.mock import patch
        earlier,later=self.plan()
        second=self.commission(later,OPERATIONS_ORDER,not_before="2030-01-01T00:00:00Z")
        with patch("work_schedule.now",return_value=1893456000):
            self.assertEqual(self.load(second["id"])["start_schedule"]["state"],"waiting_for_prerequisites")
            self.assertEqual(self.inbox("operations/worker-4"),[])
        first=self.review(self.commission(earlier,RESEARCH_ORDER),RESEARCH_DRAFT)
        with patch("work_schedule.now",return_value=1893455999):
            self.accept(first)
            task=self.inbox("operations/worker-4")[0]
            self.assertEqual(task["start_schedule"]["state"],"waiting_for_time")
            fields=dict(id=second["id"],revision=task["revision"],operation="claim")
            with self.assertRaisesRegex(ValueError,"Scheduled"):
                self.seat("operations/worker-4","agent-execution",**fields)
        with patch("work_schedule.now",return_value=1893456000):
            self.assertEqual(self.seat("operations/worker-4","agent-execution",**fields)["execution"]["state"],"Claimed")

    def test_multiple_dependencies_and_late_commission(self):
        a,b,c=self.plan(RESEARCH,dict(OPERATIONS,depends_on=[]),DESIGN)
        first=self.review(self.commission(a,RESEARCH_ORDER),RESEARCH_DRAFT)
        self.accept(first)
        order=self.commission(c,dict(template="coworker-profile",worker_seat=4,qa_seat=3,brief="Update the card.",
                                     name="Mina",profile_role="Design specialist"))
        self.assertEqual(order["status"],"Waiting for prerequisites")
        self.assertEqual(self.inbox("design/worker-4"),[])
        second=self.review(self.commission(b,OPERATIONS_ORDER),OPERATIONS_DRAFT)
        self.accept(second)
        ready,=self.inbox("design/worker-4")
        self.assertEqual([p["run_id"] for p in ready["roadmap_link"]["dependencies"]],[first["id"],second["id"]])

    def test_scoped_model_packet_contains_acceptance_and_reviewed_references_not_other_sources(self):
        dependency,successor=self.plan()
        first=self.accept(self.review(self.commission(dependency,RESEARCH_ORDER),RESEARCH_DRAFT))
        order=self.commission(successor,OPERATIONS_ORDER)
        def route(action, data=None):
            self.assertEqual(action,"inbox")
            return self.seat("operations/worker-4","agent-inbox")

        def model(messages, schema):
            packet=json.loads(messages[-1]["content"])
            self.assertEqual(packet["roadmap"]["acceptance"],OPERATIONS["acceptance"])
            self.assertEqual(packet["roadmap"]["dependencies"][0]["accepted_version"],
                             first["artifact_versions"][-1]["version"])
            self.assertNotIn(RESEARCH_ORDER["source"]["source_text"],messages[-1]["content"])
            self.assertEqual(set(schema["properties"]),{"inputs","steps"})
            return json.dumps({"inputs":OPERATIONS_DRAFT["inputs"],"steps":OPERATIONS_DRAFT["steps"]})

        draft,receipt=run_once(route,model,order["id"])
        self.assertEqual(draft,OPERATIONS_DRAFT)
        self.assertIsNone(receipt)

    def test_model_cannot_supply_a_value_for_owner_locked_fields(self):
        dependency,successor=self.plan()
        self.accept(self.review(self.commission(dependency,RESEARCH_ORDER),RESEARCH_DRAFT))
        order=self.commission(successor,OPERATIONS_ORDER)
        def route(action, data=None):
            return self.seat("operations/worker-4", "agent-"+action, **(data or {}))
        def model(messages, schema):
            return json.dumps(dict(OPERATIONS_DRAFT,on_failure="Handle failures without escalation."))
        with self.assertRaisesRegex(ValueError,"draft fields"):
            run_once(route,model,order["id"],submit=True)
        self.assertEqual(self.load(order["id"])["artifact_versions"],[])

    def test_stop_keeps_successor_held_and_retains_attempt_on_retry(self):
        predecessor,successor=self.plan()
        waiting=self.commission(successor,OPERATIONS_ORDER)
        first=self.commission(predecessor,RESEARCH_ORDER)
        self.owner("stop",id=first["id"],note="Replace the source packet.")
        with self.assertRaisesRegex(ValueError,"Refresh"):
            self.commission(predecessor,RESEARCH_ORDER)
        self.assertEqual(self.inbox("operations/worker-4"),[])
        self.assertEqual(self.load(waiting["id"])["status"],"Waiting for prerequisites")
        item=self.load(self.parent["id"])["accepted_roadmap"][0]
        self.assertEqual(item["status"],"Needs recommission")
        replacement=self.commission(item,RESEARCH_ORDER)
        self.assertNotEqual(first["id"],replacement["id"])
        attempts=self.load(self.parent["id"])["accepted_roadmap"][0]["attempts"]
        self.assertEqual([(a["run_id"],a["status"]) for a in attempts],[(first["id"],"Stopped"),(replacement["id"],"Commissioned")])
        self.accept(self.review(replacement,RESEARCH_DRAFT))
        released,=self.inbox("operations/worker-4")
        self.assertEqual(released["roadmap_link"]["dependencies"][0]["run_id"],replacement["id"])

    def test_return_records_reason_and_new_check_without_rewriting_original(self):
        item,_=self.plan()
        order=self.review(self.commission(item,RESEARCH_ORDER),RESEARCH_DRAFT)
        with self.assertRaisesRegex(ValueError,"Revised acceptance"):
            self.change(order,"tower-return",note="Limit the claim.")
        revised="Explicitly distinguish the pilot from general policy."
        self.change(order,"tower-return",note="Limit the claim.",revised_acceptance=revised)
        task,=self.inbox("research/worker-2")
        self.assertEqual(task["roadmap_link"]["acceptance"],revised)
        self.assertEqual(task["handoff"]["note"],"Limit the claim.")
        saved=self.load(self.parent["id"])["accepted_roadmap"][0]
        self.assertEqual(saved["acceptance"],RESEARCH["acceptance"])
        self.assertEqual(saved["working_acceptance"],revised)
        revision=self.load(order["id"])["roadmap_acceptance_history"][-1]
        self.assertEqual((revision["previous"],revision["acceptance"],revision["reason"]),
                         (RESEARCH["acceptance"],revised,"Limit the claim."))

    def test_deadlines_are_strict_dates_and_never_grant_permission(self):
        _,item=self.plan()
        for due in ("2026-02-31","20260225",True,["2026-02-01"]):
            with self.subTest(due=due),self.assertRaisesRegex(ValueError,"date"):
                self.commission(item,OPERATIONS_ORDER,due_date=due)
        order=self.commission(item,OPERATIONS_ORDER,due_date="2000-01-01")
        self.assertEqual(order["roadmap_link"]["due_date"],"2000-01-01")
        self.assertEqual(self.load(order["id"])["deadline_status"],"Overdue")
        self.assertEqual(self.inbox("operations/worker-4"),[])
