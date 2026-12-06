"""Exercise the actual macOS launcher against occupied loopback ports."""
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import threading
import unittest

from browser_fixture import fixture


@contextmanager
def serving(server):
    thread = threading.Thread(target=server.serve_forever,
                              kwargs={"poll_interval": .025}, daemon=True)
    thread.start()
    try:
        yield server.server_port
    finally:
        server.shutdown()
        thread.join(timeout=2)


class OtherService(BaseHTTPRequestHandler):
    def do_GET(self):
        body = b'{"ok": true}'
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *_):
        pass


@unittest.skipUnless(sys.platform == "darwin" and shutil.which("lsof"), "needs the macOS launcher")
class LauncherPortTests(unittest.TestCase):
    def launch(self, port):
        with tempfile.TemporaryDirectory() as path:
            root = Path(path)
            launcher = root / "Run Amo Command Center.command"
            shutil.copyfile(Path(__file__).with_name(launcher.name), launcher)
            (root / ".venv/bin").mkdir(parents=True)
            (root / ".venv/bin/python").symlink_to(sys.executable)
            # Record what would be opened, without changing any browser windows.
            opener = root / "open"
            opener.write_text('#!/bin/sh\nprintf "%s\\n" "$1" > opened-url\n')
            opener.chmod(0o700)
            result = subprocess.run(
                ["/bin/zsh", str(launcher)], timeout=6, capture_output=True, text=True,
                env={"PATH": str(root) + ":/usr/bin:/bin:/usr/sbin:/sbin", "PORT": str(port)},
            )
            opened = root / "opened-url"
            return result, opened.read_text().strip() if opened.exists() else None

    def test_another_http_service_is_not_opened_as_office(self):
        with ThreadingHTTPServer(("127.0.0.1", 0), OtherService) as server, serving(server) as port:
            result, url = self.launch(port)
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn(str(port), result.stderr)
        self.assertIsNone(url)

    def test_existing_office_is_opened_without_starting_another(self):
        with fixture(port=0) as listener, serving(listener) as port:
            result, url = self.launch(port)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(url, f"http://127.0.0.1:{port}")
