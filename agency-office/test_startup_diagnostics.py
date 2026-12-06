"""Read-only startup readiness must not turn installed files into tested claims."""
import json
import os
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from startup_diagnostics import inspect


class StartupDiagnosticsTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.ledger = self.root / "ledger.sqlite"
        with sqlite3.connect(self.ledger) as conn:
            conn.execute("CREATE TABLE runs (id TEXT PRIMARY KEY, doc TEXT)")
        (self.root / "bin").mkdir()
        self.voice_bin = self.root / "bin" / "omnivoice-infer"
        self.voice_bin.write_text("local executable")
        self.voice_bin.chmod(0o700)
        self.voice_python = self.voice_bin.parent / "python"
        self.voice_python.write_text("local python")
        self.voice_python.chmod(0o700)
        self.voice_packages = self.root / "lib" / "python3.12" / "site-packages"
        self.voice_packages.mkdir(parents=True)
        for module in ("torch", "omnivoice"):
            (self.voice_packages / module).mkdir()
        (self.voice_packages / "soundfile.py").write_text("# local package")
        self.voice_dir = self.root / "voice"
        self.voice_dir.mkdir()
        (self.voice_dir / "model.safetensors").write_bytes(b"weight")
        (self.voice_dir / "audio_tokenizer").mkdir()
        (self.voice_dir / "audio_tokenizer" / "model.safetensors").write_bytes(b"weight")
        self.whisper_cache = self.root / "whisper"
        snap = self.whisper_cache / "snapshots" / "revision"
        snap.mkdir(parents=True)
        (snap / "model.bin").write_bytes(b"weight")
        (snap / "config.json").write_text("{}")

    def check(self, models=lambda: ["qwen3.5:4b-q4_K_M"], package=True):
        return inspect(ledger=self.ledger, model="qwen3.5:4b-q4_K_M",
                       list_models=models, whisper_package=package,
                       whisper_cache=self.whisper_cache, whisper_name="small",
                       voice_python=self.voice_python, voice_dir=self.voice_dir)

    def test_present_assets_are_not_reported_as_generation_or_playback_tests(self):
        rows = {row["id"]: row for row in self.check()["checks"]}
        self.assertEqual(rows.get("ledger", {}).get("state"), "readable")
        self.assertEqual(rows.get("local-model", {}).get("state"), "listed")
        self.assertEqual(rows.get("speech-input", {}).get("state"), "files-present")
        self.assertEqual(rows.get("speech-output", {}).get("state"), "files-present")
        self.assertIn("not a generation test", rows["local-model"]["detail"])
        self.assertIn("not a microphone test", rows["speech-input"]["detail"])
        self.assertIn("not a generation or playback test", rows["speech-output"]["detail"])
        self.assertNotIn(str(self.root), json.dumps(rows))

    def test_missing_dependencies_leave_manual_office_available(self):
        self.ledger.unlink()
        self.voice_python.unlink()
        (self.whisper_cache / "snapshots" / "revision" / "model.bin").unlink()
        def disconnected():
            raise OSError("Ollama not listening")
        result = self.check(models=disconnected, package=False)
        rows = {row["id"]: row for row in result["checks"]}
        self.assertTrue(result["manual_office_available"])
        self.assertEqual(rows.get("ledger", {}).get("state"), "not-initialized")
        self.assertEqual(rows.get("local-model", {}).get("state"), "unavailable")
        self.assertEqual(rows.get("speech-input", {}).get("state"), "missing")
        self.assertEqual(rows.get("speech-output", {}).get("state"), "missing")
        self.assertNotIn("install", json.dumps(result).lower())

    def test_speech_output_checks_the_python_worker_not_an_unused_cli(self):
        self.voice_bin.unlink()
        rows = {row["id"]: row for row in self.check()["checks"]}
        self.assertEqual(rows["speech-output"]["state"], "files-present")
        (self.voice_packages / "soundfile.py").unlink()
        rows = {row["id"]: row for row in self.check()["checks"]}
        self.assertEqual(rows["speech-output"]["state"], "missing")

    def test_speech_input_uses_custom_huggingface_cache(self):
        import server
        cache = self.root / "alternate-hub" / "models--Acme--voice-sample" / "snapshots" / "rev"
        cache.mkdir(parents=True)
        (cache / "model.bin").write_bytes(b"weight")
        (cache / "config.json").write_text("{}")
        with mock.patch.dict(os.environ, {"HF_HUB_CACHE": str(self.root / "alternate-hub")}), \
             mock.patch.object(server, "WHISPER_MODEL", "Acme/voice-sample"), \
             mock.patch.object(server, "local_model_list", lambda: []):
            rows = {row["id"]: row for row in server.startup_readiness()["checks"]}
        self.assertEqual(rows["speech-input"]["state"], "files-present")

    def test_speech_input_accepts_existing_local_model_directory(self):
        import server
        directory = self.root / "offline-whisper"
        directory.mkdir()
        (directory / "model.bin").write_bytes(b"weight")
        (directory / "config.json").write_text("{}")
        with mock.patch.object(server, "WHISPER_MODEL", str(directory)), \
             mock.patch.object(server, "local_model_list", lambda: []):
            rows = {row["id"]: row for row in server.startup_readiness()["checks"]}
        self.assertEqual(rows["speech-input"]["state"], "files-present")
        self.assertNotIn(str(directory), json.dumps(rows))

    def test_unreadable_sqlite_is_not_called_healthy(self):
        self.ledger.write_text("not a sqlite database")
        rows = {row["id"]: row for row in self.check()["checks"]}
        self.assertEqual(rows.get("ledger", {}).get("state"), "attention")

    def test_custom_model_path_is_not_exposed_in_readiness(self):
        result = inspect(ledger=self.ledger, model="qwen3.5:4b-q4_K_M",
                         list_models=lambda: [], whisper_package=True,
                         whisper_cache=self.whisper_cache, whisper_name=str(self.root / "private"),
                         voice_python=self.voice_python, voice_dir=self.voice_dir)
        self.assertNotIn(str(self.root), json.dumps(result))

    def test_server_health_exposes_read_only_diagnostics(self):
        import server
        health = server.local_health()
        checks = {row["id"]: row for row in health.get("readiness", {}).get("checks", [])}
        self.assertEqual(set(checks), {"ledger", "local-model", "speech-input", "speech-output"})
        self.assertTrue(health["readiness"]["read_only"])
        self.assertEqual(health["voice"]["input_ready"], checks["speech-input"]["state"] == "files-present")


if __name__ == "__main__":
    unittest.main()
