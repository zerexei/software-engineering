## Guidelines

- **Model resources consistently**: Use plural nouns (`/v1/orders/{id}`), standard HTTP verbs (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`), and predictable status codes (`200`, `201`, `204`, `400`, `401`, `403`, `404`, `409`, `422`, `429`).
- **Require idempotency for retriable mutations**: Support an `Idempotency-Key` header on `POST` endpoints that create financial records, trigger side effects, or handle webhooks.
- **Prefer cursor-based pagination** over large offset pagination for growing collections; cap `limit` to a safe maximum (e.g., `100`).
- **Return RFC 7807 Problem Details** (`application/problem+json`) with stable error codes for all error responses.
- **Evolve APIs backward-compatibly**: Prefer additive optional fields; version breaking changes explicitly (`/v2/...`) with deprecation notices (`Sunset`, `Deprecation` headers).
- **Use async job resources (`202 Accepted`)** for long-running operations instead of blocking HTTP connections.
- Never return `200 OK` for error payloads, expose raw database schemas directly as public contracts, or accept unbounded query limits.

## Patterns

### Cursor Pagination Response

```json
{
  "data": [
    { "id": "ord_7711", "status": "confirmed", "total_cents": 14999 }
  ],
  "next_cursor": "eyJpZCI6Im9yZF83NzExIn0",
  "has_more": true
}
```

### Long-Running Operation (`202 Accepted`)

```http
HTTP/1.1 202 Accepted
Location: /v1/exports/exp_01J9X7K2
Retry-After: 5
```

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

## Verification

- Verify all endpoints adhere to documented OpenAPI / JSON Schema contracts.
- Ensure retried `POST` requests with the same `Idempotency-Key` return the original result without duplicating side effects.
- Confirm error responses use RFC 7807 and omit internal stack traces.
- Report failed or skipped checks.
