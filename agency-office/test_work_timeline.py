"""Real disposable-ledger checks: history must survive every review handoff."""
import json
import sqlite3
import tempfile
import unittest
import time
from unittest.mock import patch
from datetime import datetime
from pathlib import Path
from office import desk


class WorkTimelineTests(unittest.TestCase):
    def setUp(self):
        self.path=Path(self.enterContext(tempfile.TemporaryDirectory()))/'ledger'
        self.keys={}

    def owner(self,action,**kw):
        return desk(dict(action=action,**kw),self.path)

    def saved(self,uid):
        return next(r for r in self.owner('list')['runs'] if r['id']==uid)

    def send(self,seat,uid,**kw):
        if seat not in self.keys:
            self.keys[seat]=self.owner('agent-issue',seat_id=seat)['token']
        r=self.saved(uid)
        versions=r.get('profile_versions',[])
        fields=dict(id=uid,revision=r['revision'],decision='advance',note='Checked the approved brief.')
        if versions: fields['artifact_version']=versions[-1]['version']
        return desk(dict(action='agent-decision',**(fields|kw)),self.path,agent_token=self.keys[seat])

    def test_profile_return_and_owner_close_keep_order_actor_version_and_time(self):
        r=self.owner('profile-start',design_seat=1,qa_seat=3,name='Mina',profile_role='Designer',brief='Draft a coworker profile.')
        uid=r['id'];self.assertEqual(len(r.get('timeline',[])),1,'Commission needs a recorded time')
        content=dict(name='Mina',role='Designer',summary='Drafts interfaces.',next_step='Request QA review.')
        self.send('design/worker-1',uid,artifact=content)
        self.send('design/observer',uid)
        self.send('qa/worker-3',uid,decision='return',note='Make the next step specific.')
        first=self.saved(uid)['profile_versions'][0]['version']
        self.send('design/worker-1',uid,artifact=content|{'next_step':'Ask QA to check the approved name and role.'})
        self.send('design/observer',uid);self.send('qa/worker-3',uid);self.send('design/ceo',uid)
        self.owner('tower-next',id=uid,stage='Consultant Room',note='Record the local recommendation.')
        self.send('office/head-chef',uid)
        self.owner('tower-next',id=uid,stage='Owner review',note='Accept the reviewed work.')
        r=self.saved(uid);events=r['timeline']
        self.assertEqual(len(events),len(r['trail']))
        self.assertEqual([(e['actor'],e['from_stage'],e['to_stage']) for e in events[1:4]],[
            ('design/worker-1','Worker','Observer'),('design/observer','Observer','Independent QA'),
            ('qa/worker-3','Independent QA','Worker')])
        self.assertEqual(events[3]['artifact_version'],first)
        self.assertEqual(events[-1]['to_stage'],'Closed')
        self.assertEqual(events[-1]['actor'],'Amo')
        for i,event in enumerate(events):
            self.assertEqual(event['trail_index'],i)
            self.assertIsNotNone(datetime.fromisoformat(event['at']).tzinfo)
        before=json.dumps(r,sort_keys=True)
        self.assertEqual(before,json.dumps(self.saved(uid),sort_keys=True),'Listing must not restamp history')

    def test_new_generic_and_old_legacy_records_do_not_gain_fictional_past_times(self):
        r=self.owner('tower-start',section='Research',seat=2,brief='Review a supplied note.')
        self.send('research/worker-2',r['id'])
        self.owner('stop',id=r['id'],note='Owner stopped this review.')
        events=self.saved(r['id']).get('timeline',[])
        self.assertEqual([e['actor'] for e in events],['Amo','research/worker-2','Amo'])
        self.assertEqual(events[-1]['to_stage'],'Stopped')
        old=dict(id='old',job='Research brief',brief='Old brief',role='Research',risk='low',status='Assigned',trail=['Old untimed entry'])
        with sqlite3.connect(self.path) as conn:conn.execute('INSERT INTO runs VALUES(?,?)',('old',json.dumps(old)))
        self.assertNotIn('timeline',self.saved('old'))
        self.owner('handoff',id='old')
        new=self.saved('old');self.assertEqual(len(new['timeline']),1)
        self.assertEqual(new['timeline'][0]['trail_index'],1)
        self.assertEqual(new['timeline'][0]['actor'],'Amo','Owner-triggered routing is not autonomous CEO evidence')
        self.assertEqual(new['trail'][0],'Old untimed entry')

    def test_invalid_submission_leaves_no_timeline_event(self):
        r=self.owner('profile-start',design_seat=1,qa_seat=3,name='Mina',profile_role='Designer',brief='Draft a profile.')
        with self.assertRaises(ValueError):self.send('design/worker-1',r['id'],artifact={})
        saved=self.saved(r['id'])
        self.assertEqual(len(saved.get('timeline',[])),1)
        self.assertEqual(saved['status'],'Worker')

    def test_owner_reassignment_has_its_own_control_receipt(self):
        r=self.owner('profile-start',design_seat=1,qa_seat=3,name='Mina',profile_role='Designer',brief='Draft a profile.')
        self.owner('reassign-work',id=r['id'],revision=0,seat_number=2,note='Use the second worker.')
        events=self.saved(r['id']).get('timeline',[])
        self.assertEqual(len(events),2)
        self.assertEqual((events[-1]['actor'],events[-1]['kind']),('Amo','control'))

    def test_legacy_local_worker_records_start_and_handoff_without_claiming_an_api_identity(self):
        import office,office_ai
        r=self.owner('assign',job='Interface draft',brief='Build a coworker profile.')
        self.owner('build-profile',id=r['id'])
        with patch.object(office,'DB',self.path),patch.object(office_ai,'model',return_value={
            'headline':'Design coworker profile','responsibility':'Draft the assigned profile.','handoff':'Ask QA to check the source.'}):
            office_ai.start(dict(action='ai-design',id=r['id']))
            deadline=time.monotonic()+2
            while time.monotonic()<deadline and self.saved(r['id'])['status']=='Design working':time.sleep(.01)
            saved=self.saved(r['id'])
            self.assertEqual(saved['status'],'Browser QA')
            self.assertEqual(len(saved.get('timeline',[])),len(saved['trail']))
            self.assertEqual(saved['timeline'][-1]['actor'],'Design (legacy local worker)')
            self.assertEqual(saved['timeline'][-1]['from_stage'],'Design working')
