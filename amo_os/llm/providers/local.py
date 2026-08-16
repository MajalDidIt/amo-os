"""Narrow local-loopback provider. It cannot reach arbitrary remote hosts."""

import json
from typing import Mapping
from urllib.parse import urlparse
from urllib.request import Request, urlopen

from ..base import AdvisoryProvider, AdvisoryProviderError, LocalModelConfig


def _validate_loopback_endpoint(endpoint: str) -> None:
    parsed = urlparse(endpoint)
    if parsed.scheme != "http" or parsed.hostname not in {"127.0.0.1", "localhost", "::1"}:
        raise AdvisoryProviderError("Local advisory endpoint must be an explicit http loopback address.")
    if parsed.username or parsed.password or parsed.query or parsed.fragment:
        raise AdvisoryProviderError("Local advisory endpoint may not contain credentials or extra URL components.")


class LocalEndpointProvider(AdvisoryProvider):
    """POST minimized advisory context to one configured local model endpoint."""

    def __init__(self, config: LocalModelConfig) -> None:
        if config.provider_type != "local" or config.endpoint_type != "loopback":
            raise AdvisoryProviderError("Phase 7A supports only an explicit local loopback advisory provider.")
        _validate_loopback_endpoint(config.endpoint)
        self.config = config

    def recommend(self, context: Mapping[str, object]) -> str:
        request = Request(
            self.config.endpoint,
            data=json.dumps(dict(context), ensure_ascii=False).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urlopen(request, timeout=self.config.timeout_seconds) as response:
                body = response.read(65536).decode("utf-8")
        except Exception as exc:
            raise AdvisoryProviderError("Configured local advisory provider is unavailable or timed out.") from exc
        return body
