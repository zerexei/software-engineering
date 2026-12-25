---
name: backend-fastapi
description: Guides Python backend APIs with FastAPI, domain-driven src/ layouts, Pydantic v2 & pydantic-settings, async SQLAlchemy 2.0, dependency injection, auth/security, async workers/WebSockets, and pytest-asyncio + Pyright + Ruff workflows. Use when building, modifying, or testing FastAPI services.
---

## Guidelines

- Organize code by business domain under `src/<package_name>/` (never generic `app/` or flat technical-layer dumping grounds); see [project-structure.md](references/project-structure.md).
- Keep business logic in `service.py` completely decoupled from FastAPI (`HTTPException`, `Request`, `Depends`).
- Centralize typed configuration in `config.py` using `pydantic-settings` and `SecretStr`; never access env vars elsewhere.
- Use async DB drivers (`asyncpg`) and `httpx.AsyncClient` with explicit timeouts—never block the event loop with synchronous I/O inside `async def`.
- Enforce `tenant_id` scoping on all queries/mutations in multi-tenant repos, and return RFC 7807 Problem Details for errors.
- Defer to the target repo's `pyproject.toml`/`uv.lock` for exact dependency versions.
- Validate with `uv run ruff check .`, `uv run ruff format --check .`, `uv run pyright`, and `uv run pytest`.

## Patterns

### Thin Router with Dependency-Injected Service

```python
from fastapi import APIRouter, Depends, status

from my_app.auth.dependencies import AuthContext, get_auth_context
from my_app.orders.dependencies import get_order_service
from my_app.orders.schemas import OrderCreate, OrderResponse
from my_app.orders.service import OrderService

router = APIRouter(prefix="/v1/orders", tags=["orders"])


@router.post("", response_model=OrderResponse, status_code=status.HTTP_201_CREATED)
async def create_order(
    payload: OrderCreate,
    ctx: AuthContext = Depends(get_auth_context),
    service: OrderService = Depends(get_order_service),
) -> OrderResponse:
    return await service.create(tenant_id=ctx.tenant_id, data=payload)
```

## Verification

- Run `uv run ruff check . && uv run ruff format --check . && uv run pyright && uv run pytest`.
- Verify services do not import FastAPI/HTTP objects and cross-tenant requests fail closed (`403`/`404`).
- Report failed or skipped checks.

## References

- [project-structure.md](references/project-structure.md) — Read when scaffolding or reorganizing a FastAPI `src/<package_name>/` domain layout.
- [fastapi-settings.md](references/fastapi-settings.md) — Read when configuring `pydantic-settings`, env vars, or `SecretStr` validation.
- [http-and-schemas.md](references/http-and-schemas.md) — Read when wiring the app factory/lifespan, routers, Pydantic v2 schemas, pagination, DI, middleware, or RFC 7807 error handlers.
- [auth-and-security.md](references/auth-and-security.md) — Read when implementing JWT auth, RBAC, tenant scoping, cookie/session security, headers, or rate limiting.
- [async-and-integrations.md](references/async-and-integrations.md) — Read when calling external APIs (`httpx`), handling webhooks, background tasks, Celery/Redis workers, or WebSockets.
- [testing-and-tooling.md](references/testing-and-tooling.md) — Read when writing `pytest-asyncio` tests, overriding FastAPI dependencies, or configuring Ruff/Pyright.
