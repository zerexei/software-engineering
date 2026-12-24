
## Core Philosophy & Constraints

- **Domain-Driven Organization**: Group code by business domain (`auth/`, `users/`), not technical layer.
- **Standard Python Packaging**: Use the `src/<package_name>/` layout with package configuration defined in `pyproject.toml`.
- **Framework-Agnostic Core**: Business logic in `service.py` must remain decoupled from FastAPI and HTTP-specific concerns.
- **Explicit File Boundaries**: Each domain owns its models, schemas, routers, services, and dependencies.
- **Pragmatic Architecture**: Introduce additional abstractions only when justified by domain complexity. Avoid premature abstraction and unnecessary boilerplate.

## Standard Project Directory Layout

```text
<project-name>/
├── pyproject.toml
├── src/
│   └── <package_name>/
│       ├── __init__.py
│       ├── main.py
│       ├── config.py
│       ├── database.py
│       ├── auth/
│       │   ├── __init__.py
│       │   ├── router.py
│       │   ├── schemas.py
│       │   ├── models.py
│       │   ├── service.py
│       │   └── dependencies.py
│       ├── users/
│       │   ├── __init__.py
│       │   ├── router.py
│       │   ├── schemas.py
│       │   ├── models.py
│       │   └── service.py
│       └── shared/
│           ├── __init__.py
│           └── exceptions.py
└── tests/
    ├── conftest.py
    ├── test_main.py
    ├── auth/
    │   └── test_service.py
    └── users/
        └── test_service.py
```

## Python Packaging & Import Conventions

- Use `src/<package_name>/` as the application package root.
- Use the actual application name as the package name instead of a generic `app`.
- Use `snake_case` for importable Python package and module names.
- Define package metadata, dependencies, build configuration, and development tooling in `pyproject.toml`.
- Configure the build backend to discover packages under `src/`.
- Install the project into the development environment using `uv sync`.
- Prefer absolute imports rooted at the application package.
- Never include `src` in Python import paths.
- Never modify `sys.path` or rely on manual `PYTHONPATH` configuration to resolve application imports.
- Keep tests outside the application package.

Example:

```python
from my_app.auth.service import AuthService
from my_app.users.models import User
from my_app.shared.exceptions import DomainException
```

Application entry point:

```bash
uv run uvicorn my_app.main:app --reload
```

## Layer Responsibilities

| File / Component | Layer | Primary Responsibility |
| :--- | :--- | :--- |
| `main.py` | Composition Root | Application initialization, lifespan management, middleware, router registration, and exception handlers. |
| `config.py` | Configuration | Typed application settings using Pydantic Settings. |
| `database.py` | Infrastructure | Database engine, session factory, and shared declarative base. |
| `router.py` | HTTP Boundary | Request handling, dependency injection, service invocation, and HTTP responses. |
| `service.py` | Business Logic | Business rules, database operations, transaction coordination, and external service orchestration. |
| `models.py` | Persistence | SQLAlchemy 2.0 ORM models using `DeclarativeBase`, `Mapped[]`, and `mapped_column()`. |
| `schemas.py` | Contract & Validation | Pydantic V2 request, response, and data validation schemas. |
| `dependencies.py` | Injection | Domain-specific FastAPI dependencies, authentication, authorization, and service construction. |
| `shared/exceptions.py` | Common | Framework-agnostic exceptions shared across domains. |

## Architectural Boundaries

- Routers may depend on services, schemas, and dependencies.
- Services may depend on models, schemas, domain exceptions, and infrastructure abstractions.
- Services must not import FastAPI, HTTP exceptions, routers, or HTTP-specific dependencies.
- Translate domain exceptions into HTTP responses at the HTTP boundary.
- Keep transaction boundaries explicit within the business workflow.
- Avoid circular dependencies between domains.
- Keep domain-specific code within its owning domain.
- Place code in `shared/` only when it is genuinely reusable across multiple domains.
- Create additional modules such as `repository.py`, `events.py`, or `exceptions.py` only when justified by complexity.
- Do not create empty files solely to satisfy the directory structure.

## Forbidden Anti-Patterns

- **Flat Application Layout**: Placing application modules directly in the project root or directly under `src/`.
- **Generic Package Names**: Using `app` as the default package name instead of the actual application name.
- **Technical Layer Grouping**: Creating global `controllers/`, `services/`, and `models/` dumping ground directories.
- **Monolithic `utils.py`**: Placing uncategorized helper functions in a central utility module.
- **Fat Routers**: Implementing business logic or complex database operations inside HTTP route handlers.
- **Framework-Coupled Services**: Using `HTTPException`, `Request`, `Depends`, or other FastAPI-specific objects inside business services.
- **Premature Abstraction**: Introducing repositories, interfaces, factories, or additional layers without a concrete requirement.
- **Import Path Workarounds**: Manipulating `sys.path` or importing modules through the `src` directory.

## Verification & Testing

- **Package Installation**: Verify that the application package is installed and importable through its configured package name.
- **Linting & Formatting**: Use Ruff for linting, formatting, and import sorting.
- **Static Type Checking**: Use Pyright for type verification.
- **Import Boundaries**: Use Ruff banned-import rules for prohibited dependencies and `import-linter` when strict architectural enforcement is required.
- **Unit Testing**: Test business services independently from FastAPI.
- **Integration Testing**: Verify database operations, transactions, and external integrations.
- **API Testing**: Test HTTP endpoints using HTTPX and FastAPI's ASGI application.
- **Test Organization**: Mirror business domains under `tests/` as the application grows.
- **Async Testing**: Use `pytest-asyncio` for asynchronous test cases.

Run verification from the project root:

```bash
uv sync
uv run ruff check .
uv run ruff format --check .
uv run pyright
uv run pytest
```
