from pathlib import Path
import tempfile
import unittest
import office


class CoordinationOfficeTests(unittest.TestCase):
    def test_owner_case_scoped_manager_recommendation_and_stop(self):
        with tempfile.TemporaryDirectory() as directory:
            db = Path(directory)/'test.sqlite'
            call = lambda action, **data: office.desk(dict(action=action,**data),db)
            source = call('tower-start',section='Design',seat=1,brief='Synthetic component dependency')
            case = call('coordination-open',source_id=source['id'],source_revision=0,
                        departments=['Design','Web Dev'],risk='medium',evidence='Component schema needed.',
                        options='Agree the schema before drafting.')
            token = call('agent-issue',seat_id='office/portfolio-delivery')['token']
            wrong = call('agent-issue',seat_id='office/portfolio-growth')['token']
            def agent(token,action,**fields):
                return office.desk(dict(action=action,**fields),db,agent_token=token)
            self.assertEqual(agent(token,'agent-inbox')['coordination_cases'][0]['id'],case['id'])
            self.assertEqual(agent(wrong,'agent-inbox')['coordination_cases'],[])
            with self.assertRaises(PermissionError):
                agent(wrong,'agent-decision',coordination_id=case['id'],revision=0,note='Wrong manager')
            answer=agent(token,'agent-decision',coordination_id=case['id'],revision=0,note='Use versioned schema.')
            self.assertEqual(answer['status'],'Owner review')
            with self.assertRaises(PermissionError):
                agent(token,'coordination-resolve',id=case['id'],revision=1,note='Self approve')
            final=call('coordination-resolve',id=case['id'],revision=1,note='Planning recommendation accepted.')
            self.assertEqual(final['status'],'Resolved')
            self.assertEqual(call('list')['runs'][0]['status'],'Worker')
            case=call('coordination-open',source_id=source['id'],source_revision=0,
                      departments=['Design','Marketing'],risk='medium',evidence='Two portfolios.',options='Compare priorities.')
            call('stop',id=source['id'],note='Owner stopped source.')
            head=call('agent-issue',seat_id='office/head-chef')['token']
            self.assertEqual(agent(head,'agent-inbox')['coordination_cases'],[])
            with self.assertRaises(ValueError):
                agent(token,'agent-decision',coordination_id=case['id'],revision=0,note='Late reply')
