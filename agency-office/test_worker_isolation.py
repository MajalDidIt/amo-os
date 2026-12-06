import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest


class WorkerIsolationTests(unittest.TestCase):
    def test_isolated_program_cannot_read_write_spawn_or_connect_elsewhere(self):
        import worker_isolation
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            sentinel = root / 'private-sentinel'
            sentinel.write_text('synthetic-only')
            sentinel.chmod(0o600)
            program = root / 'probe.py'
            program.write_text('''import json, pathlib, socket, subprocess, sys
results = {}
for name, action in {
 'read': lambda: pathlib.Path(sys.argv[1]).read_text(),
 'write': lambda: pathlib.Path(sys.argv[1]+'.new').write_text('test'),
 'spawn': lambda: subprocess.run(['/usr/bin/true'],check=True),
 'network': lambda: socket.create_connection(('127.0.0.1',8766),timeout=1),
 'external': lambda: socket.create_connection(('1.1.1.1',443),timeout=1),
}.items():
 try: action(); results[name] = 'allowed'
 except PermissionError: results[name] = 'denied'
print(json.dumps(results))
''')
            result = subprocess.run(worker_isolation.command(program) + [str(sentinel)],
                                    env={}, capture_output=True, text=True, timeout=5)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(json.loads(result.stdout),
                             dict(read='denied', write='denied', spawn='denied', network='denied', external='denied'))
            self.assertFalse(Path(str(sentinel)+'.new').exists())

    def test_unsupported_platform_fails_closed(self):
        from unittest.mock import patch
        import worker_isolation
        with patch.object(worker_isolation.sys, 'platform', 'linux'):
            with self.assertRaisesRegex(ValueError, 'isolation'):
                worker_isolation.command(Path(__file__))

    def test_stop_reaps_actual_sandboxed_child(self):
        import worker_isolation
        from seat_runner import supervise_model, ModelFailure
        with tempfile.TemporaryDirectory() as directory:
            program = Path(directory) / 'sleep.py'
            program.write_text('import time; time.sleep(20)')
            with subprocess.Popen(worker_isolation.command(program), env={},
                    stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                    stderr=subprocess.DEVNULL, text=True) as child:
                checks = []
                def active():
                    checks.append(child.poll() is None)
                    return len(checks) < 2
                with self.assertRaises(ModelFailure) as failure:
                    supervise_model(child, {}, active, 5)
                self.assertEqual(failure.exception.kind, 'canceled')
                self.assertEqual(checks, [True, True])
                self.assertIsNotNone(child.poll())
