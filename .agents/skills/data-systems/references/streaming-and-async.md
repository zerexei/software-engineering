## Guidelines

- **Prefer the Transactional Outbox (or CDC)** over dual-writing to a database and a message broker without atomic coordination.
- **Design for at-least-once delivery**: Make every consumer idempotent using a unique event/idempotency key recorded in the same transaction as the state change.
- **Use dead-letter queues (DLQs)** for poison messages that exceed retry limits; alert on DLQ depth and provide a safe replay mechanism.
- **Bound retries with exponential backoff and jitter**; fail fast on non-retryable validation errors.
- Never publish domain events before the database transaction commits, or silently drop failed messages without logging and DLQ routing.

## Patterns

### Transactional Outbox Flow

```text
1. App transaction:
   BEGIN
     UPDATE orders SET status = 'confirmed' WHERE id = $1;
     INSERT INTO outbox (event_id, topic, payload) VALUES ($eid, 'order.confirmed', $json);
   COMMIT

2. Relay worker (polling or CDC):
   - Reads unpublished outbox rows
   - Publishes to broker
   - Marks row published (broker may receive duplicates -> consumer is idempotent)
```

### Message Envelope Schema

```json
{
  "event_id": "evt_01J9X7K2M8N4P6Q8R0S2T4V6W8",
  "event_type": "order.confirmed",
  "schema_version": 1,
  "occurred_at": "2026-08-06T08:30:00.000Z",
  "tenant_id": "tenant_12345",
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01",
  "payload": { "order_id": "ord_7711" }
}
```

## Verification

- Verify duplicate delivery of the same `event_id` produces the exact same final state with no side-effect duplication.
- Ensure poison messages route to a DLQ after bounded retries and emit an alert.
- Confirm `traceparent` and `tenant_id` propagate across async job boundaries.
- Report failed or skipped checks.
