"""Functional tests for SKL-OPS-001."""

from datetime import datetime, timezone
from pathlib import Path
import re
import tempfile
import unittest

from amo_os.foundation import Foundation
from amo_os.skills.prepare_session_start_brief import (
    INPUT_SOURCES,
    prepare_session_start_brief,
)

from tests.support import build_foundation


NOW = datetime(2026, 8, 7, 12, 0, tzinfo=timezone.utc)


class SessionStartBriefTests(unittest.TestCase):
    def test_required_inputs_are_read_and_major_sections_appear(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            foundation = Foundation(build_foundation(Path(temporary)))
            result = prepare_session_start_brief(foundation, NOW)

            self.assertEqual(tuple(result.input_sources), INPUT_SOURCES)
            for section in (
                "Current Amo OS Phase:",
                "Current Portfolio Order:",
                "Primary Objective:",
                "Important Open Tasks:",
                "Relevant Active Risks:",
                "Main Blockers:",
                "Current Operating Restrictions:",
                "Exact Next Action:",
                "Done for This Session When:",
            ):
                self.assertIn(section, result.text)

    def test_missing_optional_change_data_becomes_unverified(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            foundation = Foundation(
                build_foundation(Path(temporary), include_change=False)
            )
            result = prepare_session_start_brief(foundation, NOW)

            self.assertIn(
                "Unverified — no material Change Register record was found.",
                result.text,
            )

    def test_output_does_not_overstate_agents_or_project_recovery(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            foundation = Foundation(build_foundation(Path(temporary)))
            text = prepare_session_start_brief(foundation, NOW).text

            self.assertIn(
                "No autonomous Agent execution; AGT-EXEC-001 is Local / Manual / Restricted only.",
                text,
            )
            self.assertNotRegex(
                text,
                re.compile(r"\bAgents?\s+(?:is|are)\s+Active\b", re.IGNORECASE),
            )
            self.assertIn("Unverified / Recovery Pending", text)
            self.assertNotIn("business repositories are recovered", text.lower())

    def test_exact_next_action_uses_current_state_milestone(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            foundation = Foundation(build_foundation(Path(temporary)))
            text = prepare_session_start_brief(foundation, NOW).text

            self.assertIn(
                "Review the evidence for the current phase",
                text,
            )
            self.assertIn("Phase 5B — Implement session-end-handoff", text)
            self.assertLess(len(text.split()), 700)


if __name__ == "__main__":
    unittest.main()
