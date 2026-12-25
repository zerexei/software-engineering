## Application boundaries

- Group behavior by domain. Keep HTTP parsing and serialization in adapters, business invariants in the domain and transaction coordination in application services.
- Prefer a module boundary first. Split a service when independent deployment, scaling or ownership justifies the network and consistency costs.
- Give each write model one owner. Expose operations through a narrow contract and avoid direct writes to another module’s tables.
- Derive tenant context from authenticated membership. Carry it across repository calls, cache keys and queued jobs. Reject unauthorized tenant selection before accessing data.

### Multi-Tenant Query Scoping

```sql
-- Always filter by tenant_id (and/or enable PostgreSQL RLS)
SELECT id, status, total_cents
FROM orders
WHERE tenant_id = $1 AND id = $2;
```

## Verification

Test access with two tenants sharing similar identifiers. Verify that reads, updates, cache hits and background work cannot cross the boundary. Check dependency direction and transaction ownership.
