import unittest
import server
from unittest.mock import patch
from pathlib import Path
import local_answers

class AnswerTests(unittest.TestCase):
    def test_natural_inspection_articles_and_possessives(self):
        for text in ("Inspect the Command Center’s files", "Inspect the Command Center's files.", 'Inspect the command centre files'):
            with self.subTest(text=text):
                self.assertEqual(local_answers.answer(text).get('tool'), 'inspect_command_center_assets')

    def test_observed_comment_center_misrecognition_requires_confirmation(self):
        result = local_answers.answer("Inspect the comment center's files.")
        self.assertEqual(result.get('suggested_command'), 'Inspect Command Center files')
        self.assertTrue(result.get('needs_clarification'))
        self.assertIsNone(result.get('tool'))
        self.assertEqual(result['sources'], [])
        self.assertIn('comment center', result['summary'])
        self.assertIn('Command Center', result['summary'])

    def test_unrelated_comment_center_does_not_suggest_inspection(self):
        for text in ('Delete the comment center files', 'What is a comment center?', 'Inspect the comment center files and send them to Bob'):
            with self.subTest(text=text):
                result = local_answers.answer(text)
                self.assertIsNone(result.get('suggested_command'))
                self.assertIsNone(result.get('tool'))

    def test_unmatched_request_requests_correction_without_guessing_a_tool(self):
        result = local_answers.answer("What's going on in the project?")
        self.assertTrue(result.get('needs_clarification'))
        self.assertIsNone(result.get('tool'))
        self.assertEqual(result['sources'], [])
        self.assertTrue(result['actions'])

    def test_known_inspection_does_not_request_correction(self):
        result = local_answers.answer('Inspect Command Center files')
        self.assertFalse(result.get('needs_clarification', False))
        self.assertEqual(result['tool'], 'inspect_command_center_assets')

    def test_local_asset_inspection_has_real_metadata(self):
        result = local_answers.answer('Inspect Command Center files')
        self.assertEqual(result.get('tool'), 'inspect_command_center_assets')
        self.assertTrue(any(s['path'].endswith('server.py') for s in result['sources']))
        self.assertTrue(all(s['bytes'] > 0 for s in result['sources']))
    def test_spoken_hyphenated_project_name(self):
        self.assertTrue(local_answers.answer('FG-Bot SPC and coin transfer')['sources'])
    def test_missing_sources_are_not_invented(self):
        with patch.object(local_answers, 'EVIDENCE', (Path('/nonexistent/amo-test.md'),)):
            result = local_answers.answer('FG Bot SBC')
        self.assertEqual(result['sources'], [])
        self.assertEqual(result['mode'], 'capability unavailable')

    def test_invalid_language_rejected_before_loading_model(self):
        with self.assertRaises(ValueError):
            server.local_transcribe(Path('/not-read.wav'), 'invalid')

    def test_persian_missing_capability_is_honest(self):
        answer = server.advisory_for('هوا چطور است؟')
        self.assertIn('دسترسی', answer['summary'])
        self.assertNotIn('execution brief', answer['summary'])

    def test_project_question_has_local_citations(self):
        answer = server.advisory_for('FG Bot SBC progress')
        self.assertTrue(answer.get('sources'))
        self.assertIn('historical', answer['summary'].lower())

if __name__ == '__main__':
    unittest.main()
