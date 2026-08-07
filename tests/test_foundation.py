"""Foundation reader and doctor tests."""

from pathlib import Path
import tempfile
import unittest

from amo_os.cli import doctor
from amo_os.foundation import (
    Foundation,
    FoundationError,
    MissingRequiredDocument,
    UnsafeFoundationPath,
)

from tests.support import DEFERRED_PATH, build_foundation


class FoundationTests(unittest.TestCase):
    def test_valid_foundation_loads_and_doctor_passes(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = build_foundation(Path(temporary))
            foundation = Foundation(root)

            self.assertIn(
                "Minimum Local Runtime",
                foundation.read_markdown("current-state").content,
            )
            validation = foundation.validate()
            self.assertTrue(validation.ok, validation.errors)
            self.assertEqual(validation.deferred_count, 1)
            self.assertTrue(doctor(foundation).ok)

    def test_missing_required_file_fails_clearly(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = build_foundation(Path(temporary))
            (root / "07-registers/TASK_REGISTER.md").unlink()
            foundation = Foundation(root)

            with self.assertRaises(MissingRequiredDocument):
                foundation.read_markdown("task-register")
            self.assertFalse(foundation.validate().ok)

    def test_deferred_zero_byte_placeholder_is_valid(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = build_foundation(Path(temporary))
            document = Foundation(root).read_markdown(DEFERRED_PATH)

            self.assertTrue(document.deferred)
            self.assertEqual(document.content, "")

    def test_archive_cannot_become_canonical_source(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = build_foundation(Path(temporary))
            archive = root / "archive" / "CURRENT_STATE.md"
            archive.parent.mkdir()
            archive.write_text("historical", encoding="utf-8")
            foundation = Foundation(root)

            with self.assertRaises(UnsafeFoundationPath):
                foundation.resolve_canonical_path("archive/CURRENT_STATE.md")
            with self.assertRaises(FoundationError):
                foundation.read_markdown("archive/CURRENT_STATE.md")

    def test_snapshot_named_tree_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = build_foundation(
                Path(temporary),
                root_name="foundation.snapshot-2026-08-07",
            )
            with self.assertRaises(FoundationError):
                Foundation(root)


if __name__ == "__main__":
    unittest.main()
