## Guidelines

- Verify JWTs strictly (signature, `exp`, `iss`, `aud`, explicit `algorithms=[...]`) using short-lived access tokens and rotated refresh tokens with server-side revocation.
- Resolve `AuthContext` (`user_id`, `tenant_id`, `roles`) via FastAPI dependencies and enforce RBAC/tenant authorization server-side on every read and mutation.
- Set session/refresh cookies with `HttpOnly`, `Secure`, and `SameSite=Lax`/`Strict`; never combine wildcard CORS with `allow_credentials=True`.
- Apply baseline security headers (`HSTS`, `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `CSP`) and rate-limit auth/public endpoints (e.g., Redis sliding window).
- Never trust client-supplied `tenant_id` headers, decode JWTs with `verify_signature=False`, or store plaintext passwords (use Argon2id/bcrypt).

## Patterns

### Auth Dependency & Role Guard

```python
from dataclasses import dataclass
from fastapi import Depends, HTTPException, status


@dataclass(frozen=True)
class AuthContext:
    user_id: str
    tenant_id: str
    roles: frozenset[str]


def require_role(role: str):
    async def _guard(ctx: AuthContext = Depends(get_auth_context)) -> AuthContext:
        if role not in ctx.roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient permissions.",
            )
        return ctx

    return _guard
```

## Verification

- Verify expired, tampered, or missing tokens return `401`.
- Verify cross-tenant lookups return `404`/`403` and leak no existence signals.
- Verify auth endpoints enforce rate limits and return `429` with `Retry-After`.
- Report failed or skipped checks.
