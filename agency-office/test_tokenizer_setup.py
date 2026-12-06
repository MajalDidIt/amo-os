"""Owner chat must fail closed when local tokenizer setup is incomplete."""
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import model_runtime


class TokenizerSetupTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.cache = patch.object(model_runtime, '_tokenizer', None)
        self.cache.start()
        self.addCleanup(self.cache.stop)
        self.runtime = model_runtime.LocalRuntime(assets={})

    def test_explicit_missing_file_gives_setup_error_before_network(self):
        with patch.dict(os.environ, {'AMO_TOKENIZER_PATH': str(self.root / 'absent.json')}), patch('model_runtime.urllib.request.build_opener', side_effect=AssertionError('Setup failure reached network')):
            with self.assertRaisesRegex(ValueError, 'AMO_TOKENIZER_PATH'):
                self.runtime.model([{'role': 'user', 'content': 'hello'}], {})

    def test_invalid_explicit_file_is_not_silently_replaced(self):
        path = self.root / 'bad.json'
        path.write_text('not a tokenizer')
        with patch.dict(os.environ, {'AMO_TOKENIZER_PATH': str(path)}):
            with self.assertRaisesRegex(ValueError, 'local tokenizer'):
                self.runtime.bounded_messages([{'role': 'user', 'content': 'hello'}])

    def test_explicit_local_file_enforces_budget(self):
        from tokenizers import Tokenizer, models, pre_tokenizers
        tokenizer = Tokenizer(models.WordLevel({'[UNK]': 0, 'hello': 1}, unk_token='[UNK]'))
        # Deliberately count individual characters: the old Qwen default counts
        # this repeated word much more cheaply and would wrongly admit it.
        tokenizer.pre_tokenizer = pre_tokenizers.Split('', behavior='isolated')
        path = self.root / 'tokenizer.json'
        tokenizer.save(str(path))
        with patch.dict(os.environ, {'AMO_TOKENIZER_PATH': str(path)}):
            short = [{'role': 'user', 'content': 'hello'}]
            self.assertEqual(self.runtime.bounded_messages(short), short)
            with self.assertRaisesRegex(ValueError, 'context budget'):
                self.runtime.bounded_messages([{'role': 'user', 'content': 'hello ' * 1600}])
