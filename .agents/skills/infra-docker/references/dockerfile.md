## Guidelines

- Separate dependency compilation from runtime stages using multi-stage builds.
- Prefer lightweight Slim, trixie or Alpine base images (`node:26.15.1-trixie`, `nginx:alpine`, `ghcr.io/astral-sh/uv:python3.12-trixie-slim`, `python:3.12-slim-trixie`).
- Copy dependency manifests (`package*.json`, `pyproject.toml`, `uv.lock`) before application source code to preserve layer caching.
- Use BuildKit cache mounts (`--mount=type=cache,target=/root/.cache/uv`) for `uv sync`.
- Set `PYTHONUNBUFFERED=1` and `UV_PROJECT_ENVIRONMENT=/app/.venv` for Python containers.
- Never install `uv` via `pip` on top of standard Python images or ship full OS images with compilers.

## Patterns

### Multi-Stage Frontend Build

Use for production React, Vue 3, Svelte, or Vite static bundles.

```dockerfile
FROM node:26.15.1-trixie AS builder
WORKDIR /app

COPY package*.json ./
RUN npm ci

COPY . .
RUN npm run build

FROM nginx:alpine AS runner
WORKDIR /usr/share/nginx/html

COPY --from=builder /app/dist .
COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

### Frontend Dev Dockerfile (React, Vue, JS)

Use for local development with bind mounts and hot reload.

```dockerfile
FROM node:26.15.1-trixie

WORKDIR /app

COPY package*.json ./
RUN npm ci

COPY . .

CMD ["npm", "run", "dev"]
```

### FastAPI (`uv`) Production Dockerfile

Use for Python 3.12 services using `uv`, BuildKit caching, and a minimal runtime stage.

```dockerfile
FROM ghcr.io/astral-sh/uv:python3.12-trixie-slim AS builder

WORKDIR /app

ENV UV_COMPILE_BYTECODE=1
ENV UV_LINK_MODE=copy

COPY pyproject.toml uv.lock ./
ARG WITH_ARCHIVE=false
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked --no-dev $(if [ "$WITH_ARCHIVE" = true ]; then echo "--extra archive"; fi) --no-install-project

COPY . .
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked --no-dev $(if [ "$WITH_ARCHIVE" = true ]; then echo "--extra archive"; fi)

FROM python:3.12-slim-trixie

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
ENV PATH="/app/.venv/bin:$PATH"

COPY --from=builder /app/.venv /app/.venv

COPY . .

RUN useradd --create-home --uid 10001 appuser
USER appuser
CMD ["uvicorn", "app_name.main:app", "--host", "0.0.0.0", "--port", "3001"]
```

## Verification

- Verify image size via `docker image ls` (< 50MB static apps, < 200MB Python/Node apps).
- Ensure dependency layers remain cached when only source files change.
- Report failed or skipped checks.
