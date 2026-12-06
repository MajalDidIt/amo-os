"""Task requirements are owner declarations, not inferred from a job title."""
import tempfile
import unittest
from pathlib import Path

from office import desk


class TaskRoutingTests(unittest.TestCase):
    def setUp(self):
        self.path=Path(self.enterContext(tempfile.TemporaryDirectory()))/'office.sqlite'

    def owner(self,action,**fields):
        return desk(dict(action=action,**fields),self.path)

    def commission(self,**fields):
        return self.owner('profile-start',design_seat=1,qa_seat=3,name='Mina',
                          profile_role='Designer',brief='Draft an internal coworker profile.',**fields)

    def test_owner_declared_level_and_data_class_reach_assignment_and_execution_policy(self):
        run=self.commission(task_level=3,data_sensitivity='confidential',
                            capability_needs=['long_documents'])
        self.assertEqual(run['task_requirements'],{
            'level':3,'sensitivity':'confidential','capabilities':['long_documents']})
        key=self.owner('agent-issue',seat_id='design/worker-1')['token']
        inbox=desk(dict(action='agent-inbox'),self.path,agent_token=key)
        self.assertEqual(inbox['assignments'][0]['task_requirements'],run['task_requirements'])
        plan=inbox['assignments'][0]['execution_policy']['route']
        self.assertEqual(plan['decision'],'manual_only')
        self.assertIn('long_documents',plan['unsupported_capabilities'])
        with self.assertRaisesRegex(ValueError,'cannot run'):
            desk(dict(action='agent-execution',operation='claim',id=run['id'],revision=0),
                 self.path,agent_token=key)
        self.assertEqual(self.owner('list')['runs'][0]['revision'],0)

    def test_standard_local_text_claim_snapshots_required_capability_and_privacy(self):
        run=self.commission(task_level=2,data_sensitivity='internal',capability_needs=[])
        key=self.owner('agent-issue',seat_id='design/worker-1')['token']
        claim=desk(dict(action='agent-execution',operation='claim',id=run['id'],revision=0),
                   self.path,agent_token=key)
        route=claim['execution']['route']
        self.assertEqual(route['decision'],'local_draft')
        self.assertEqual(route['required_reasoning'],'standard')
        self.assertEqual(route['cloud_allowed'],False)
        self.assertEqual(route['sensitivity'],'internal')
        self.assertEqual(route,self.owner('list')['runs'][0]['execution']['route'])

    def test_critical_or_financial_work_does_not_start_a_model_claim(self):
        key=self.owner('agent-issue',seat_id='design/worker-1')['token']
        for kwargs in ({'task_level':4,'data_sensitivity':'internal'},
                       {'task_level':2,'data_sensitivity':'financial'}):
            with self.subTest(kwargs=kwargs):
                run=self.commission(**kwargs)
                with self.assertRaisesRegex(ValueError,'cannot run'):
                    desk(dict(action='agent-execution',operation='claim',id=run['id'],revision=0),
                         self.path,agent_token=key)
                self.assertEqual(self.owner('list')['runs'][0]['execution_policy']['route']['decision'],'manual_only')

    def test_bad_declarations_are_rejected_and_old_orders_are_not_falsely_classified(self):
        for kwargs in ({'task_level':True},{'task_level':5},
                       {'data_sensitivity':'publicly-safe'},
                       {'task_level':2,'data_sensitivity':[]},
                       {'capability_needs':['web_access','web_access']},
                       {'capability_needs':['unknown-tool']}):
            with self.subTest(kwargs=kwargs),self.assertRaises(ValueError):
                self.commission(**kwargs)
        old=self.commission()
        self.assertNotIn('task_requirements',old)
        self.assertEqual(self.owner('list')['runs'][0]['execution_policy']['route']['classification'],'unknown')

    def test_execution_input_fingerprint_changes_with_owner_route_declaration(self):
        from work_execution import _fingerprint
        run=self.commission(task_level=2,data_sensitivity='internal')
        changed=dict(run,task_requirements={
            'level':3,'sensitivity':'confidential','capabilities':[]})
        self.assertNotEqual(_fingerprint(run),_fingerprint(changed))
