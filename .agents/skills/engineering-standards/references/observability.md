## Guidelines

- Emit single-line structured JSON logs to `stdout`/`stderr` in production; never write free-form strings or use `print()`/`console.log()`.
- Include required fields on every log line: `timestamp` (ISO 8601 UTC), `level`, `service`, `logger`, `message`, `trace_id`, `span_id`, and `tenant_id` (when scoped).
- Propagate W3C Trace Context (`traceparent`) and `X-Request-ID` across inbound HTTP, outbound HTTP, queues, and background jobs.
- Track RED metrics (Rate, Errors, Duration percentiles `p50`/`p95`/`p99`) on every service endpoint and worker queue.
- Alert on actionable SLO burn rates (error budget / latency thresholds), not transient single-request spikes.
- Never log secrets, authorization headers, session tokens, passwords, or unmasked PII.

## Patterns

### Structured JSON Log Schema

```json
{
  "timestamp": "2026-08-06T08:30:00.000Z",
  "level": "ERROR",
  "service": "orders-api",
  "logger": "orders.payment_client",
  "message": "Payment gateway timeout",
  "trace_id": "4bf92f3577b34da6a3ce929d0e0e4736",
  "span_id": "00f067aa0ba902b7",
  "request_id": "req_01J9X7K2M8N4P6Q8R0S2T4V6W8",
  "tenant_id": "tenant_12345",
  "duration_ms": 5002,
  "error_code": "UPSTREAM_TIMEOUT"
}
```

### Trace & Request Propagation Headers

```http
traceparent: 00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01
X-Request-ID: req_01J9X7K2M8N4P6Q8R0S2T4V6W8
```

### Baseline Alert Thresholds

```yaml
alerts:
  http_5xx_error_rate: "> 1% for 5m"
  http_p95_latency_ms: "> 500ms for 10m"
  worker_queue_lag_s: "> 120s for 5m"
  healthcheck_failure: "2 consecutive failures"
```

## Verification

- Verify logs emitted under load are valid single-line JSON containing `trace_id`, `request_id`, and `tenant_id`.
- Ensure outbound calls and async jobs preserve `traceparent`.
- Run a smoke request and confirm no secrets or PII appear in log output.
- Report failed or skipped checks.
