import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest.mock import patch

from office import desk


class ExecutionTests(unittest.TestCase):
    def setUp(self):
        state=self.enterContext(tempfile.TemporaryDirectory())
        self.path=Path(state)/"ledger"
        self.keys={seat:self.owner("agent-issue",seat_id=seat)["token"] for seat in
                   ("data-analysis/worker-1","data-analysis/worker-2","data-analysis/observer",
                    "qa/worker-3","qa/worker-4")}
        self.job=self.owner("work-start",template="data-totals",worker_seat=1,qa_seat=3,
             brief="Total the supplied numbers.",source={"subject":"Intake","dataset":"Sample","values":[5,8]},
             execution_limits={"seconds":30,"output_tokens":240})
        self.artifact={"dataset":"Sample","method":"Sum the supplied numbers.","total":13}

    def owner(self,action,**kw):
        return desk(dict(action=action,**kw),self.path)

    def agent(self,seat,action,**kw):
        return desk(dict(action=action,**kw),self.path,agent_token=self.keys[seat])

    def claim(self,seat="data-analysis/worker-1",revision=0):
        return self.agent(seat,"agent-execution",operation="claim",id=self.job["id"],revision=revision)

    def decide(self,revision,**extra):
        return self.agent("data-analysis/worker-1","agent-decision",id=self.job["id"],revision=revision,
                          decision="advance",note="Local draft complete.",artifact=self.artifact,**extra)

    def test_input_usage_requires_active_claim_and_persists_only_valid_count(self):
        with self.assertRaisesRegex(ValueError,"live execution claim"):
            self.decide(0,input_tokens=120)
        ticket=self.claim()
        for invalid in (True,-1,8193,"120"):
            with self.subTest(invalid=invalid),self.assertRaisesRegex(ValueError,"input token"):
                self.decide(ticket["revision"],claim=ticket["claim"],input_tokens=invalid)
        self.assertEqual(self.owner("list")["runs"][0]["execution"]["state"],"Claimed")
        committed=self.decide(ticket["revision"],claim=ticket["claim"],input_tokens=120,output_tokens=25)
        receipt=self.owner("list")["runs"][0]["execution"]
        self.assertEqual(receipt["reported_input_tokens"],120)
        self.assertEqual(receipt["reported_output_tokens"],25)
        self.assertEqual(receipt["output_version"],committed["artifact"]["version"])
        sheet=self.agent("data-analysis/observer","agent-notebook",id=self.job["id"],
                         revision=committed["revision"],operation="read")["markdown"]
        self.assertIn("Input tokens: 120",sheet)

    def test_racing_claims_have_one_winner_and_no_public_ticket(self):
        def claim(_):
            try: return self.claim()
            except ValueError: return None
        with ThreadPoolExecutor(2) as pool:
            results=[v for v in pool.map(claim,range(2)) if v]
        self.assertEqual(len(results),1)
        ticket=results[0]
        self.assertEqual(ticket["limits"],{"seconds":30,"output_tokens":240})
        row=self.owner("list")["runs"][0]
        self.assertEqual(row["execution"]["state"],"Claimed")
        self.assertNotIn(ticket["claim"],str(row))
        with self.assertRaises(PermissionError):
            self.decide(ticket["revision"])
        completed=self.decide(ticket["revision"],claim=ticket["claim"],output_tokens=86)
        self.assertEqual(completed["status"],"Observer")
        run=self.owner("list")["runs"][0]
        receipt=run["execution"]
        self.assertEqual(receipt["state"],"Completed")
        self.assertEqual(receipt["model"],"qwen3.5:4b-q4_K_M")
        self.assertEqual(receipt["output_version"],completed["artifact"]["version"])
        self.assertEqual(len(receipt["source_digest"]),64)
        sheet=self.agent("data-analysis/observer","agent-notebook",id=self.job["id"],revision=completed["revision"],operation="read")["markdown"]
        self.assertIn("Output tokens: 86",sheet)
        self.assertIn(receipt["output_version"],sheet)
        self.assertNotIn(ticket["claim"],sheet)

    def test_expired_claim_is_recoverable_without_accepting_late_result(self):
        with patch("work_execution.now",return_value=1000):
            first=self.claim()
        with patch("work_execution.now",return_value=1030):
            run=self.owner("list")["runs"][0]
            self.assertEqual(run["execution"]["state"],"Expired")
            with self.assertRaises(ValueError):
                self.decide(first["revision"],claim=first["claim"])
            second=self.claim(revision=first["revision"])
            self.assertNotEqual(second["claim"],first["claim"])
            with self.assertRaises(PermissionError):
                self.decide(second["revision"],claim=first["claim"])
            self.assertEqual(self.decide(second["revision"],claim=second["claim"])["status"],"Observer")
        self.assertEqual(self.owner("list")["runs"][0]["execution_history"][0]["state"],"Expired")

    def test_failure_is_typed_recoverable_and_has_no_raw_model_output(self):
        claim=self.claim()
        failed=self.agent("data-analysis/worker-1","agent-execution",operation="fail",id=self.job["id"],
                          revision=claim["revision"],claim=claim["claim"],failure="malformed",
                          raw_output="should not enter the ledger")
        row=self.owner("list")["runs"][0]
        self.assertEqual((row["status"],row["execution"]["failure"]),("Worker","malformed"))
        self.assertNotIn("should not enter the ledger",str(row))
        self.assertEqual(self.claim(revision=failed["revision"])["execution"]["state"],"Claimed")

    def test_reassign_kills_old_authority_and_stop_withdraws_new_claim(self):
        old=self.claim()
        reassigned=self.owner("reassign-work",id=self.job["id"],revision=old["revision"],
                              seat_number=2,note="Move to the next shift.")
        inbox=self.agent("data-analysis/worker-1","agent-inbox")
        self.assertFalse(inbox["assignments"])
        with self.assertRaises(PermissionError):
            self.decide(old["revision"],claim=old["claim"])
        fresh=self.claim(seat="data-analysis/worker-2",revision=reassigned["revision"])
        stopped=self.owner("stop",id=self.job["id"],note="Pause the pilot.")
        self.assertEqual(stopped["execution"]["state"],"Stopped")
        self.assertEqual(stopped["stop_reason"],"Pause the pilot.")
        with self.assertRaises(PermissionError):
            self.agent("data-analysis/worker-2","agent-execution",operation="check",
                       id=self.job["id"],revision=fresh["revision"],claim=fresh["claim"])

    def test_explicit_cancel_releases_claim_without_closing_order(self):
        ticket=self.claim()
        released=self.owner("cancel-execution",id=self.job["id"],revision=ticket["revision"],
                            note="Switch to manual drafting.")
        self.assertEqual(released["execution"]["state"],"Canceled")
        with self.assertRaises(ValueError):
            self.decide(ticket["revision"],claim=ticket["claim"])
        self.assertEqual(self.decide(released["revision"])["status"],"Observer")

    def test_department_pause_revokes_claim_and_preserves_assignment_evidence(self):
        ticket=self.claim()
        paused=self.owner("department-pause",section="Data Analysis",note="Hold model drafts for source review.")
        self.assertEqual(paused["section"],"Data Analysis")
        self.assertTrue(paused["paused"])
        row=self.owner("list")["runs"][0]
        self.assertEqual(row["execution"]["state"],"Canceled")
        self.assertEqual(row["status"],"Worker")
        self.assertIn("Hold model drafts",str(row["trail"]))
        with self.assertRaises((PermissionError,ValueError)):
            self.decide(ticket["revision"],claim=ticket["claim"])
        inbox=self.agent("data-analysis/worker-1","agent-inbox")
        self.assertEqual([x["id"] for x in inbox["assignments"]],[self.job["id"]])
        note=self.agent("data-analysis/worker-1","agent-notebook",id=self.job["id"],
                        revision=row["revision"],operation="read")
        self.assertIn("Total the supplied numbers",note["markdown"])
        with self.assertRaises(ValueError):
            self.claim(revision=row["revision"])
        resumed=self.owner("department-resume",section="Data Analysis",note="Source reviewed.")
        self.assertFalse(resumed["paused"])
        self.assertEqual(self.claim(revision=row["revision"])["execution"]["state"],"Claimed")

    def test_department_pause_keeps_review_open_and_other_floor_claimable(self):
        reviewed=self.decide(0)
        version=reviewed["artifact"]["version"]
        self.owner("department-pause",section="Data Analysis",note="Pause fresh model work.")
        observer=self.agent("data-analysis/observer","agent-decision",id=self.job["id"],
                            revision=reviewed["revision"],decision="advance",artifact_version=version,
                            note="Source and total match.")
        self.assertEqual(observer["status"],"Independent QA")
        self.assertEqual(self.agent("qa/worker-3","agent-inbox")["assignments"][0]["id"],self.job["id"])
        other=self.owner("work-start",template="marketing-draft",worker_seat=1,qa_seat=3,
                         brief="Draft from the approved claim.",source={"subject":"Internal release",
                         "audience":"Staff","approved_claim":"Runs locally"})
        self.keys["marketing/worker-1"]=self.owner("agent-issue",seat_id="marketing/worker-1")["token"]
        claim=self.agent("marketing/worker-1","agent-execution",operation="claim",
                         id=other["id"],revision=0)
        self.assertEqual(claim["execution"]["state"],"Claimed")
        with self.assertRaises(PermissionError):
            self.agent("data-analysis/worker-1","department-resume",section="Data Analysis",note="No authority.")

    def test_department_pause_cancels_every_claim_in_section(self):
        first=self.claim()
        second_job=self.owner("work-start",template="data-totals",worker_seat=2,qa_seat=4,
                              brief="Check the second approved set.",source={"subject":"Second",
                              "dataset":"Synthetic B","values":[3,4]})
        second=self.agent("data-analysis/worker-2","agent-execution",operation="claim",
                          id=second_job["id"],revision=0)
        result=self.owner("department-pause",section="Data Analysis",note="Review both sources.")
        self.assertEqual(result["canceled_claims"],2)
        rows={run["id"]:run for run in self.owner("list")["runs"]}
        self.assertEqual([rows[run_id]["execution"]["state"] for run_id in (self.job["id"],second_job["id"])],
                         ["Canceled","Canceled"])
        self.assertNotEqual(first["revision"],rows[self.job["id"]]["revision"])
        self.assertNotEqual(second["revision"],rows[second_job["id"]]["revision"])

    def test_owner_limits_cannot_be_extended_by_worker(self):
        with self.assertRaises(ValueError):
            self.owner("work-start",template="data-totals",worker_seat=1,qa_seat=3,
                       brief="Don't run",source=self.job["source"],execution_limits={"seconds":900,"output_tokens":900})
        with self.assertRaises(ValueError):
            self.agent("data-analysis/worker-1","agent-execution",operation="claim",id=self.job["id"],
                       revision=0,limits={"seconds":120})
        ticket=self.claim()
        with self.assertRaises(ValueError):
            self.decide(ticket["revision"],claim=ticket["claim"],output_tokens=241)

    def test_receipt_history_distinguishes_all_provider_failures_across_retry(self):
        revision=0
        for reason in ("timeout","refused","truncated","malformed"):
            lease=self.claim(revision=revision)
            failed=self.agent("data-analysis/worker-1","agent-execution",operation="fail",id=self.job["id"],
                              revision=lease["revision"],claim=lease["claim"],failure=reason)
            revision=failed["revision"]
        row=self.owner("list")["runs"][0]
        self.assertEqual([x["failure"] for x in row["execution_history"]+[row["execution"]]],
                         ["timeout","refused","truncated","malformed"])
