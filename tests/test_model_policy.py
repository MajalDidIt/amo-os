"""Phase 7C deterministic model-routing policy tests."""

import os
import unittest
from unittest.mock import patch

from amo_os.llm import AdvisoryRouter
from amo_os.llm.policy import (
    LOCAL_L1_MODEL,
    QWEN3_4B_ROLE,
    classify_model_request,
)


class ModelPolicyTests(unittest.TestCase):
    def test_qwen_role_and_l1_routing_are_explicit(self):
        self.assertEqual(QWEN3_4B_ROLE, "FAST LOCAL ROUTER")
        decision = classify_model_request(context_chars=1200)
        self.assertEqual(decision.tier, "L1")
        self.assertEqual(decision.provider, "ollama")
        self.assertEqual(decision.model, LOCAL_L1_MODEL)

    def test_stronger_model_escalation_signal_is_explicit(self):
        cases = (
            classify_model_request(context_chars=1200, model_confidence="LOW"),
            classify_model_request(context_chars=5000),
            classify_model_request(context_chars=1200, requires_deep_reasoning=True),
            classify_model_request(context_chars=1200, high_stakes=True),
            classify_model_request(context_chars=1200, malformed_output_count=2),
            classify_model_request(context_chars=1200, deterministic_disagreement_count=2),
        )
        for decision in cases:
            self.assertEqual(decision.status, "STRONGER MODEL RECOMMENDED")
            self.assertTrue(decision.escalation_signal)

    def test_ollama_requires_explicit_local_only_confirmation(self):
        env = {
            "AMO_OS_LLM_PROVIDER": "ollama",
            "AMO_OS_LLM_ENDPOINT": "http://localhost:11434",
            "AMO_OS_LLM_MODEL": "qwen3:4b",
            "AMO_OS_LLM_TIMEOUT": "10",
        }
        with patch.dict(os.environ, env, clear=True):
            router = AdvisoryRouter.from_environment()
        self.assertIsNone(router.provider)
        self.assertIn("OLLAMA_NO_CLOUD=true", router.unavailable_reason)

    def test_no_silent_cloud_fallback_for_cloud_model(self):
        env = {
            "OLLAMA_NO_CLOUD": "true",
            "AMO_OS_LLM_PROVIDER": "ollama",
            "AMO_OS_LLM_ENDPOINT": "http://localhost:11434",
            "AMO_OS_LLM_MODEL": "qwen3:4b-cloud",
            "AMO_OS_LLM_TIMEOUT": "10",
        }
        with patch.dict(os.environ, env, clear=True):
            router = AdvisoryRouter.from_environment()
        self.assertIsNone(router.provider)
        self.assertIn("cloud", router.unavailable_reason)


if __name__ == "__main__":
    unittest.main()
