"""Agent/Skill Registry tests."""

from pathlib import Path
import tempfile
import unittest

from amo_os.foundation import Foundation
from amo_os.registry import InvalidSpecification, RegistryReader, UnknownAgent, UnknownSkill
from amo_os.runtime import AGENT_IMPLEMENTATIONS, IMPLEMENTATIONS

from tests.support import build_foundation


class RegistryTests(unittest.TestCase):
    def test_known_skill_resolves_with_valid_specification(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            foundation = Foundation(build_foundation(Path(temporary)))
            registry = RegistryReader(foundation)

            skill = registry.skill("prepare-session-start-brief")
            self.assertEqual(skill.identifier, "SKL-OPS-001")
            self.assertEqual(skill.status, "Implemented")
            self.assertEqual(
                registry.validate_specification(skill),
                "10-skills/prepare-session-start-brief/SKILL_SPEC.md",
            )

    def test_unknown_skill_fails(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            registry = RegistryReader(
                Foundation(build_foundation(Path(temporary)))
            )
            with self.assertRaises(UnknownSkill):
                registry.skill("not-a-real-skill")

    def test_known_agent_resolves_and_unknown_agent_fails(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            registry = RegistryReader(Foundation(build_foundation(Path(temporary))))
            agent = registry.agent("Chief Executive Agent")
            self.assertEqual(agent.identifier, "AGT-EXEC-001")
            self.assertEqual(agent.status, "Implemented")
            self.assertEqual(
                registry.validate_agent_specification(agent),
                "09-agents/chief-executive-agent/AGENT_SPEC.md",
            )
            with self.assertRaises(UnknownAgent):
                registry.agent("not-a-real-agent")

    def test_invalid_specification_path_fails(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = build_foundation(Path(temporary))
            registry_path = root / "07-registers/SKILL_REGISTRY.md"
            registry_path.write_text(
                registry_path.read_text(encoding="utf-8").replace(
                    "`10-skills/prepare-session-start-brief/SKILL_SPEC.md`",
                    "`archive/prepare-session-start-brief/SKILL_SPEC.md`",
                ),
                encoding="utf-8",
            )
            registry = RegistryReader(Foundation(root))

            with self.assertRaises(InvalidSpecification):
                registry.validate_specification(
                    registry.skill("prepare-session-start-brief")
                )

    def test_implementation_map_is_explicit_and_limited_to_five_skills(self) -> None:
        self.assertEqual(
            list(IMPLEMENTATIONS),
            [
                "prepare-session-start-brief",
                "session-end-handoff",
                "manage-task-lifecycle",
                "promote-chat-decisions-to-source-of-truth",
                "audit-completion-claim",
            ],
        )

    def test_agent_implementation_map_is_explicit_and_limited_to_two_agents(self) -> None:
        self.assertEqual(
            list(AGENT_IMPLEMENTATIONS),
            ["Chief Executive Agent", "Internal Systems Auditor"],
        )


if __name__ == "__main__":
    unittest.main()
