import unittest
import coordination
import sqlite3


class CoordinationTests(unittest.TestCase):
    def test_routing_precedence_and_no_routine_escalation(self):
        cases = [
            ({'departments': ['Design'], 'risk': 'low'}, 'design/ceo'),
            ({'departments': ['Design', 'Web Dev'], 'risk': 'medium'}, 'office/portfolio-delivery'),
            ({'departments': ['Marketing', 'Research'], 'risk': 'low'}, 'office/portfolio-growth'),
            ({'departments': ['Operations', 'Knowledge'], 'risk': 'low'}, 'office/portfolio-operations'),
            ({'departments': ['Design', 'Marketing'], 'risk': 'medium'}, 'office/head-chef'),
            ({'departments': ['Design'], 'risk': 'high'}, 'Amo'),
            ({'departments': ['Design'], 'risk': 'unknown'}, 'Amo'),
            ({'departments': ['Design'], 'risk': 'low', 'action': 'spending'}, 'Amo'),
            ({'departments': ['Design'], 'risk': 'low', 'review_subject': 'office/head-chef'}, 'Amo'),
        ]
        for data, expected in cases:
            with self.subTest(data=data):
                self.assertEqual(coordination.route(**data)['coordinator'], expected)
        self.assertFalse(coordination.route(['Design'], 'low')['case_required'])

    def test_stopped_or_paused_has_no_dispatch(self):
        for field in ('stopped', 'paused'):
            result = coordination.route(['Design', 'Web Dev'], 'medium', **{field: True})
            self.assertIsNone(result['coordinator'])
            self.assertEqual(result['decision'], 'blocked')

    def test_invalid_departments_or_risk_fail_closed(self):
        for departments, risk in [([], 'low'), (['Invented'], 'low'), (['Design', 'Design'], 'low'), (['Design'], 'safe')]:
            with self.assertRaises(ValueError):
                coordination.route(departments, risk)

    def test_review_bypasses_the_subject(self):
        result = coordination.route(['Design', 'Web Dev'], 'low',
                                    review_subject='office/portfolio-delivery')
        self.assertEqual(result['coordinator'], 'Amo')

    def test_head_waits_for_affected_managers_positions(self):
        source=dict(id='source',revision=0,status='Section CEO',section='Design')
        with sqlite3.connect(':memory:') as conn:
            case=coordination.open_case(conn,source,dict(source_revision=0,
                departments=['Design','Marketing'],risk='medium',evidence='Competing delivery priorities.',options='Compare two sequences.'))
            self.assertEqual(case['status'],'Portfolio consultation')
            with self.assertRaises(PermissionError):
                coordination.recommend(conn,case['id'],'office/head-chef',0,'Skip managers',source)
            case=coordination.recommend(conn,case['id'],'office/portfolio-delivery',0,'Need interface first.',source)
            self.assertEqual(case['status'],'Portfolio consultation')
            with self.assertRaises(PermissionError):
                coordination.recommend(conn,case['id'],'office/portfolio-delivery',1,'Duplicate position',source)
            case=coordination.recommend(conn,case['id'],'office/portfolio-growth',1,'Need campaign evidence first.',source)
            self.assertEqual(case['status'],'Coordination')
            self.assertEqual(len(case['positions']),2)
            case=coordination.recommend(conn,case['id'],'office/head-chef',2,'Resolve by evidence availability.',source)
            self.assertEqual(case['status'],'Owner review')

    def test_versioned_case_rejects_wrong_actor_stale_write_and_source_stop(self):
        source = dict(id='source', revision=3, status='Section CEO', section='Design')
        with sqlite3.connect(':memory:') as conn:
            data = dict(source_revision=3, departments=['Design', 'Web Dev'], risk='medium',
                        evidence='A shared interface depends on the component API.',
                        options='Agree the component contract before drafting.')
            case = coordination.open_case(conn, source, data)
            self.assertEqual(case['coordinator'], 'office/portfolio-delivery')
            with self.assertRaises(PermissionError):
                coordination.recommend(conn, case['id'], 'design/ceo', 0, 'wrong actor', source)
            with self.assertRaises(ValueError):
                coordination.recommend(conn, case['id'], case['coordinator'], 1, 'stale', source)
            with self.assertRaises(ValueError):
                coordination.recommend(conn, case['id'], case['coordinator'], 0, 'stopped', dict(source,status='Stopped'))
            result = coordination.recommend(conn, case['id'], case['coordinator'], 0, 'Use the shared contract.', source)
            self.assertEqual(result['status'], 'Owner review')
            self.assertEqual(result['recommendation']['actor'], case['coordinator'])
            self.assertEqual(coordination.resolve(conn,case['id'],1,'Accept for planning only.')['status'], 'Resolved')

    def test_routine_case_is_not_inserted_and_duplicate_case_is_rejected(self):
        source = dict(id='source',revision=0,status='Section CEO',section='Design')
        with sqlite3.connect(':memory:') as conn:
            base = dict(source_revision=0,departments=['Design'],risk='low',evidence='Approved fact.',options='Review locally.')
            self.assertFalse(coordination.open_case(conn,source,base)['case_required'])
            case = coordination.open_case(conn,source,dict(base,departments=['Design','Web Dev']))
            with self.assertRaises(ValueError):
                coordination.open_case(conn,source,dict(base,departments=['Design','Web Dev']))
            coordination.stop(conn,case['id'],0,'Owner stopped coordination.')
            with self.assertRaises(ValueError):
                coordination.recommend(conn,case['id'],case['coordinator'],1,'Late answer',source)
