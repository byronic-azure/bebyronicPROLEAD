# Pyra SDK (Prototype)

A lightweight Python SDK prototype for a Top Layer Orchestration (ToL) interface.

## Quick Start

```python
from pyra_sdk import PyraClient, ToLRequest

client = PyraClient(endpoint="https://api.pyra.local", api_key="token")
resp = client.submit(
    ToLRequest(
        tenant_id="acme",
        actor_id="external-user-7",
        gateway="public",
        payload={"task": "analyze"},
    )
)
print(resp)
```

## Notes
- The current implementation is a local deterministic stub.
- Do not store API keys in source control.
