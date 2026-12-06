"""Local-only budget expansion; legacy records and authority stay intact."""
import io
import json
import unittest
from contextlib import redirect_stdout
from types import SimpleNamespace
from unittest.mock import patch

import work_execution
import model_request_child
from seat_runner import run_once, model_message


class LocalBudgetTests(unittest.TestCase):
    def test_new_limits_have_room_but_legacy_policy_stays_pinned(self):
        self.assertEqual(work_execution.limits({}),dict(seconds=90,output_tokens=2048))
        self.assertEqual(work_execution.limits(dict(output_tokens=4096)),dict(seconds=90,output_tokens=4096))
        self.assertEqual(work_execution.policy({})['limits'],dict(seconds=90,output_tokens=320))
        self.assertEqual(work_execution.policy({}).get('context_tokens'),4096)
        self.assertEqual(work_execution.policy(dict(execution_limits=dict(seconds=90,output_tokens=2048))).get('context_tokens'),8192)
        self.assertEqual(work_execution.policy(dict(execution_limits=dict(seconds=30,output_tokens=240)))['limits'],dict(seconds=30,output_tokens=240))
        for value in (4097,True,0,'2048'):
            with self.subTest(value=value),self.assertRaises(ValueError):
                work_execution.limits(dict(output_tokens=value))

    def test_request_child_sends_larger_context_without_changing_model_or_network(self):
        for tokens,context in ((512,4096),(2048,8192),(4096,8192)):
            with self.subTest(tokens=tokens):
                captured=[]
                class Response:
                    def __enter__(self):return self
                    def __exit__(self,*args):return False
                    def read(self,limit):return b'{"message":{"content":"Draft"},"eval_count":1}'
                class Opener:
                    def open(self,request,timeout):
                        captured.append((request.full_url,json.loads(request.data),timeout))
                        return Response()
                data=dict(messages=[dict(role='user',content='Synthetic')],limits=dict(seconds=90,output_tokens=tokens))
                output=io.StringIO()
                with patch.object(model_request_child.sys,'stdin',SimpleNamespace(buffer=io.BytesIO(json.dumps(data).encode()))),patch('model_request_child.urllib.request.build_opener',return_value=Opener()),redirect_stdout(output):
                    model_request_child.main()
                self.assertEqual(json.loads(output.getvalue()).get('message'),dict(content='Draft'))
                url,payload,timeout=captured[0]
                self.assertEqual(url,'http://127.0.0.1:11434/api/chat')
                self.assertEqual(payload['model'],'qwen3.5:4b-q4_K_M')
                self.assertEqual(payload['options']['num_predict'],tokens)
                self.assertEqual(payload['options']['num_ctx'],context)
                self.assertEqual(timeout,90)

    def test_larger_advice_is_returned_but_not_submitted_as_a_decision_note(self):
        task=dict(id='review',kind='section-brief',section='Marketing',status='Worker',brief='Draft only.',revision=0,handoff=None)
        calls=[]
        def office(route,payload=None):
            calls.append(route)
            return dict(seat=dict(role='Worker'),assignments=[task])
        advice='A useful review. '*150
        try:draft,receipt=run_once(office,lambda messages:advice,'review')
        except ValueError as error:self.fail(f'Useful advisory response rejected: {error}')
        self.assertEqual(draft,advice.strip())
        self.assertIsNone(receipt)
        self.assertEqual(calls,['inbox'])
        with self.assertRaises(ValueError):run_once(office,lambda messages:advice,'review',submit=True)
        self.assertNotIn('decision',calls)
        with self.assertRaises(ValueError):run_once(office,lambda messages:'x'*24001,'review')

    def test_usage_accepts_a_prompt_inside_the_expanded_context(self):
        content,out,inputs=model_message(dict(message=dict(content='Draft'),eval_count=20,prompt_eval_count=6000))
        self.assertEqual((content,out,inputs),('Draft',20,6000))


if __name__=='__main__':unittest.main()
