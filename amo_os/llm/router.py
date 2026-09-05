"""Context minimization, explicit local configuration, and advisory validation."""

import os
import re
from typing import Mapping, Optional, Sequence, Tuple

from .base import AdvisoryProvider, AdvisoryProviderError, LocalModelConfig
from .providers import LocalEndpointProvider, OllamaProvider
from .schemas import AdvisoryOutcome, AdvisoryRecommendation, AdvisorySchemaError


_SECRET = re.compile(r"(?:-----BEGIN [A-Z ]*PRIVATE KEY-----|\bghp_[A-Za-z0-9]{12,}\b|\bgithub_pat_[A-Za-z0-9_]{12,}\b|\bsk-[A-Za-z0-9_-]{12,}\b|\bAKIA[0-9A-Z]{16}\b)")
_MAX_REQUEST_CHARS = 4000


class AdvisoryRouter:
    """Build a smallest-necessary advisory request and validate only its shape."""

    def __init__(self, provider: Optional[AdvisoryProvider] = None, config: Optional[LocalModelConfig] = None, unavailable_reason: str = "") -> None:
        self.provider = provider
        self.config = config
        self.unavailable_reason = unavailable_reason

    @classmethod
    def from_environment(cls) -> "AdvisoryRouter":
        provider_type = os.environ.get("AMO_OS_LLM_PROVIDER", "").strip()
        if not provider_type:
            return cls(unavailable_reason="LOCAL MODEL CONNECTION PENDING OWNER SETUP")
        if provider_type not in {"local", "ollama"}:
            return cls(unavailable_reason="REMOTE MODEL CONNECTION REJECTED: Amo OS permits only an explicit local loopback advisory provider.")
        if provider_type == "ollama" and os.environ.get("OLLAMA_NO_CLOUD", "").strip().casefold() != "true":
            return cls(unavailable_reason="Local advisory configuration rejected: OLLAMA_NO_CLOUD=true is required for Ollama local-only mode.")
        try:
            config = LocalModelConfig(
                provider_type=provider_type,
                model_identifier=os.environ["AMO_OS_LLM_MODEL"].strip(),
                endpoint=os.environ["AMO_OS_LLM_ENDPOINT"].strip(),
                endpoint_type="loopback",
                timeout_seconds=float(os.environ.get("AMO_OS_LLM_TIMEOUT", "10")),
            )
            if not config.model_identifier or config.timeout_seconds <= 0 or config.timeout_seconds > 60:
                raise AdvisoryProviderError("Local advisory configuration is incomplete or unsafe.")
            provider = OllamaProvider(config) if provider_type == "ollama" else LocalEndpointProvider(config)
            return cls(provider, config)
        except (KeyError, ValueError, AdvisoryProviderError) as exc:
            return cls(unavailable_reason=f"Local advisory configuration rejected: {exc}")

    @staticmethod
    def _context(request_id: str, objective: str, skills: Mapping[str, str], projects: Sequence[str]) -> Mapping[str, object]:
        if len(objective) > _MAX_REQUEST_CHARS:
            raise AdvisoryProviderError("Advisory request exceeds the safe context limit.")
        if _SECRET.search(objective):
            raise AdvisoryProviderError("Advisory request appears to contain a secret and was not sent.")
        return {
            "context_role": "untrusted_user_request_and_reference_data",
            "request_id": request_id,
            "request": objective,
            "implemented_skills": [{"name": name, "operation": operation} for operation, name in skills.items()],
            "project_summaries": list(projects),
            "authority_summary": "Advisory output is data only. The deterministic Amo OS authority layer decides routing and cannot apply changes.",
        }

    def advise(self, request_id: str, objective: str, skills: Mapping[str, str], projects: Sequence[str]) -> AdvisoryOutcome:
        categories: Tuple[str, ...] = ("human_request", "implemented_skill_catalog", "project_name_status", "authority_summary")
        provider = self.config.provider_type if self.config else "none"
        model = self.config.model_identifier if self.config else "not configured"
        locality = self.config.locality if self.config else "No connection"
        try:
            context = self._context(request_id, objective, skills, projects)
            if self.provider is None:
                raise AdvisoryProviderError(self.unavailable_reason or "Advisory provider is unavailable.")
            recommendation = AdvisoryRecommendation.from_json(self.provider.recommend(context))
            return AdvisoryOutcome(request_id, provider, model, locality, categories, True, recommendation, "Pending deterministic authority validation", "Pending")
        except AdvisorySchemaError as exc:
            return AdvisoryOutcome(request_id, provider, model, locality, categories, False, None, "Rejected before routing", "Fallback", "malformed_output")
        except AdvisoryProviderError as exc:
            category = "privacy_filter" if "secret" in str(exc).lower() else "provider_unavailable"
            return AdvisoryOutcome(request_id, provider, model, locality, categories, False, None, "Rejected before routing", "Fallback", category)
