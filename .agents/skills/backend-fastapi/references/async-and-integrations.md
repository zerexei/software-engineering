## Guidelines

- **Outbound HTTP**: Use a shared `httpx.AsyncClient` with explicit connect/read timeouts; apply bounded retries with exponential backoff and jitter only for transient idempotent errors.
- **Webhooks**: Verify HMAC signatures against the **raw** request body using `hmac.compare_digest`, reject stale timestamps, and persist event IDs idempotently before processing.
- **Background work**: Use FastAPI `BackgroundTasks` only for cheap, fire-and-forget non-critical work; use Celery/Redis (with transactional outbox, acks-late, and idempotent tasks) for durable jobs.
- **WebSockets**: Authenticate during the handshake before `accept()`, scope subscriptions by `tenant_id`, and handle disconnect cleanup cleanly.
- Never use blocking `requests` inside `async def`, verify webhooks on parsed JSON instead of raw bytes, or queue critical jobs in-process without persistence.

## Patterns

### Raw-Body Webhook Signature Verification

```python
import hashlib
import hmac
from fastapi import HTTPException, Request, status


def verify_hmac_signature(raw_body: bytes, signature: str, secret: str) -> None:
    expected = hmac.new(secret.encode(), raw_body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, signature):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid webhook signature.",
        )
```

### Shared Resilient `httpx.AsyncClient`

```python
import httpx

client = httpx.AsyncClient(
    base_url="https://api.stripe.com",
    timeout=httpx.Timeout(5.0, connect=2.0),
)
```

## Verification

- Verify tampered webhook signatures return `401` and replayed event IDs are ignored idempotently.
- Verify slow outbound calls time out cleanly at the configured deadline.
- Verify durable async tasks survive worker restarts without losing messages.
- Report failed or skipped checks.
