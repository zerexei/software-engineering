## Guidelines

- Build the app inside a `create_app()` factory using FastAPI's async `lifespan` context manager for startup/shutdown resources (DB engine, HTTP client pools)—never deprecated `@app.on_event`.
- Version public routes under `/v1/...` with explicit `response_model`, status codes, and Pydantic v2 schemas (`ConfigDict(from_attributes=True)` for ORM mapping).
- Use cursor-based pagination (capped `limit <= 100`) on growing collections; allow-list filter/sort fields explicitly.
- Register global exception handlers translating domain exceptions into RFC 7807 `application/problem+json` responses without leaking tracebacks.
- Propagate `X-Request-ID` / `traceparent` and attach security headers in middleware.
- Never return raw SQLAlchemy ORM models, accept arbitrary sort column strings, or put business logic in route handlers.

## Patterns

### App Factory, Lifespan & RFC 7807 Error Handler

```python
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from my_app.shared.exceptions import DomainError


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    # initialize shared async resources (e.g., httpx client, DB pool)
    yield
    # dispose resources cleanly


def create_app() -> FastAPI:
    app = FastAPI(title="My API", lifespan=lifespan)

    @app.exception_handler(DomainError)
    async def handle_domain_error(request: Request, exc: DomainError) -> JSONResponse:
        return JSONResponse(
            status_code=exc.status_code,
            media_type="application/problem+json",
            content={
                "type": f"https://api.example.com/errors/{exc.code}",
                "title": exc.title,
                "status": exc.status_code,
                "detail": exc.detail,
                "instance": request.url.path,
            },
        )

    return app
```

### Pydantic v2 Response Schema & Cursor Page

```python
from datetime import datetime
from typing import Generic, TypeVar
from pydantic import BaseModel, ConfigDict, Field

T = TypeVar("T")


class OrderResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    status: str
    total_cents: int
    created_at: datetime


class CursorPage(BaseModel, Generic[T]):
    data: list[T]
    next_cursor: str | None = None
    has_more: bool


class ListParams(BaseModel):
    limit: int = Field(default=25, ge=1, le=100)
    cursor: str | None = None
```

## Verification

- Verify `create_app()` initializes and tears down async resources cleanly.
- Verify domain errors return `application/problem+json` with no stack trace.
- Confirm list endpoints reject `limit > 100` and unknown sort fields with `422`.
- Report failed or skipped checks.
