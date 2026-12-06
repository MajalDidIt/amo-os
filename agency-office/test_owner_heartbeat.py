"""Owner heartbeat must check the existing ledger without creating or changing it."""
import hashlib
import http.client
import json
import threading
import unittest

from browser_fixture import fixture, FIXTURE_KEY
import office


class OwnerHeartbeatTest(unittest.TestCase):
    def test_authenticated_heartbeat_is_read_only_and_does_not_initialize_missing_ledger(self):
        with fixture(port=0) as listener:
            thread = threading.Thread(target=listener.serve_forever, kwargs={"poll_interval": .01}, daemon=True)
            thread.start()
            connection = http.client.HTTPConnection("127.0.0.1", listener.server_port, timeout=3)
            try:
                path = office.DB
                self.assertFalse(path.exists())
                connection.request("GET", "/api/office/heartbeat", headers={"X-Office-Owner": FIXTURE_KEY})
                response = connection.getresponse()
                response.read()
                self.assertEqual(response.status, 503)
                self.assertFalse(path.exists())
                office.desk({"action": "assign", "job": "Research brief", "brief": "Disposable readiness check."})
                before = hashlib.sha256(path.read_bytes()).hexdigest()
                connection.request("GET", "/api/office/heartbeat", headers={"X-Office-Owner": FIXTURE_KEY})
                response = connection.getresponse()
                payload = json.loads(response.read())
                self.assertEqual(response.status, 200)
                self.assertEqual(payload, {"ledger": "readable"})
                self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), before)
                connection.request("GET", "/api/office/heartbeat", headers={"X-Office-Owner": "wrong"})
                response = connection.getresponse()
                response.read()
                self.assertEqual(response.status, 403)
            finally:
                connection.close()
                listener.shutdown()
                thread.join()


if __name__ == "__main__":
    unittest.main()
