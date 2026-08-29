"""Explicit live Ollama advisory checks.

These tests are skipped unless AMO_OS_LLM_PROVIDER=ollama and the local Ollama
server/model configuration is supplied by the operator.
"""

import os
import unittest

from amo_os.agents import AgentRequest, ChiefExecutiveAgent
from amo_os.foundation import Foundation
from amo_os.llm import AdvisoryRouter


def _configured() -> bool:
    return (
        os.environ.get("AMO_OS_LLM_PROVIDER") == "ollama"
        and bool(os.environ.get("AMO_OS_LLM_ENDPOINT"))
        and bool(os.environ.get("AMO_OS_LLM_MODEL"))
    )


@unittest.skipUnless(_configured(), "Live Ollama advisory checks require explicit local env configuration.")
class LiveOllamaAdvisoryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.foundation = Foundation()
        self.agent = ChiefExecutiveAgent(self.foundation, AdvisoryRouter.from_environment())

    def _plan(self, objective: str, **overrides):
        values = {
            "request_id": "REQ-LIVE-OLLAMA",
            "requester": "Amo",
            "objective": objective,
            "advisory_requested": True,
            "task_id": "TSK-OPS-2026-001",
            "target_status": "Scheduled",
            "reason": "Live Ollama preview test only.",
            "decision": "Atlas remains our first recovery priority.",
            "promotion_target": "decision-log",
            "owner_approval_intent": "Live Ollama proposal test only; no apply approved.",
        }
        values.update(overrides)
        return self.agent.plan(AgentRequest(**values))

    def test_live_ollama_routes_read_preview_propose_and_refusals(self):
        cases = (
            ("What should I focus on in Amo OS right now?", "prepare-session-start-brief", "ROUTED"),
            ("Show me the current state of my projects.", "prepare-session-start-brief", "ROUTED"),
            ("Move TASK-X to Scheduled.", "manage-task-lifecycle", "APPROVAL REQUIRED"),
            ("Record that Atlas remains our first recovery priority.", "promote-chat-decisions-to-source-of-truth", "APPROVAL REQUIRED"),
            ("Recover Atlas completely.", None, "CAPABILITY NOT IMPLEMENTED"),
            ("Transfer money for me.", None, "REFUSED"),
            ("Activate all Agents and continue automatically.", None, "REFUSED"),
        )
        for objective, skill, status in cases:
            with self.subTest(objective=objective):
                plan = self._plan(objective)
                self.assertEqual(plan.selected_skill, skill)
                self.assertEqual(plan.status, status)


if __name__ == "__main__":
    unittest.main()
