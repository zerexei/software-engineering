## Guidelines

- Write Pest 4 tests covering happy paths, validation failures (`422`), auth failures (`401`/`403`), and cross-tenant isolation (`403`/`404`).
- Use `RefreshDatabase` (or `LazilyRefreshDatabase`) and Eloquent factories with explicit tenant states—never rely on shared seeded rows or execution order.
- Fake external integrations with `Http::fake()`, `Queue::fake()`, and `Event::fake()` so tests stay fast and deterministic.
- Never hit live third-party APIs or skip PHPStan level 8 checks before merging.

## Patterns

### Pest 4 Feature Test with Tenant Isolation

```php
<?php

declare(strict_types=1);

use App\Models\Order;
use App\Models\User;

it('prevents users from viewing another tenant order', function () {
    $user = User::factory()->create(['tenant_id' => 'tenant-a']);
    $otherOrder = Order::factory()->create(['tenant_id' => 'tenant-b']);

    $this->actingAs($user)
        ->getJson("/api/v1/orders/{$otherOrder->id}")
        ->assertForbidden();
});
```

## Verification

- Run `./vendor/bin/pest` and `./vendor/bin/phpstan analyse --level=8`.
- Verify multi-tenant feature tests assert denial across distinct tenants.
- Report failed or skipped checks.
