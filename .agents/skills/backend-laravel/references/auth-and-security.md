## Guidelines

- Use Laravel Sanctum for SPA cookie-based auth (with CSRF + `HttpOnly`, `Secure`, `SameSite=Lax`) or scoped personal access tokens with explicit abilities and expiration.
- Authorize every resource read/write with Policies/Gates verifying **both** user role and `tenant_id` ownership.
- Configure `RateLimiter::for(...)` on auth, webhook, and public endpoints; return `429` with `Retry-After`.
- Keep CORS origins explicitly allow-listed (never `*` with `supports_credentials = true`).
- Never skip policy checks on route-model-bound resources or store plaintext secrets/tokens.

## Patterns

### Tenant-Scoped Policy

```php
<?php

declare(strict_types=1);

final class OrderPolicy
{
    public function view(User $user, Order $order): bool
    {
        return $user->tenant_id === $order->tenant_id;
    }

    public function delete(User $user, Order $order): bool
    {
        return $user->tenant_id === $order->tenant_id
            && $user->hasRole('admin');
    }
}
```

### Rate Limiter Definition

```php
RateLimiter::for('api', function (Request $request) {
    return Limit::perMinute(60)->by($request->user()?->id ?: $request->ip());
});
```

## Verification

- Verify cross-tenant policy checks deny access (`403`/`404`).
- Verify unauthenticated requests return `401` and excessive requests return `429`.
- Report failed or skipped checks.
