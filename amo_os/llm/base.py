"""Small provider boundary. Providers return advice only, never tools."""

from dataclasses import dataclass
from typing import Mapping


class AdvisoryProviderError(RuntimeError):
    """Raised when an explicitly configured advisory provider cannot respond."""


class AdvisoryProvider:
    """Provider contract intentionally limited to one structured response."""

    def recommend(self, context: Mapping[str, object]) -> str:
        raise NotImplementedError


@dataclass(frozen=True)
class LocalModelConfig:
    """Explicit non-secret configuration for a local advisory endpoint."""

    provider_type: str
    model_identifier: str
    endpoint: str
    endpoint_type: str
    timeout_seconds: float
    advisory_mode: bool = True

    @property
    def locality(self) -> str:
        return "Local loopback"
