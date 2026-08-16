"""Explicit provider implementations; only local loopback is available in Phase 7A."""

from .local import LocalEndpointProvider

__all__ = ["LocalEndpointProvider"]
