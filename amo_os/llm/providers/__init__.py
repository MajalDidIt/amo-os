"""Explicit provider implementations; only local loopback is available."""

from .local import LocalEndpointProvider
from .ollama import OllamaProvider

__all__ = ["LocalEndpointProvider", "OllamaProvider"]
