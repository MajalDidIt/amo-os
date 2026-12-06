import http.client
import json
import threading
import unittest

import server


class BrowserFixtureTests(unittest.TestCase):
    def test_running_build_keeps_its_browser_assets_when_source_changes(self):
        from pathlib import Path
        import subprocess
        import sys
        from tempfile import TemporaryDirectory
        from zipfile import ZipFile
        from owner_export import export_sources

        with TemporaryDirectory() as directory:
            root = Path(directory)
            archive = root / "source.zip"
            export_sources(server.ROOT, archive)
            extracted = root / "app"
            with ZipFile(archive) as source:
                source.extractall(extracted)
            result = subprocess.run([sys.executable, "-B", "-c", """
import hashlib, http.client, json, threading
from pathlib import Path
import server

with server.ThreadingHTTPServer(("127.0.0.1", 0), server.CommandCenterHandler) as listener:
    thread = threading.Thread(target=listener.serve_forever,
                              kwargs={"poll_interval": .025}, daemon=True)
    thread.start()
    try:
        def asset(method, path):
            conn = http.client.HTTPConnection("127.0.0.1", listener.server_port, timeout=2)
            try:
                conn.request(method, path)
                response = conn.getresponse()
                body = response.read()
                return (response.status, response.getheader("X-Amo-Build"),
                        response.getheader("Content-Type"), int(response.getheader("Content-Length")),
                        hashlib.sha256(body).hexdigest())
            finally:
                conn.close()
        baseline = asset("GET", "/atlas-interiors.js")
        Path("atlas-interiors.js").write_bytes(b"// edited after startup")
        after = asset("GET", "/atlas-interiors.js?floor=19")
        head = asset("HEAD", "/atlas-interiors.js")
        print(json.dumps({"baseline": baseline, "after": after, "head": head}))
    finally:
        listener.shutdown()
        thread.join(timeout=2)
"""], cwd=extracted, capture_output=True, text=True, timeout=8, check=True)
        checks = json.loads(result.stdout.splitlines()[-1])
        self.assertEqual(checks["baseline"][0], 200)
        self.assertEqual(checks["after"], checks["baseline"],
                         "A source edit changed served bytes under the same X-Amo-Build")
        self.assertEqual(checks["head"][:4], checks["baseline"][:4])

    def test_retirement_http_requires_owner_and_current_preview(self):
        from browser_fixture import fixture, FIXTURE_KEY

        with fixture(port=0) as listener:
            thread=threading.Thread(target=listener.serve_forever,kwargs={"poll_interval":.01},daemon=True)
            thread.start()
            port=listener.server_port
            owner={"Content-Type":"application/json","X-Office-Owner":FIXTURE_KEY,"Origin":f"http://127.0.0.1:{port}"}
            target="design/worker-1"
            try:
                with __import__("contextlib").closing(http.client.HTTPConnection("127.0.0.1",port,timeout=3)) as conn:
                    def post(action, *, headers=owner, **fields):
                        conn.request("POST","/api/office",json.dumps(dict(action=action,**fields)),headers)
                        response=conn.getresponse()
                        return response.status,json.loads(response.read())

                    status,preview=post("agent-retirement-preview",seat_id=target)
                    self.assertEqual(status,200)
                    fields=dict(seat_id=target,confirm_seat=target,expected_preview=preview["revision"],
                                note="Disposable HTTP retirement.")
                    self.assertEqual(post("agent-retire",headers={"Content-Type":"application/json"},**fields)[0],403)
                    self.assertEqual(post("agent-retire",headers=dict(owner,Origin="http://127.0.0.1:1"),**fields)[0],403)
                    self.assertEqual(post("agent-retirement-preview",seat_id=target),(200,preview))
                    status,receipt=post("agent-retire",**fields)
                    self.assertEqual(status,200)
                    self.assertEqual(receipt["credential"],"retired")
                    status,roster=post("agent-directory")
                    self.assertEqual(status,200)
                    self.assertEqual(next(s for s in roster["seats"] if s["id"]==target)["credential"],"retired")
            finally:
                listener.shutdown()
                thread.join()

    def test_build_identity_changes_for_office_code_not_private_state(self):
        from pathlib import Path
        from tempfile import TemporaryDirectory
        import shutil
        self.assertTrue(callable(getattr(server,"build_identity",None)),"No office-wide build identity")
        self.assertIn("task_routing.py",server.BUILD_FILES)
        self.assertIn("request_replay.py",server.BUILD_FILES)
        self.assertIn("startup_diagnostics.py",server.BUILD_FILES)
        with TemporaryDirectory() as path:
            root=Path(path)
            for name in server.BUILD_FILES:
                target=root/name
                target.parent.mkdir(parents=True,exist_ok=True)
                shutil.copyfile(server.ROOT/name,target)
            shutil.copyfile(server.ROOT/"department_control.py",root/"department_control.py")
            original=server.build_identity(root)
            (root/"ledger.sqlite").write_bytes(b"synthetic test sentinel")
            self.assertEqual(server.build_identity(root),original)
            for name in ("seat-console.js","agent_access.py","profile_work.py","work-contracts.json","atlas-interiors.js","task_routing.py","request_replay.py","startup_diagnostics.py"):
                with (root/name).open("ab") as dst:
                    dst.write(b" ")
                after=server.build_identity(root)
                self.assertNotEqual(after,original,name)
                original=after
            with (root/"department_control.py").open("ab") as dst:
                dst.write(b" ")
            self.assertNotEqual(server.build_identity(root),original,"department pause code must change the build")

    def test_browser_order_is_disposable_and_voice_is_out_of_scope(self):
        from browser_fixture import fixture, FIXTURE_KEY

        original = server.office.DB
        with fixture(port=0) as listener:
            self.assertNotEqual(server.office.DB, original)
            thread = threading.Thread(target=listener.serve_forever, kwargs={"poll_interval":.01}, daemon=True)
            thread.start()
            try:
                port = listener.server_port
                conn = http.client.HTTPConnection("127.0.0.1",port,timeout=3)
                self.addCleanup(conn.close)
                headers={"Content-Type":"application/json","X-Office-Owner":FIXTURE_KEY,
                         "Origin":f"http://127.0.0.1:{port}"}
                conn.request("POST","/api/office",json.dumps({
                    "action":"assign","job":"Research brief","brief":"Disposable intake rehearsal."
                }),headers)
                response=conn.getresponse()
                self.assertEqual(response.status,200)
                run=json.loads(response.read())
                conn.request("GET","/api/office",headers=headers)
                response=conn.getresponse()
                self.assertEqual([x["id"] for x in json.loads(response.read())["runs"]],[run["id"]])
                conn.request("POST","/api/voice-session/stop","{}",headers)
                response=conn.getresponse()
                response.read()
                self.assertEqual(response.status,405)
            finally:
                listener.shutdown()
                thread.join()
        self.assertEqual(server.office.DB,original)
        with fixture(port=0):
            self.assertEqual(server.office.desk({})["runs"],[])
