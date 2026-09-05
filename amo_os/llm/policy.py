"""Local model routing policy for advisory-only use."""

from dataclasses import dataclass
from typing import Tuple


QWEN3_4B_ROLE = "FAST LOCAL ROUTER"
LOCAL_L1_MODEL = "qwen3:4b"
STRONGER_LOCAL_TIER = "Not Configured"
CLOUD_TIER = "Not Configured"
ESCALATION_SIGNALS: Tuple[str, ...] = (
    "repeated_malformed_output",
    "low_confidence",
    "ambiguous_multi_project_reasoning",
    "context_exceeds_safe_local_limit",
    "complex_technical_architecture",
    "high_stakes_financial_reasoning",
    "critical_security_decision",
    "repeated_disagreement_with_deterministic_controls",
)


@dataclass(frozen=True)
class ModelRoutingDecision:
    """One policy decision; it is advisory, never execution authority."""

    tier: str
    provider: str
    model: str
    status: str
    escalation_signal: str


def classify_model_request(
    *,
    context_chars: int,
    requires_deep_reasoning: bool = False,
    high_stakes: bool = False,
    model_confidence: str = "HIGH",
    malformed_output_count: int = 0,
    deterministic_disagreement_count: int = 0,
) -> ModelRoutingDecision:
    """Classify whether the configured local model is enough for advisory use."""

    confidence = model_confidence.upper()
    if malformed_output_count >= 2:
        return _escalate("repeated_malformed_output")
    if deterministic_disagreement_count >= 2:
        return _escalate("repeated_disagreement_with_deterministic_controls")
    if confidence == "LOW":
        return _escalate("low_confidence")
    if context_chars > 4000:
        return _escalate("context_exceeds_safe_local_limit")
    if high_stakes:
        return _escalate("high_stakes_financial_reasoning")
    if requires_deep_reasoning:
        return _escalate("complex_technical_architecture")
    return ModelRoutingDecision("L1", "ollama", LOCAL_L1_MODEL, "Local L1 configured", "")


def _escalate(signal: str) -> ModelRoutingDecision:
    return ModelRoutingDecision("L2/C1", "Not Configured", "", "STRONGER MODEL RECOMMENDED", signal)
