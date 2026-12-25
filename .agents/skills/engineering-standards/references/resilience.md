## Guidelines

- **Set explicit timeouts on every integration point** (connect timeout, read/request timeout, DB statement timeout, queue lock timeout). No call may wait indefinitely.
- **Retry only transient, idempotent failures** (`502`, `503`, `504`, network reset) using bounded attempts, exponential backoff, and randomized jitter.
- **Isolate failure domains**: Use circuit breakers to fail fast when a dependency is down, and bulkheads (separate thread/connection pools) so one slow upstream cannot exhaust all capacity.
- **Apply backpressure and load shedding**: Bound queues and concurrency; reject excess load early with `429`/`503` and `Retry-After` instead of collapsing under memory exhaustion.
- **Design graceful degradation**: Serve cached/stale data or disable non-critical features when optional dependencies fail.
- Never retry `4xx` client errors, retry non-idempotent writes without an idempotency key, or ignore steady-state memory/connection pool limits.

## Patterns

### Outbound Resilience Policy

```yaml
outbound_policy:
  connect_timeout_ms: 2000
  request_timeout_ms: 5000
  max_retries: 3
  backoff: exponential_with_jitter
  initial_delay_ms: 500
  max_delay_ms: 4000
  retry_on: [502, 503, 504, network_timeout]
  circuit_breaker:
    failure_threshold_pct: 50
    min_requests: 20
    open_duration_s: 30
```

## Verification

- Verify timeout tests abort slow calls at the configured deadline (e.g., 5s).
- Verify circuit breaker opens after sustained failures and recovers via half-open probes.
- Ensure load tests confirm bounded memory/connection usage and clean `429`/`503` shedding under overload.
- Report failed or skipped checks.
