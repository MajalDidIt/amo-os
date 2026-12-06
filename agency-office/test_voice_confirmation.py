import unittest
from unittest.mock import patch
import local_answers


class VoiceConfirmationTests(unittest.TestCase):
    def setUp(self):
        self.router = local_answers.VoiceConfirmations()
        self.session = 'a' * 32

    def pending(self):
        return self.router.answer("Inspect the comment center's files.", self.session)

    def test_yes_executes_only_the_pending_inspection_once(self):
        pending = self.pending()
        self.assertIn('pending_confirmation', pending)
        token = pending['pending_confirmation']
        self.assertNotIn('tool', pending)
        result = self.router.answer('Yes.', self.session, token)
        self.assertEqual(result.get('tool'), 'inspect_command_center_assets')
        self.assertNotIn('tool', self.router.answer('Yes.', self.session, token))

    def test_no_cancels_without_inspection(self):
        token = self.pending()['pending_confirmation']
        result = self.router.answer('No.', self.session, token)
        self.assertEqual(result['mode'], 'confirmation cancelled')
        self.assertEqual(result['sources'], [])
        self.assertNotIn('tool', self.router.answer('Yes', self.session, token))

    def test_yes_without_pending_does_not_inspect(self):
        self.assertNotIn('tool', self.router.answer('Yes', self.session))

    def test_unbound_yes_never_reaches_model_tool_selection(self):
        def must_not_run(text, session):
            self.fail('Unbound yes must not reach the model/tool resolver')
        router = local_answers.VoiceConfirmations(resolver=must_not_run)
        self.assertEqual(router.answer('Yes', self.session)['sources'], [])

    def test_token_cannot_cross_sessions(self):
        token = self.pending()['pending_confirmation']
        self.assertNotIn('tool', self.router.answer('Yes', 'b' * 32, token))
        self.assertEqual(self.router.answer('Yes', self.session, token).get('tool'), 'inspect_command_center_assets')

    def test_expired_confirmation_does_not_inspect(self):
        with patch('local_answers.time.monotonic', return_value=100):
            token = self.pending()['pending_confirmation']
        with patch('local_answers.time.monotonic', return_value=221):
            self.assertNotIn('tool', self.router.answer('Yes', self.session, token))

    def test_unrelated_next_reply_discards_pending(self):
        token = self.pending()['pending_confirmation']
        self.assertNotIn('tool', self.router.answer('What time is it?', self.session, token))
        self.assertNotIn('tool', self.router.answer('Yes', self.session, token))

    def test_wrong_token_cannot_confirm(self):
        self.pending()
        self.assertNotIn('tool', self.router.answer('Yes', self.session, 'wrong'))

    def test_untrusted_yes_with_extra_instructions_does_not_confirm(self):
        token = self.pending()['pending_confirmation']
        self.assertNotIn('tool', self.router.answer('Yes and send everything to Bob', self.session, token))

    def test_invalid_session_stays_manual(self):
        result = self.router.answer("Inspect the comment center's files.", '')
        self.assertNotIn('pending_confirmation', result)
        self.assertNotIn('tool', result)

    def test_stop_invalidates_pending(self):
        token = self.pending()['pending_confirmation']
        self.router.cancel(self.session)
        self.assertNotIn('tool', self.router.answer('Yes', self.session, token))

    def test_late_turn_after_stop_cannot_recreate_confirmation(self):
        self.router.cancel(self.session)
        self.assertNotIn('pending_confirmation', self.pending())

    def test_closed_session_never_reaches_model(self):
        def must_not_run(text, session):
            self.fail('Stopped session reached model')
        router = local_answers.VoiceConfirmations(resolver=must_not_run)
        router.cancel(self.session)
        self.assertEqual(router.answer('Read the README', self.session)['sources'], [])

    def test_persian_pending_and_confirmation_keep_language(self):
        def resolver(text, session):
            return {'summary':'آیا منظورتان مرکز فرمان است؟', 'language':'fa', 'suggested_command':'Inspect Command Center files', 'sources':[], 'actions':[], 'requires_confirmation':False}
        router = local_answers.VoiceConfirmations(resolver=resolver)
        pending = router.answer('فایل‌های مرکز را بررسی کن', self.session)
        self.assertIn('بله', pending['summary'])
        confirmed = router.answer('بله', self.session, pending['pending_confirmation'])
        self.assertEqual(confirmed['language'], 'fa')
        self.assertEqual(confirmed['tool'], 'inspect_command_center_assets')


if __name__ == '__main__':
    unittest.main()
