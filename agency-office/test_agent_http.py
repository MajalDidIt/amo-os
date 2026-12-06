import http.client
import json
import tempfile
import threading
import unittest
from pathlib import Path
from unittest.mock import patch

import server


class AgentHTTPTests(unittest.TestCase):
    def setUp(self):
        state = self.enterContext(tempfile.TemporaryDirectory())
        self.enterContext(patch.object(server.office, "DB", Path(state) / "ledger"))
        httpd = server.ThreadingHTTPServer(("127.0.0.1", 0), server.CommandCenterHandler)
        self.addCleanup(httpd.server_close)
        thread = threading.Thread(target=httpd.serve_forever, kwargs={"poll_interval": .025}, daemon=True)
        thread.start()
        self.addCleanup(thread.join)
        self.addCleanup(httpd.shutdown)
        self.port = httpd.server_port
        self.origin = f"http://127.0.0.1:{self.port}"

    def call(self, method, path, body=None, **headers):
        conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=3)
        try:
            conn.request(method, path, json.dumps(body) if body is not None else None,
                         dict(headers, **({"Content-Type": "application/json"} if body is not None else {})))
            response = conn.getresponse()
            return response.status, response.read()
        finally:
            conn.close()

    def owner(self, action, **data):
        status, response = self.call("POST", "/api/office", dict(action=action, **data),
                                     Origin=self.origin, **{"X-Office-Owner": server.OFFICE_KEY})
        self.assertEqual(status, 200)
        return json.loads(response)

    def test_scoped_http_assignment_and_owner_only_endpoint(self):
        inbox = "/api/agents/v1/inbox"
        self.assertEqual(self.call("GET", inbox)[0], 401)
        self.assertEqual(self.call("POST", "/api/office", {"action": "agent-issue"})[0], 403)
        key = self.owner("agent-issue", seat_id="design/worker-1")["token"]
        auth = {"Authorization": f"Bearer {key}"}
        self.assertEqual(self.call("GET", "/api/office", **auth)[0], 403)
        self.assertEqual(self.call("GET", inbox, Origin="http://not-local.example", **auth)[0], 403)
        self.assertEqual(self.call("GET", inbox, Host="not-local.example", **auth)[0], 403)
        run = self.owner("tower-start", section="Design", seat=1, brief="Check heading order")
        status, response = self.call("GET", inbox, **auth)
        self.assertEqual(status, 200)
        self.assertEqual([x["id"] for x in json.loads(response)["assignments"]], [run["id"]])
        endpoint = "/api/agents/v1/decision"
        self.assertEqual(self.call("POST", endpoint, ["not", "an", "object"], **auth)[0], 400)
        body = dict(id=run["id"], revision=0, decision="advance", note="Heading order checked.")
        status, response = self.call("POST", endpoint, body, **auth)
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(response)["status"], "Observer")
        self.assertEqual(self.call("POST", endpoint, body, **auth)[0], 403)
        self.owner("agent-revoke", seat_id="design/worker-1")
        self.assertEqual(self.call("GET", inbox, **auth)[0], 401)

    def test_static_site_does_not_serve_private_state_or_source(self):
        for path in ("/runtime/", "/runtime/activity.jsonl", "/knowledge/", "/server.py",
                     "/.venv/"):
            for method in ("GET", "HEAD"):
                with self.subTest(path=path, method=method):
                    self.assertEqual(self.call(method, path)[0], 404)

        for path in ("/", "/office.html", "/seat-console.js", "/vendor/three/three.module.min.js"):
            self.assertEqual(self.call("GET", path)[0], 200)

    def test_feature_probe_confirms_project_labels_without_owner_data(self):
        status, body = self.call("GET", "/api/office/features")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body), {"project_labels": True, "accessibility_audit": True, "scheduled_starts":True})

    def test_scoped_markdown_roundtrip_and_report_survives_handoff(self):
        run=self.owner("profile-start", design_seat=1,qa_seat=3,name="Mina",profile_role="Designer",
            brief="Draft a profile.",markdown_note="## House style\nPrefer a clear verb.")
        def auth(seat):
            return {"Authorization":"Bearer "+self.owner("agent-issue",seat_id=seat)["token"]}
        worker,observer,other=map(auth,["design/worker-1","design/observer","design/worker-2"])
        url="/api/agents/v1/notebook"
        def send(key,**args):
            status,raw=self.call("POST",url,dict(id=run["id"],revision=0,**args),**key)
            return status,json.loads(raw)
        status,sheet=send(worker,operation="read")
        self.assertEqual(status,200)
        self.assertIn("Prefer a clear verb.",sheet["markdown"])
        self.assertIn("Designer",sheet["markdown"])
        self.assertTrue(sheet["filename"].endswith(".md"))
        self.assertEqual(send(other,operation="read")[0],403)
        args=dict(operation="report",base=sheet["base"],report="Checked the summary.\n- Next: verify the approved role.")
        self.assertEqual(send(worker,**args)[0],200)
        self.assertEqual(send(worker,**args)[0],400)
        fresh=send(worker,operation="read")[1]
        self.assertIn("Next: verify the approved role.",fresh["markdown"])
        self.assertEqual(send(worker,operation="report",base=fresh["base"],report="password: sample")[0],400)
        status,_=self.call("POST","/api/agents/v1/decision",dict(id=run["id"],revision=0,decision="advance",
            note="Draft ready.",artifact=dict(name="Mina",role="Designer",summary="Reviews layouts.",next_step="Send your draft.")),**worker)
        self.assertEqual(status,200)
        self.assertEqual(send(worker,operation="read")[0],403)
        status,raw=self.call("POST",url,dict(id=run["id"],revision=1,operation="read"),**observer)
        self.assertEqual(status,200)
        self.assertIn("design/worker-1",json.loads(raw)["markdown"])
        self.assertIn("Next: verify the approved role.",json.loads(raw)["markdown"])
        self.owner("stop",id=run["id"])
        self.assertEqual(self.call("POST",url,dict(id=run["id"],revision=1,operation="report",base=fresh["base"],report="Late."),**observer)[0],403)
