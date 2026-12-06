import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path
import unittest
from unittest.mock import patch


class ManagedRunnerTests(unittest.TestCase):
    def test_request_child_does_not_inherit_owner_or_provider_environment(self):
        from seat_runner import controlled_local_qwen

        markers = ("AMO_ENV_TEST_OWNER", "AMO_ENV_TEST_PROVIDER", "PYTHONPATH", "HTTPS_PROXY")
        observed = (
            "import json, os, sys\n"
            "request=json.load(sys.stdin)\n"
            f"present=[name for name in {markers!r} if name in os.environ]\n"
            "result=json.dumps({'present':present,'input':request['messages'][0]['content']})\n"
            "print(json.dumps({'message':{'content':result},'eval_count':1,'prompt_eval_count':11}))\n"
        )
        spawn = subprocess.Popen
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        program = Path(temporary.name) / 'environment_probe.py'
        program.write_text(observed)

        def observer(command, **options):
            # Spawn a real process with the production launch options. Only
            # replace the Ollama client program, so no model or network is needed.
            from worker_isolation import command as isolated
            return spawn(isolated(program), **options)

        with patch.dict(os.environ, dict.fromkeys(markers, "synthetic-parent-value")), \
                patch("seat_runner.subprocess.Popen", side_effect=observer):
            reply = controlled_local_qwen([{"role": "user", "content": "نمونه"}], None,
                                          {"seconds": 5, "output_tokens": 64}, lambda: True)
        content, tokens = reply[:2]
        self.assertEqual(json.loads(content), {"present": [], "input": "نمونه"})
        self.assertEqual(tokens, 1)
        self.assertEqual(reply[2:], (11,), "The real child bridge dropped the prompt token count")

    def test_draft_only_path_cannot_bypass_the_isolated_child(self):
        from seat_runner import local_qwen
        observed="import json,sys; json.load(sys.stdin); print(json.dumps({'message':{'content':'SAFE DRAFT'},'eval_count':2}))"
        with tempfile.TemporaryDirectory() as directory:
            program=Path(directory)/'draft_probe.py';program.write_text(observed)
            spawn=subprocess.Popen
            def observer(command,**options):
                from worker_isolation import command as isolated
                return spawn(isolated(program),**options)
            with patch('seat_runner.subprocess.Popen',side_effect=observer), patch('seat_runner.json_request',side_effect=AssertionError('Draft bypassed sandbox')):
                self.assertEqual(local_qwen([{'role':'user','content':'Synthetic draft'}]),'SAFE DRAFT')

    def test_deadline_reaps_the_child_and_reports_timeout(self):
        from seat_runner import ModelFailure, supervise_model

        with subprocess.Popen([sys.executable,"-c","import time; time.sleep(20)"],stdin=subprocess.PIPE,
                              stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,text=True) as child:
            with self.assertRaises(ModelFailure) as error:
                supervise_model(child,{},lambda:True,0.12)
            self.assertEqual(error.exception.kind,"timeout")
            self.assertIsNotNone(child.poll())

    def test_loss_of_assignment_reaps_the_running_local_child(self):
        from seat_runner import ModelFailure, supervise_model

        with subprocess.Popen([sys.executable,"-c","import time; time.sleep(20)"],stdin=subprocess.PIPE,
                              stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,text=True) as child:
            checks=[]
            def assignment_is_live():
                checks.append(child.poll() is None)
                return len(checks)==1
            with self.assertRaises(ModelFailure) as error:
                supervise_model(child,{},assignment_is_live,5)
            self.assertEqual(error.exception.kind,"canceled")
            self.assertEqual(checks,[True,True])
            self.assertIsNotNone(child.poll())
            self.assertNotEqual(child.returncode,0)

    def test_managed_worker_uses_owner_limits_and_reports_usage(self):
        from seat_runner import run_claimed

        owner_limits={"seconds":20,"output_tokens":180}
        task={"id":"work","status":"Worker","kind":"department-artifact","section":"Data Analysis",
              "brief":"Total the input.","revision":3,"handoff":None,"artifact":None,
              "source":{"dataset":"Intake","values":[5,8]},"contract":{"label":"Reproducible total",
                  "fields":{"dataset":["Dataset","line",100],"total":["Computed total","integer"]}}}
        submitted=[]
        def office(route,payload=None):
            if route=="inbox":
                return {"seat":{"role":"Worker"},"assignments":[task]}
            if route=="execution" and payload["operation"]=="claim":
                self.assertEqual(payload["revision"],3)
                return dict(task,claim="ticket",revision=4,limits=owner_limits)
            if route=="execution" and payload["operation"]=="check":
                self.assertEqual((payload["claim"],payload["revision"]),("ticket",4))
                return {"execution":{"state":"Claimed"}}
            submitted.append((route,payload))
            return {"status":"Observer"}
        def model(messages,schema,limits,probe):
            self.assertEqual(limits,owner_limits)
            self.assertTrue(probe())
            return json.dumps({"dataset":"Intake","total":13}),45
        draft,result=run_claimed(office,model,"work")
        self.assertEqual((draft["total"],result["status"]),(13,"Observer"))
        route,commit=submitted[0]
        self.assertEqual(route,"decision")
        self.assertEqual((commit["claim"],commit["revision"],commit["output_tokens"]),("ticket",4,45))
        def invalid(*args):
            return "not JSON",12
        with self.assertRaises(ValueError):
            run_claimed(office,invalid,"work")
        self.assertEqual(submitted[1][1]["failure"],"malformed")
        self.assertEqual(len(submitted),2)

    def test_explicit_provider_failure_classes_do_not_become_artifacts(self):
        from seat_runner import ModelFailure, model_message
        cases=[({"done_reason":"length","message":{"content":"partial"}}, "truncated"),
               ({"message":{"refusal":"No"}}, "refused"),
               ({"message":{"content":""}}, "malformed")]
        for packet, expected in cases:
            with self.subTest(expected=expected), self.assertRaises(ModelFailure) as error:
                model_message(packet)
            self.assertEqual(error.exception.kind,expected)
