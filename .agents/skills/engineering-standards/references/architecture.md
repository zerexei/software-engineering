## Guidelines

- Scope every multi-tenant query, mutation, and cache key by `tenant_id`; backstop with PostgreSQL Row-Level Security (RLS) where appropriate.
- Return RFC 7807 Problem Details JSON (`type`, `title`, `status`, `detail`, `instance`) with `application/problem+json` for all API errors.
- Wrap external HTTP/DB/queue calls with explicit timeouts, bounded retries with exponential backoff and jitter, and circuit breakers.
- Validate all inputs at system boundaries, apply least-privilege RBAC, encrypt sensitive data in transit and at rest, and never log secrets or PII.
- Never swallow exceptions silently, leak stack traces to clients, or trust client-supplied `tenant_id` headers without authorization checks.

## Patterns

### RFC 7807 Problem Details Response

```json
{
  "type": "https://api.example.com/errors/insufficient-quota",
  "title": "Quota Exceeded",
  "status": 429,
  "detail": "Tenant has reached the monthly API request limit of 10000.",
  "instance": "/v1/orders"
}
```

### Multi-Tenant Query Scoping

```sql
-- Always filter by tenant_id (and/or enable PostgreSQL RLS)
SELECT id, status, total_cents
FROM orders
WHERE tenant_id = $1 AND id = $2;
```

### Resilient Outbound HTTP Policy

Enforce explicit timeouts, bounded retries, and exponential backoff with jitter on transient errors (`5xx`, network timeouts). Never retry non-idempotent mutations without an idempotency key.

```yaml
outbound_http_policy:
  connect_timeout_ms: 2000
  request_timeout_ms: 5000
  max_retries: 3
  backoff: exponential_with_jitter
  initial_delay_ms: 500
  max_delay_ms: 4000
  retry_on: [502, 503, 504, network_timeout]
```

## Verification

- Verify cross-tenant access tests return `404` or `403` (never another tenant's data).
- Verify outbound client throws timeout exception at 5s and retries exactly 3 times on `503`.
- Ensure API error responses conform to RFC 7807 and omit internal stack traces.
- Report failed or skipped checks.
