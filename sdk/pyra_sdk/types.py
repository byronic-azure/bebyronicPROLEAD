from dataclasses import dataclass, field
from typing import Any, Dict, Optional


@dataclass
class ToLRequest:
    tenant_id: str
    actor_id: str
    gateway: str
    payload: Dict[str, Any] = field(default_factory=dict)
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class ToLResponse:
    request_id: str
    status: str
    output: Dict[str, Any] = field(default_factory=dict)
    risk_score: Optional[float] = None
