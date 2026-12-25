## Guidelines

- **Enforce invariants at the storage boundary**: Use `UNIQUE`, `CHECK`, foreign keys, or conditional updates (`WHERE version = $expected`) instead of racy read-modify-write checks in app code.
- **Pick the right isolation level**: Default to `READ COMMITTED` / Snapshot Isolation when safe; escalate to optimistic locking, `SELECT ... FOR UPDATE`, or `SERIALIZABLE` for lost-update and write-skew risks (e.g., inventory, balances, double-booking).
- **Account for replication lag**: Route read-your-own-writes requests to the primary (or track replication position) right after a mutation.
- **Partition/shard only when justified**: Scale vertically, index properly, and cache first; if partitioning is required, choose a key that avoids hot spots and minimizes cross-partition transactions.
- Never assume distributed clocks are synchronized for ordering events (use logical/monotonic IDs, sequence numbers, or DB timestamps).

## Patterns

### Optimistic Concurrency Control

```sql
UPDATE invoices
SET status = 'paid', version = version + 1
WHERE id = $1 AND tenant_id = $2 AND version = $3;
-- If affected_rows == 0: conflict detected -> reload and retry or return 409 Conflict.
```

### Preventing Double-Spend / Write Skew

```text
Option A (Atomic conditional update):
  UPDATE accounts SET balance = balance - $amount
  WHERE id = $id AND balance >= $amount;

Option B (Unique constraint):
  UNIQUE (tenant_id, room_id, booking_date)
```

## Verification

- Verify concurrent update tests prove no lost updates, negative balances, or double bookings.
- Ensure critical post-write reads do not fail silently against stale read replicas.
- Confirm partition keys distribute writes evenly under expected traffic.
- Report failed or skipped checks.
