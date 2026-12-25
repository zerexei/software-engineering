## Guidelines

- Define reusable `x-limits` and `x-worker` YAML anchors for container resource constraints and worker liveness checks.
- Declare explicit `healthcheck` directives on database, cache, app, and worker services.
- Use `depends_on` with `condition: service_healthy` to avoid startup race conditions.
- Use bind mounts (`./:/app`) and `.env.development` for local development stacks; persist database state with named volumes.
- Never use bare `depends_on: [db]` lists, rebuild production multi-stage images for local edits, or hardcode `localhost` between containers.

## Patterns

### Resource Limits & Worker Anchors

Use for constraining container CPU/memory and monitoring long-running Python workers via a `tmpfs` heartbeat file.

```yaml
x-limits: &limits
  resources:
    limits: { cpus: "0.25", memory: 256m }

x-worker: &worker
  tmpfs: [/tmp]
  healthcheck:
    test: ["CMD", "python", "-c", "from pathlib import Path; import time,sys; sys.exit(time.time()-Path('/tmp/worker-progress').stat().st_mtime >= 150)"]
    interval: 30s
    timeout: 5s
    retries: 2
    start_period: 120s
```

### Local Development Compose Stack

Use for local API, PostgreSQL, and Redis development with hot reload.

```yaml
services:
  api:
    build:
      context: .
      dockerfile: Dockerfile.dev
    ports:
      - "8000:8000"
    volumes:
      - .:/app
      - /app/.venv
    environment:
      - DATABASE_URL=postgresql+asyncpg://postgres:postgres@db:5432/dev_db
      - REDIS_URL=redis://redis:6379/0
    depends_on:
      db:
        condition: service_healthy
      redis:
        condition: service_healthy

  db:
    image: postgres:18-alpine
    environment:
      POSTGRES_DB: dev_db
      POSTGRES_PASSWORD: postgres
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres -d dev_db"]
      interval: 5s
      timeout: 3s
      retries: 5
      start_period: 10s

  redis:
    image: redis:8.12-alpine
    ports:
      - "6379:6379"
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 5s
      timeout: 3s
      retries: 3

volumes:
  postgres_data:
```

## Verification

- Verify all containers start and reach `(healthy)` via `docker compose up -d && docker compose ps`.
- Ensure worker heartbeat containers update `/tmp/worker-progress` within `start_period` (120s).
- Run `docker compose config` to validate YAML anchors and interpolation.
- Report failed or skipped checks.
