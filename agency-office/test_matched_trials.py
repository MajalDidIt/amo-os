import tempfile
import unittest
from pathlib import Path
from office import desk


class MatchedTrials(unittest.TestCase):
    def setUp(self):
        self.path=Path(self.enterContext(tempfile.TemporaryDirectory()))/"ledger"
        self.order=dict(design_seat=1,challenger=2,qa_seat=3,name="Mina",profile_role="Designer",
                        brief="Help the visitor request a review.",tester_lens="first-visit")
        self.keys={s:self.owner("agent-issue",seat_id=s)["token"] for s in
                   ("design/worker-1","design/worker-2","design/observer","qa/worker-3")}

    def owner(self,action,**kw):
        return desk(dict(action=action,**kw),self.path)

    def start(self,**kw):
        return self.owner("trial-start",**(self.order|kw))

    def board(self):
        return self.owner("trial-board")

    def work(self,rid,seat):
        return next(t for t in desk({"action":"agent-inbox"},self.path,agent_token=self.keys[seat])["assignments"] if t["id"]==rid)

    def advance(self,rid,seat,**kw):
        t=self.work(rid,seat)
        return desk(dict(action="agent-decision",id=rid,revision=t["revision"],decision="advance",
                         note="Checked the next step.",**kw),self.path,agent_token=self.keys[seat])

    def review(self,trial):
        versions=[]
        for i,rid in enumerate(trial["runs"],1):
            step="Send the draft." if i==1 else "Attach a marked-up sketch."
            a=self.advance(rid,f"design/worker-{i}",artifact=dict(name="Mina",role="Designer",summary="Reviews layouts.",next_step=step))
            v=a["artifact"]["version"]
            self.advance(rid,"design/observer",artifact_version=v)
            self.advance(rid,"qa/worker-3",artifact_version=v,tester_result=dict(outcome="clear",quote=step,observation="An explicit action."))
            versions.append(v)
        return versions

    def ballot(self,trial,versions,**kw):
        data=dict(id=trial["id"],versions=versions,verified=True,utility="b",creativity="b",
                  quotes=["Send the draft.","marked-up sketch"],reason="Both are actionable; the sketch makes the feedback location visible.")
        return self.owner("trial-record",**(data|kw))

    def test_orders_are_atomic_private_and_pending_until_both_reviews(self):
        with self.assertRaises(ValueError): self.start(challenger=1)
        self.assertFalse(self.owner("list")["runs"])
        t=self.start()
        self.assertEqual(len(t["runs"]),2)
        a=self.work(t["runs"][0],"design/worker-1")
        self.assertNotIn(t["runs"][1],str(a))
        with self.assertRaises(PermissionError):
            desk(dict(action="trial-record",id=t["id"]),self.path,agent_token=self.keys["qa/worker-3"])
        with self.assertRaises(ValueError): self.ballot(t,["a","b"])
        self.assertEqual(self.board()["trials"][0]["state"],"In progress")
        with self.assertRaisesRegex(ValueError,"already"): self.start(brief="  HELP the   visitor request a review. ")

    def test_pair_applies_same_manual_only_route_and_limits_to_both_workers(self):
        trial=self.start(task_level=4,data_sensitivity='confidential',
                         capability_needs=['web_access'],
                         execution_limits={'seconds':30,'output_tokens':200})
        for rid,seat in zip(trial['runs'],('design/worker-1','design/worker-2')):
            task=self.work(rid,seat)
            self.assertEqual(task['task_requirements'],{
                'level':4,'sensitivity':'confidential','capabilities':['web_access']})
            self.assertEqual(task['execution_policy']['route']['decision'],'manual_only')
            self.assertEqual(task['execution_policy']['limits'],{'seconds':30,'output_tokens':200})
            with self.assertRaisesRegex(ValueError,'cannot run'):
                desk(dict(action='agent-execution',operation='claim',id=rid,revision=task['revision']),
                     self.path,agent_token=self.keys[seat])
        self.assertEqual([r['revision'] for r in self.owner('list')['runs']],[0,0])

    def test_invalid_pair_route_is_atomic(self):
        with self.assertRaises(ValueError):
            self.start(task_level=4,data_sensitivity='unexpected')
        self.assertEqual(self.owner('list')['runs'],[])

    def test_pinned_ballot_gates_and_persists_without_advancing_work(self):
        t=self.start()
        versions=self.review(t)
        self.assertEqual(self.owner("list").get("ready_trials"),[{"id":t["id"],"brief":self.order["brief"]}])
        for patch in (dict(versions=list(reversed(versions))),dict(verified=False),dict(quotes=["Made up","marked-up sketch"]),
                      dict(creativity="other")):
            with self.assertRaises(ValueError): self.ballot(t,versions,**patch) if "versions" not in patch else self.ballot(t,patch["versions"])
        self.ballot(t,versions)
        self.assertEqual(self.owner("list").get("ready_trials"),[])
        with self.assertRaises(ValueError): self.ballot(t,versions)
        board=self.board()
        self.assertEqual(board["trials"][0]["receipt"]["versions"],versions)
        self.assertEqual(board["groups"][0]["count"],1)
        self.assertIsNone(board["groups"][0]["results"])
        self.assertEqual([r["status"] for r in self.owner("list")["runs"]],["Section CEO"]*2)
        self.owner("stop",id=t["runs"][0])
        self.assertEqual(self.board()["trials"][0]["state"],"Excluded")
        self.assertEqual(self.board()["groups"][0]["count"],0)

    def test_ten_distinct_briefs_unlock_two_separate_preference_counts(self):
        for i in range(10):
            t=self.start(brief=f"Teach the visitor workflow {i} using the supplied role.")
            self.ballot(t,self.review(t),utility="tie" if i==0 else "a",creativity="b" if i<6 else "tie")
        group=self.board()["groups"][0]
        self.assertEqual(group["results"],dict(utility={"1":9,"2":0,"tie":1},creativity={"1":0,"2":6,"tie":4}))

    def test_vote_threshold_does_not_pool_task_difficulty_or_budgets(self):
        baseline=dict(task_level=2,data_sensitivity="internal")
        for i in range(9):
            trial=self.start(brief=f"Standard profile case {i}.",**baseline)
            self.ballot(trial,self.review(trial))
        harder=self.start(brief="Complex profile case.",task_level=3,data_sensitivity="internal")
        self.ballot(harder,self.review(harder))
        shorter=self.start(brief="Standard case with a smaller execution budget.",
                           execution_limits=dict(seconds=30,output_tokens=200),**baseline)
        self.ballot(shorter,self.review(shorter))

        groups=self.board()["groups"]
        self.assertEqual(sorted(g["count"] for g in groups),[1,1,9])
        self.assertTrue(all(g["results"] is None for g in groups))

        final=self.start(brief="Tenth comparable standard case.",**baseline)
        self.ballot(final,self.review(final))
        groups=self.board()["groups"]
        self.assertEqual(sorted(g["count"] for g in groups),[1,1,10])
        ranked,=[g for g in groups if g["results"] is not None]
        self.assertEqual(ranked["conditions"]["requirements"],dict(level=2,sensitivity="internal",capabilities=[]))
        self.assertEqual(ranked["conditions"]["limits"],dict(seconds=90,output_tokens=2048))
        self.assertEqual(ranked["results"]["creativity"]["2"],10)

    def test_returning_to_the_original_seat_does_not_restore_matched_conditions(self):
        trial=self.start()
        for revision,seat in enumerate((4,1)):
            self.owner("reassign-work",id=trial["runs"][0],seat_number=seat,note="Coverage changed.",
                       revision=revision)
        self.assertEqual(self.board()["trials"][0]["state"],"Excluded")

    def test_owner_can_exclude_a_recorded_case_without_stopping_either_worker(self):
        t=self.start()
        self.ballot(t,self.review(t))
        self.owner("trial-exclude",id=t["id"],reason="Role instructions differed materially.")
        board=self.board()
        self.assertEqual(board["trials"][0]["exclusion"],"Role instructions differed materially.")
        self.assertEqual(board["groups"][0]["count"],0)
        self.assertEqual(board["groups"][0]["excluded"],1)
        self.assertTrue(all(r["status"]=="Section CEO" for r in self.owner("list")["runs"]))
