"""Loopback-only office rehearsal with a temporary ledger; never a launcher."""
from contextlib import contextmanager
from http import HTTPStatus
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from urllib.parse import urlparse

import server


FIXTURE_KEY = "disposable-browser-owner"


class FixtureHandler(server.CommandCenterHandler):
    timeout = 8
    OFFICE_WRITES = frozenset({
        "/api/office", "/api/agents/v1/decision", "/api/agents/v1/execution", "/api/agents/v1/tool","/api/agents/v1/notebook"
    })

    def do_POST(self):
        if urlparse(self.path).path not in self.OFFICE_WRITES:
            self.send_json({"error":"Only office actions are available in this test fixture."},
                           HTTPStatus.METHOD_NOT_ALLOWED)
            return
        super().do_POST()

    def send_head(self):
        if urlparse(self.path).path.startswith("/runtime/"):
            self.send_error(HTTPStatus.NOT_FOUND)
            return None
        return super().send_head()


@contextmanager
def fixture(port=8767):
    if port not in (0,8767):
        raise ValueError("The test fixture may listen only on port 8767 or an ephemeral port.")
    with TemporaryDirectory(prefix="amo-office-rehearsal-") as directory:
        root=Path(directory)
        settings={
            "OFFICE_KEY":FIXTURE_KEY, "RUNTIME":root, "AUDIO":root/"audio", "ACTIVITY":root/"activity.jsonl",
            "INCIDENTS":root/"incidents.json", "CONNECTION_REQUESTS":root/"connection_requests.json",
            "INTEGRATION_STATE":root/"integration_state.json", "PROJECTS":{"Command Center": server.ROOT},
        }
        with patch.object(server.office,"DB",root/"ledger.sqlite"), patch.dict(vars(server),settings):
            with server.ThreadingHTTPServer(("127.0.0.1",port),FixtureHandler) as listener:
                # Join accepted requests before restoring the process-local paths.
                listener.daemon_threads=False
                yield listener


if __name__ == "__main__":
    with fixture() as listener:
        print("Disposable office at http://127.0.0.1:8767; Ctrl-C ends the rehearsal.", flush=True)
        try:
            listener.serve_forever()
        except KeyboardInterrupt:
            pass
