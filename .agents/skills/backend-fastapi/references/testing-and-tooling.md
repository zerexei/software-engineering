## Guidelines

- Test business services directly as pure async/sync unit tests decoupled from FastAPI; use `httpx.AsyncClient` with `ASGITransport(app=app)` for HTTP integration tests.
- Override dependencies cleanly with `app.dependency_overrides[dep] = fake_dep` and always clear overrides in fixture teardown (`finally: app.dependency_overrides.clear()`).
- Use `pytest-asyncio` with explicit `asyncio_mode = "auto"` in `pyproject.toml` and isolate database state per test via rollback transactions or ephemeral test containers.
- Enforce Ruff linting/formatting/import sorting and Pyright strict type checking in CI.
- Never leave `dependency_overrides` leaking across tests or hit live external APIs from automated test suites.

## Patterns

### Async ASGI Test Client & Dependency Override

```python
from collections.abc import AsyncIterator
import pytest
from httpx import ASGITransport, AsyncClient

from my_app.main import create_app
from my_app.orders.dependencies import get_order_service


@pytest.fixture
async def client(fake_order_service) -> AsyncIterator[AsyncClient]:
    app = create_app()
    app.dependency_overrides[get_order_service] = lambda: fake_order_service
    try:
        async with AsyncClient(
            transport=ASGITransport(app=app),
            base_url="http://test",
        ) as ac:
            yield ac
    finally:
        app.dependency_overrides.clear()
```

### Verification Commands

```bash
uv run ruff check .
uv run ruff format --check .
uv run pyright
uv run pytest
```

## Verification

- Verify tests pass in parallel/randomized order with zero leaked overrides or DB state.
- Verify `ruff check`, `ruff format --check`, and `pyright` exit with code `0`.
- Report failed or skipped checks.
