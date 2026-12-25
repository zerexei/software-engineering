## Guidelines

- **Match model to access pattern**: Prefer relational schemas for normalized, multi-entity joins and strong integrity; use document models for self-contained, rarely joined aggregates; use graph models only when traversals dominate.
- **Design for schema evolution**: Favor additive, nullable fields and versioned contracts; avoid renaming or dropping columns while older readers/writers are still deployed.
- **Understand index trade-offs**: Every secondary index speeds reads and slows writes; index columns used in `WHERE`, `JOIN`, and `ORDER BY` (leading-column rule for composite B-trees).
- **Prefer LSM/append-optimized stores for heavy write/time-series workloads** and B-tree/OLTP stores for point lookups and transactional updates.
- Never store derived values without a clear invalidation/rebuild strategy, or query unbounded tables without limits and indexes.

## Patterns

### Composite Index Ordering Rule

```sql
-- Query: WHERE tenant_id = ? AND status = ? ORDER BY created_at DESC LIMIT 50
-- Put equality columns first, range/sort columns last:
CREATE INDEX idx_orders_tenant_status_created
ON orders (tenant_id, status, created_at DESC);
```

### Safe Expand-and-Contract Column Rename

```sql
-- Step 1 (Expand): add new column
ALTER TABLE users ADD COLUMN display_name TEXT;
-- Step 2: backfill in bounded batches, dual-write in app
-- Step 3: switch reads to display_name
-- Step 4 (Contract, later release): drop old column
ALTER TABLE users DROP COLUMN full_name;
```

## Verification

- Verify `EXPLAIN ANALYZE` shows index scans rather than sequential scans on large tables.
- Ensure migrations avoid long table-locking rewrites on hot production tables.
- Confirm backup/restore and schema rollback safety for destructive changes.
- Report failed or skipped checks.
