## Guidelines

- Prefer single-purpose `Action` classes (`CreateOrderAction`, `CancelInvoiceAction`) invoked by thin controllers, jobs, or CLI commands.
- Introduce a `Service` or `Repository` only when domain orchestration or complex persistence genuinely justifies it—avoid thin pass-through abstractions.
- Wrap multi-write mutations in `DB::transaction()` and enforce invariants with database constraints as well as application checks.
- Always pass explicit `tenant_id` into Actions/queries and eager-load relations with `with()` to prevent N+1 queries.
- Never put Eloquent queries in controllers or pass raw `Request` objects into domain Actions.

## Patterns

### Single-Purpose Action Class

```php
<?php

declare(strict_types=1);

final readonly class CreateOrderAction
{
    public function handle(string $tenantId, array $data): Order
    {
        return DB::transaction(function () use ($tenantId, $data): Order {
            return Order::query()->create([
                'tenant_id'   => $tenantId,
                'status'      => OrderStatus::Pending,
                'total_cents' => $data['total_cents'],
            ]);
        });
    }
}
```

## Verification

- Verify Actions are reusable outside HTTP controllers (jobs/commands/unit tests).
- Verify list/detail queries eager-load relations without N+1 regressions.
- Run `./vendor/bin/phpstan analyse --level=8`.
- Report failed or skipped checks.
