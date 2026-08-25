from __future__ import annotations

import uuid
from dataclasses import asdict
from typing import Dict

from .types import ToLRequest, ToLResponse


class PyraClient:
    """Minimal SDK surface for ToL-compatible interactions."""

    def __init__(self, endpoint: str, api_key: str) -> None:
        self.endpoint = endpoint.rstrip("/")
        self.api_key = api_key

    def submit(self, request: ToLRequest) -> ToLResponse:
        """Submit a request into ToL.

        In this repository baseline, the method returns a deterministic local stub.
        Replace with actual HTTP or message-bus transport in production.
        """
        _serialized: Dict[str, object] = asdict(request)
        request_id = str(uuid.uuid4())
        return ToLResponse(
            request_id=request_id,
            status="accepted",
            output={
                "orchestrator": "iAiA_18",
                "endpoint": self.endpoint,
                "gateway": request.gateway,
                "echo": _serialized,
            },
            risk_score=0.0,
        )
