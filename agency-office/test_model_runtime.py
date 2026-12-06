import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path
from model_runtime import LocalRuntime


class LocalRuntimeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.source = self.root / 'note.md'
        self.source.write_text('Sample has 17 tasks.\nOwner: Mira\n')
        self.runtime = LocalRuntime(assets={'note': self.source})

    def test_saved_note_reopens_disk_and_never_overwrites(self):
        self.runtime.output = self.root.resolve() / 'output'
        with patch('model_runtime.uuid.uuid4') as identifier:
            identifier.return_value.hex = 'a'*32
            first = self.runtime.save_note('Owner Mira', ['note'], '')
            with self.assertRaises(FileExistsError):
                self.runtime.save_note('Other owner', ['note'], '')
        path = Path(first['path'])
        self.assertIn('Owner Mira', path.read_text())
        path.write_text('Updated on disk')
        self.assertEqual(self.runtime.reread_note(first)[0]['excerpts'][0]['text'], 'Updated on disk')
        self.assertEqual(self.source.read_text(), 'Sample has 17 tasks.\nOwner: Mira\n')

    def tearDown(self):
        self.temp.cleanup()

    def test_unknown_asset_cannot_be_read(self):
        with self.assertRaises(ValueError):
            self.runtime.execute({'action':'read', 'asset_ids':['../../.ssh/id_rsa'], 'query':''})

    def test_write_tool_cannot_be_selected(self):
        with self.assertRaises(ValueError):
            self.runtime.execute({'action':'write', 'asset_ids':['note'], 'query':'overwrite'})

    def test_read_reloads_changed_data_and_provides_lines(self):
        plan = {'action':'read', 'asset_ids':['note'], 'query':''}
        first = self.runtime.execute(plan)
        self.assertEqual(first[0]['excerpts'][0], {'line':1, 'text':'Sample has 17 tasks.'})
        self.source.write_text('Sample has 29 tasks.\n')
        self.assertEqual(self.runtime.execute(plan)[0]['excerpts'][0]['text'], 'Sample has 29 tasks.')

    def test_search_returns_actual_matching_lines(self):
        result = self.runtime.execute({'action':'search', 'asset_ids':[], 'query':'Owner'})
        self.assertIn({'line':2, 'text':'Owner: Mira'}, result[0]['excerpts'])

    def test_symlink_source_is_not_read(self):
        link = self.root / 'link.md'
        link.symlink_to(self.source)
        self.runtime.assets['link'] = link
        with self.assertRaises(ValueError):
            self.runtime.execute({'action':'read', 'asset_ids':['link'], 'query':''})

    def test_credential_line_is_redacted(self):
        self.source.write_text('api_key = ' + 'synthetic-not-a-real-key' + '\nSafe note.\n')
        result = self.runtime.execute({'action':'read', 'asset_ids':['note'], 'query':''})
        self.assertNotIn('synthetic-not-a-real-key', str(result))
        self.assertIn('Safe note.', str(result))

    def test_private_key_block_body_is_not_sent_to_model(self):
        marker = '-----BEGIN ' + 'PRIVATE KEY-----'
        self.source.write_text(marker + '\nSYNTHETIC-NOT-A-KEY\n-----END PRIVATE KEY-----\n')
        result = self.runtime.execute({'action':'read', 'asset_ids':['note'], 'query':''})
        self.assertNotIn('SYNTHETIC-NOT-A-KEY', str(result))

    def test_search_does_not_return_unrelated_partial_word_matches(self):
        result = self.runtime.execute({'action':'search', 'asset_ids':[], 'query':'Cedar tasks'})
        self.assertEqual(result, [])

    def test_session_history_isolated_and_can_be_forgotten(self):
        self.runtime.remember('a'*32, 'What is the sample?', {'summary':'A synthetic note.'})
        self.assertTrue(self.runtime.history('a'*32))
        self.assertEqual(self.runtime.history('b'*32), [])
        self.runtime.forget('a'*32)
        self.assertEqual(self.runtime.history('a'*32), [])

    def test_stopped_session_cannot_restore_history_from_late_result(self):
        self.runtime.forget('a'*32)
        self.runtime.remember('a'*32, 'late question', {'summary':'late response'})
        self.assertEqual(self.runtime.history('a'*32), [])

    def test_oversized_multilingual_prompt_fails_before_network(self):
        with patch('model_runtime.urllib.request.build_opener', side_effect=AssertionError('Oversized prompt reached network')):
            with self.assertRaises(ValueError):
                self.runtime.model([{'role':'user', 'content':'ا'*40000}], {'type':'object'})

    def test_token_budget_preserves_reasonable_long_evidence(self):
        messages = [{'role':'system','content':'evidence '*1500}, {'role':'user','content':'Summarize this evidence.'}]
        self.assertEqual(self.runtime.bounded_messages(messages), messages)

    def test_catalog_previews_are_budgeted_without_losing_asset_ids(self):
        self.source.write_text('A long synthetic description. '*40)
        self.runtime.assets = {f'note-{i}':self.source for i in range(40)}
        def model(messages, schema, limit=650):
            self.runtime.bounded_messages(messages)
            self.assertTrue(all(f'note-{i}' in messages[0]['content'] for i in range(40)))
            return {'action':'respond','asset_ids':[],'query':'','reply':'Hello.','confirm_inspection':False}
        self.runtime.model = model
        self.assertEqual(self.runtime.answer('Hello')['summary'], 'Hello.')


if __name__ == '__main__':
    unittest.main()
