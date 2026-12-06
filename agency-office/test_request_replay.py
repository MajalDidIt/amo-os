"""A repeated successful HTTP decision gets its original receipt, not a second write."""
import tempfile
import unittest
import uuid
import json
import http.client
import threading
from contextlib import closing
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from office import desk


class RequestReplayTests(unittest.TestCase):
    def setUp(self):
        self.path=Path(self.enterContext(tempfile.TemporaryDirectory()))/'ledger.sqlite'

    def owner(self,action,**fields):
        return desk(dict(action=action,**fields),self.path)

    def seat(self,token,action,**fields):
        return desk(dict(action=action,**fields),self.path,agent_token=token)

    def start_profile(self,**fields):
        return self.owner('profile-start',**(dict(design_seat=1,qa_seat=3,name='Mina',
                          profile_role='Designer',brief='Draft an internal profile.')|fields))

    def test_owner_commission_replay_returns_original_receipt_after_restart(self):
        request=dict(request_id=str(uuid.uuid4()),design_seat=1,qa_seat=3,name='Mina',
                     profile_role='Designer',brief='Draft an internal profile.')
        first=self.owner('profile-start',**request)
        second=self.owner('profile-start',**request)
        self.assertEqual(second,first)
        self.assertEqual([x['id'] for x in self.owner('list')['runs']],[first['id']])

    def test_racing_same_request_creates_only_one_order(self):
        request=dict(request_id=str(uuid.uuid4()),design_seat=1,qa_seat=3,name='Mina',
                     profile_role='Designer',brief='Draft an internal profile.')
        with ThreadPoolExecutor(2) as pool:
            receipts=list(pool.map(lambda _:self.owner('profile-start',**request),range(2)))
        self.assertEqual(receipts[0],receipts[1])
        self.assertEqual(len(self.owner('list')['runs']),1)

    def test_worker_handoff_replay_survives_stage_change_without_new_version(self):
        token=self.owner('agent-issue',seat_id='design/worker-1')['token']
        run=self.start_profile()
        payload=dict(request_id=str(uuid.uuid4()),id=run['id'],revision=0,decision='advance',
                     note='Checked facts.',artifact={
                         'name':'Mina','role':'Designer','summary':'Drafts interfaces.',
                         'next_step':'Ask QA to review.'})
        first=self.seat(token,'agent-decision',**payload)
        replay=self.seat(token,'agent-decision',**payload)
        self.assertEqual(replay,first)
        current=self.owner('list')['runs'][0]
        self.assertEqual(current['revision'],1)
        self.assertEqual(len(current['profile_versions']),1)
        self.assertEqual(len(current['trail']),2)

    def test_conflicting_reuse_and_unsupported_replay_are_rejected(self):
        key=str(uuid.uuid4())
        first=self.start_profile(request_id=key)
        with self.assertRaisesRegex(ValueError,'different request'):
            self.start_profile(request_id=key,brief='A different job.')
        self.assertEqual(len(self.owner('list')['runs']),1)
        with self.assertRaisesRegex(ValueError,'not available'):
            self.owner('agent-issue',seat_id='design/worker-1',request_id=str(uuid.uuid4()))
        self.assertEqual(self.owner('list')['runs'][0]['id'],first['id'])

    def test_owner_stop_replay_returns_same_closed_receipt(self):
        run=self.start_profile()
        request=dict(id=run['id'],note='Stop for review.',request_id=str(uuid.uuid4()))
        first=self.owner('stop',**request)
        self.assertEqual(self.owner('stop',**request),first)
        current=self.owner('list')['runs'][0]
        self.assertEqual(current['status'],'Stopped')
        self.assertEqual(current['trail'].count('Amo stopped the run: Stop for review.'),1)

    def test_failed_attempt_does_not_reserve_request_id(self):
        token=self.owner('agent-issue',seat_id='design/worker-1')['token']
        run=self.start_profile()
        key=str(uuid.uuid4())
        with self.assertRaises(ValueError):
            self.seat(token,'agent-decision',request_id=key,id=run['id'],revision=0,
                      decision='advance',note='Invalid artifact.',artifact={'name':'Mina'})
        result=self.seat(token,'agent-decision',request_id=key,id=run['id'],revision=0,
                         decision='advance',note='Corrected artifact.',artifact={
                             'name':'Mina','role':'Designer','summary':'Drafts interfaces.',
                             'next_step':'Ask QA to review.'})
        self.assertEqual(result['status'],'Observer')

    def test_http_replay_receipt_identifies_original_request_without_duplicate(self):
        from browser_fixture import fixture, FIXTURE_KEY
        with fixture(port=0) as listener:
            thread=threading.Thread(target=listener.serve_forever,
                                    kwargs={'poll_interval':.01},daemon=True)
            thread.start()
            try:
                port=listener.server_port
                request=dict(action='profile-start',request_id=str(uuid.uuid4()),
                             design_seat=1,qa_seat=3,name='Mina',profile_role='Designer',
                             brief='Draft one profile.')
                def call(payload):
                    with closing(http.client.HTTPConnection('127.0.0.1',port,timeout=3)) as client:
                        client.request('POST','/api/office',json.dumps(payload),{
                            'Content-Type':'application/json','X-Office-Owner':FIXTURE_KEY,
                            'Origin':f'http://127.0.0.1:{port}'})
                        reply=client.getresponse()
                        return reply.status,json.loads(reply.read())
                first=call(request)
                replay=call(request)
                self.assertEqual(first,replay)
                self.assertEqual(first[0],200)
                self.assertEqual(first[1]['request_id'],request['request_id'])
                with closing(http.client.HTTPConnection('127.0.0.1',port,timeout=3)) as client:
                    client.request('GET','/api/office',headers={'X-Office-Owner':FIXTURE_KEY})
                    current=json.loads(client.getresponse().read())
                self.assertEqual([x['id'] for x in current['runs']],[first[1]['id']])
            finally:
                listener.shutdown();thread.join(timeout=3)
