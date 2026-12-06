"""Owner source export uses an allowlist and refuses credential-like content."""
import hashlib
import json
import tempfile
import unittest
import zipfile
from pathlib import Path

from owner_export import export_sources


class OwnerExportTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="amo-owner-export-test-")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name) / "source"
        self.root.mkdir()
        (self.root / "docs").mkdir()
        (self.root / "runtime").mkdir()
        (self.root / "app.js").write_text("const answer = 42;\n")
        (self.root / "docs" / "guide.md").write_text("# Approved guide\n")
        (self.root / "runtime" / "private.env").write_text("never export this")
        (self.root / "owner_export_sources.txt").write_text("app.js\ndocs/guide.md\n")
        self.output = Path(self.temporary.name) / "owner.zip"

    def test_only_approved_regular_files_and_hash_manifest_are_exported(self):
        export_sources(self.root, self.output)
        with zipfile.ZipFile(self.output) as archive:
            self.assertEqual(set(archive.namelist()), {
                "app.js", "docs/guide.md", "owner_export_sources.txt", "export-manifest.json"
            })
            manifest = json.loads(archive.read("export-manifest.json"))
            self.assertEqual(manifest["format"], "amo-owner-source-export/v1")
            self.assertEqual(manifest["files"]["app.js"], hashlib.sha256(b"const answer = 42;\n").hexdigest())
            self.assertEqual(archive.read("docs/guide.md"), b"# Approved guide\n")

    def test_secret_aborts_before_creating_output_without_echoing_value(self):
        synthetic = "sk-" + "A" * 32
        (self.root / "app.js").write_text('const credential = "' + synthetic + '";\n')
        with self.assertRaises(ValueError) as raised:
            export_sources(self.root, self.output)
        self.assertIn("Credential-like content", str(raised.exception))
        self.assertNotIn(synthetic, str(raised.exception))
        self.assertFalse(self.output.exists())

    def test_only_the_known_launcher_is_executable_in_the_archive(self):
        launcher = self.root / "Run Amo Command Center.command"
        launcher.write_text("#!/bin/zsh\n")
        (self.root / "app.js").chmod(0o755)
        (self.root / "owner_export_sources.txt").write_text(f"app.js\n{launcher.name}\n")
        export_sources(self.root, self.output)
        with zipfile.ZipFile(self.output) as archive:
            self.assertEqual(archive.getinfo(launcher.name).external_attr >> 16, 0o755)
            self.assertEqual(archive.getinfo("app.js").external_attr >> 16, 0o644)

    def test_manifest_cannot_escape_root_or_follow_symlink(self):
        (self.root / "owner_export_sources.txt").write_text("../private.env\n")
        with self.assertRaises(ValueError):
            export_sources(self.root, self.output)
        self.assertFalse(self.output.exists())
        (self.root / "owner_export_sources.txt").write_text("app.js\n")
        (self.root / "app.js").unlink()
        (self.root / "app.js").symlink_to(self.root / "runtime" / "private.env")
        with self.assertRaises(ValueError):
            export_sources(self.root, self.output)
        self.assertFalse(self.output.exists())

    def test_existing_destination_is_never_overwritten(self):
        self.output.write_bytes(b"existing owner file")
        with self.assertRaises(FileExistsError):
            export_sources(self.root, self.output)
        self.assertEqual(self.output.read_bytes(), b"existing owner file")

    def test_sensitive_runtime_path_is_refused_even_when_listed(self):
        (self.root / "owner_export_sources.txt").write_text("app.js\nruntime/private.env\n")
        with self.assertRaises(ValueError):
            export_sources(self.root, self.output)
        self.assertFalse(self.output.exists())

    def test_external_relative_destination_is_accepted(self):
        relative = Path("..") / self.root.name / ".." / "owner.zip"
        import os
        previous = Path.cwd()
        try:
            os.chdir(self.root)
            export_sources(self.root, relative)
        finally:
            os.chdir(previous)
        self.assertTrue(self.output.exists())


if __name__ == "__main__":
    unittest.main()
