---
name: data-systems
description: Use for PostgreSQL schemas and query plans, Redis caching, migrations, data modeling, transactions, consistency, messaging and batch pipelines.
---

## Guidelines

- Model data around real read/write access patterns, not hypothetical future queries.
- Plan schema changes to be backward- and forward-compatible (expand-and-contract migrations) so deployments remain zero-downtime.
- Choose the weakest consistency/isolation level that preserves domain invariants, and enforce critical invariants in the database (constraints, unique indexes, transactions)—not only in application code.
- Treat distributed networks as unreliable: assume retries, duplicate deliveries, reordering, and replication lag will occur.
- Design consumers and jobs to be idempotent when using at-least-once delivery.
- Never run destructive migrations in a single step, rely on read-then-write checks without locking/constraints for invariants, or use unbounded offset pagination on large growing tables.

## Patterns

### Expand-and-Contract Schema Migration

Keep old and new application code compatible across deployments.

```text
1. Expand:   Add nullable column / new table (no breaking drop/rename).
2. Dual-write: Update app to write both old and new shapes; backfill existing rows in batches.
3. Read-switch: Switch reads to the new shape after backfill verification.
4. Contract: Remove old writes, then drop deprecated column/table in a later release.
```

### Idempotent Consumer Pattern

```text
on_event(event):
  BEGIN TRANSACTION
    INSERT INTO processed_events (event_id, processed_at)
    VALUES (event.id, NOW())
    ON CONFLICT (event_id) DO NOTHING
    IF no_row_inserted:
      COMMIT and return  # duplicate delivery safely ignored
    apply_domain_change(event)
  COMMIT
```

## Verification

- Verify migrations run cleanly forward and can be rolled back or tolerated by the previous app version.
- Ensure critical uniqueness, foreign-key, and state invariants are enforced by DB constraints or transactions.
- Inspect query plans with EXPLAIN. Use ANALYZE only for safe executions on representative test data.
- Report failed or skipped checks.

## References

- [data-modeling-and-storage.md](references/data-modeling-and-storage.md) — Read when designing schemas, migrations, indexes, or choosing between relational, document, and graph models.
- [distributed-consistency.md](references/distributed-consistency.md) — Read when handling concurrent writes, transactions, isolation levels, replication lag, or sharding.
- [streaming-and-async.md](references/streaming-and-async.md) — Read when building event-driven pipelines, message consumers, outbox/CDC flows, or batch jobs.

- [postgresql.md](references/postgresql.md) — Query plans, indexes and migrations on active tables.
- [redis.md](references/redis.md) — Cache contracts, expiration, invalidation and failure handling.
