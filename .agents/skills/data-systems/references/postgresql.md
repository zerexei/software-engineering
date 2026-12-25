## PostgreSQL review

- Capture the actual predicates, ordering, pagination and representative tenant sizes. Compare estimated rows with observed rows on test data. A sequential scan can be appropriate for a small table or a broad predicate.
- For recent orders filtered by tenant and ordered by creation time, consider a B-tree on `(tenant_id, created_at DESC, id DESC)`. Use the same ordering and tuple cursor for the next page. Measure write cost before adding an index.
- Start with plain EXPLAIN. EXPLAIN ANALYZE executes the statement. Use a test database for write plans and expensive queries.
- For a busy table, separate additive schema changes, bounded resumable backfills, validation and removal. Check lock impact and replica lag at each step.
- Plan concurrent index creation outside a transaction block. Check for an invalid index after interruption before retrying.

## Verification

Compare latency, buffers and rows scanned on the same dataset. Test rollback compatibility with the previous application version and concurrent writers.
