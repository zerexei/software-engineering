## Redis cache contract

- Name the durable source of truth and the maximum acceptable staleness. Include environment, schema version, tenant and authorization scope in keys when they affect visibility.
- For cache-aside reads, fetch on miss and set a bounded TTL with jitter. Invalidate after commit. If concurrent reads can refill stale data, use a versioned key or bypass the cache for read-after-write guarantees.
- Coalesce concurrent misses for hot keys and bound fallback traffic so a Redis outage cannot saturate PostgreSQL.
- Separate disposable caches from queues or durable state with different persistence and eviction requirements. Avoid unbounded values and full keyspace scans on request paths.

## Verification

Test expiry, stale fills, tenant isolation and an unavailable cache. Monitor hit ratio, memory, evictions, latency and fallback database load.
