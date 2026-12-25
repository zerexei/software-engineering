---
name: backend-laravel
description: Guides PHP backend APIs with Laravel 12, thin controllers, single-purpose Action classes, Eloquent models, FormRequests, JSON Resources, Sanctum auth, Reverb WebSockets, Redis queues, and Pest 4 tests. Use when building, modifying, or testing Laravel services.
---

## Guidelines

- Keep controllers thin: validate via `FormRequest`, delegate business logic to single-purpose `Action` classes (or cohesive Services), and serialize output with JSON `Resource` classes.
- Enforce `tenant_id` scoping on all Eloquent queries, mutations, and policies in multi-tenant repos; never perform unscoped lookups in multi-tenant flows.
- Defer to the target repo's `composer.json`/`composer.lock` for exact PHP and Laravel versions.
- Eager-load relationships (`with()`) to prevent N+1 queries and wrap multi-write invariants in `DB::transaction()`.
- Use typed PHP (`declare(strict_types=1);`), explicit return types, and PHPStan level 8 + Pest 4 tests.
- Never place business logic in controllers, bypass `FormRequest` validation, or pass `$request->all()` into model mass assignment.

## Patterns

### Thin Invokable Controller Delegating to Action

```php
<?php

declare(strict_types=1);

final class StoreOrderController extends Controller
{
    public function __invoke(StoreOrderRequest $request, CreateOrderAction $action): JsonResponse
    {
        $order = $action->handle(
            tenantId: $request->user()->tenant_id,
            data: $request->validated(),
        );

        return (new OrderResource($order))
            ->response()
            ->setStatusCode(Response::HTTP_CREATED);
    }
}
```

## Verification

- Run `./vendor/bin/phpstan analyse --level=8` and `./vendor/bin/pest`.
- Verify cross-tenant access tests fail closed (`403`/`404`) and no N+1 queries occur on list endpoints.
- Report failed or skipped checks.

## References

- [architecture-and-actions.md](references/architecture-and-actions.md) — Read when structuring thin controllers, single-purpose Actions, Services, or Eloquent query boundaries.
- [http-and-resources.md](references/http-and-resources.md) — Read when defining versioned routes, FormRequests, JSON Resources, middleware, pagination, or RFC 7807 error rendering.
- [auth-and-security.md](references/auth-and-security.md) — Read when configuring Sanctum auth, Policies/Gates, tenant authorization, sessions, or rate limiting.
- [async-and-integrations.md](references/async-and-integrations.md) — Read when calling external HTTP APIs, handling webhooks, events/listeners, Redis queue jobs, or Reverb WebSockets.
- [testing.md](references/testing.md) — Read when writing Pest 4 unit/feature tests, model factories, or fakes/mocks.
