import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import agent_access
from office import desk
from seat_runner import run_once


START = "2030-01-01T00:00:00Z"
BOUNDARY = 1893456000
WORK = dict(design_seat=1,qa_seat=3,name="Mina",profile_role="Designer",brief="Synthetic scheduled work.")


class WorkScheduleTests(unittest.TestCase):
    def setUp(self):
        self.path=Path(self.enterContext(tempfile.TemporaryDirectory()))/"schedule.sqlite"
        self.synthetic="amo_agent_"+"V"*43
        self.owner("list")
        with sqlite3.connect(self.path) as conn:
            agent_access.setup(conn)
            conn.execute("INSERT INTO agent_keys VALUES(?,?,?,?)",("design/worker-1",
                agent_access.digest(self.synthetic),"2026-01-01T00:00:00+00:00","2099-01-01T00:00:00+00:00"))

    def owner(self,action,**fields):
        return desk(dict(action=action,**fields),self.path)

    def seat(self,action,**fields):
        return desk(dict(action=action,**fields),self.path,agent_token=self.synthetic)

    def test_before_start_cannot_claim_submit_or_run_advisory(self):
        run=self.owner("profile-start",**WORK,not_before=START)
        with patch("work_schedule.now",return_value=BOUNDARY-1):
            task=self.seat("agent-inbox")["assignments"][0]
            self.assertEqual(task["start_schedule"],{"not_before":START,"state":"waiting_for_time"})
            with self.assertRaisesRegex(ValueError,"Scheduled"):
                self.seat("agent-execution",operation="claim",id=run["id"],revision=0)
            with self.assertRaisesRegex(ValueError,"Scheduled"):
                self.seat("agent-decision",decision="advance",id=run["id"],revision=0)
            with self.assertRaisesRegex(ValueError,"Scheduled"):
                run_once(lambda _:self.seat("agent-inbox"),lambda *a:self.fail("No early model call"),run["id"])
        self.assertIsNone(self.owner("list")["runs"][0].get("execution"))

    def test_same_queue_after_process_restart_waits_for_explicit_resume_and_claim(self):
        run=self.owner("profile-start",**WORK,not_before=START)
        self.owner("department-pause",section="Design",note="Synthetic pause.")
        command="""import json,sys
from pathlib import Path
from unittest.mock import patch
from office import desk
path=Path(sys.argv[1])
token='amo_agent_'+'V'*43
with patch('work_schedule.now',return_value=1893456000):
    body={'action':'agent-execution','operation':'claim','id':sys.argv[2],'revision':0}
    print(json.dumps(desk({'action':'agent-inbox'},path,agent_token=token)['assignments'][0]['start_schedule']))
    try:
        desk(body,path,agent_token=token)
    except ValueError as error:
        print(str(error))
    else:
        raise AssertionError('Paused claim admitted')
"""
        child=subprocess.run([sys.executable,"-c",command,str(self.path),run["id"]],
                             capture_output=True,text=True,timeout=5)
        self.assertEqual(child.returncode,0,child.stderr)
        status,note=child.stdout.splitlines()
        self.assertEqual(json.loads(status),{"not_before":START,"state":"paused"})
        self.assertIn("paused",note)
        self.owner("department-resume",section="Design",note="Review finished.")
        self.assertIsNone(self.owner("list")["runs"][0].get("execution"))
        with patch("work_schedule.now",return_value=BOUNDARY):
            self.assertEqual(self.seat("agent-inbox")["assignments"][0]["start_schedule"]["state"],"ready")
            claim=self.seat("agent-execution",operation="claim",id=run["id"],revision=0)
        self.assertEqual(claim["execution"]["state"],"Claimed")

    def test_invalid_times_rejected_and_retime_requires_current_unclaimed_revision(self):
        for value in ("2030-01-01", "2030-02-31T12:00:00Z", "2030-01-01T00:00:00+01:00", 42):
            with self.subTest(value=value),self.assertRaisesRegex(ValueError,"UTC"):
                self.owner("profile-start",**WORK,not_before=value)
        run=self.owner("profile-start",**WORK,not_before=START)
        note="Update the synthetic start time."
        later="2030-01-01T01:00:00Z"
        revised=self.owner("schedule-work",id=run["id"],revision=0,not_before=later,note=note)
        self.assertEqual(revised["revision"],1)
        with self.assertRaisesRegex(ValueError,"changed"):
            self.owner("schedule-work",id=run["id"],revision=0,not_before=None,note=note)
        with patch("work_schedule.now",return_value=BOUNDARY+3600):
            self.seat("agent-execution",operation="claim",id=run["id"],revision=1)
            with self.assertRaisesRegex(ValueError,"claim"):
                self.owner("schedule-work",id=run["id"],revision=2,not_before=None,note=note)
