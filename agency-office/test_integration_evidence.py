"""Connector cards distinguish a recorded note from verified app access."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import server


class IntegrationEvidenceTests(unittest.TestCase):
    def test_legacy_record_does_not_claim_configuration_authentication_or_test(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "integration_state.json"
            path.write_text(json.dumps({"gmail": {
                "status": "connected", "note": "Historical local record only."}}))
            with patch.object(server, "INTEGRATION_STATE", path):
                gmail = next(s for s in server.integration_catalog() if s["id"] == "gmail")
        self.assertEqual(gmail["recorded_status"], "connected")
        self.assertEqual(gmail["app_configuration"], "not configured")
        self.assertEqual(gmail["account_authentication"], "not verified")
        self.assertEqual(gmail["functional_test"], "not run")

    def test_missing_record_keeps_all_three_checks_distinct(self):
        with tempfile.TemporaryDirectory() as directory:
            with patch.object(server, "INTEGRATION_STATE", Path(directory) / "missing.json"):
                cards = server.integration_catalog()
        self.assertEqual(len(cards), 4)
        for card in cards:
            self.assertEqual(card["app_configuration"], "not configured")
            self.assertEqual(card["account_authentication"], "not verified")
            self.assertEqual(card["functional_test"], "not run")
            self.assertEqual(card["recorded_status"], "none")
