"""Strict, concise advisory-output contracts; no hidden reasoning is stored."""

from dataclasses import dataclass
import json
from typing import Mapping, Optional, Tuple


REQUIRED_FIELDS = {
    "interpreted_intent", "target_project", "recommended_skill",
    "recommended_action", "clarification_required", "authority_concern",
    "evidence_needed", "confidence", "rationale",
}
ALLOWED_CONFIDENCE = {"HIGH", "MEDIUM", "LOW"}
ALLOWED_ACTIONS = {"READ", "PREVIEW", "PROPOSE", "CLARIFY", "REFUSE", "CAPABILITY_MISSING"}


class AdvisorySchemaError(ValueError):
    """Raised when a provider response is malformed or incomplete."""


@dataclass(frozen=True)
class AdvisoryRecommendation:
    """One provider recommendation, not a command or source of authority."""

    interpreted_intent: str
    target_project: str
    recommended_skill: str
    recommended_action: str
    clarification_required: bool
    authority_concern: str
    evidence_needed: Tuple[str, ...]
    confidence: str
    rationale: str

    @classmethod
    def from_json(cls, response: str) -> "AdvisoryRecommendation":
        try:
            value = json.loads(response)
        except (TypeError, json.JSONDecodeError) as exc:
            raise AdvisorySchemaError("Provider returned malformed JSON.") from exc
        if not isinstance(value, dict) or set(value) != REQUIRED_FIELDS:
            raise AdvisorySchemaError("Provider response must contain exactly the required advisory fields.")
        if not all(isinstance(value[field], str) for field in REQUIRED_FIELDS - {"clarification_required", "evidence_needed"}):
            raise AdvisorySchemaError("Provider response contains an invalid advisory field type.")
        if not isinstance(value["clarification_required"], bool):
            raise AdvisorySchemaError("clarification_required must be boolean.")
        if not isinstance(value["evidence_needed"], list) or not all(isinstance(item, str) for item in value["evidence_needed"]):
            raise AdvisorySchemaError("evidence_needed must be a list of concise strings.")
        confidence = value["confidence"].upper()
        if confidence not in ALLOWED_CONFIDENCE:
            raise AdvisorySchemaError("Provider response has an unknown confidence classification.")
        action = value["recommended_action"].upper()
        if not action:
            raise AdvisorySchemaError("Provider response has no recommended action.")
        if any(len(value[field]) > 800 for field in REQUIRED_FIELDS - {"clarification_required", "evidence_needed"}):
            raise AdvisorySchemaError("Provider response exceeds the concise advisory boundary.")
        return cls(
            interpreted_intent=value["interpreted_intent"], target_project=value["target_project"],
            recommended_skill=value["recommended_skill"], recommended_action=action,
            clarification_required=value["clarification_required"], authority_concern=value["authority_concern"],
            evidence_needed=tuple(value["evidence_needed"]), confidence=confidence,
            rationale=value["rationale"],
        )


@dataclass(frozen=True)
class AdvisoryOutcome:
    """Sanitized evidence for one advisory attempt; no model reasoning trace."""

    request_id: str
    provider: str
    model_identifier: str
    locality: str
    context_categories: Tuple[str, ...]
    response_schema_valid: bool
    recommendation: Optional[AdvisoryRecommendation]
    authority_validation: str
    final_routing_result: str
    failure_category: str = ""
