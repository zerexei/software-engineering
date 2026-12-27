---
name: infra-docker
description: Use when building, debugging or reviewing Dockerfiles, Docker Compose services, container networking, health checks or runtime security.
---

## Guidelines

- Default to configuration authoring, inspection and validation. Start, stop, recreate or remove containers only when explicitly requested.
- Preserve existing volumes, networks and persistent application data.

- Separate build toolchains from final runtime images using multi-stage builds (< 50MB static, < 200MB Python/Node).
- Prefer lightweight base images (`node:26.15.1-trixie`, `ghcr.io/astral-sh/uv:python3.12-trixie-slim`, `php:8.6-fpm-trixie`, `postgres:18-alpine`, `redis:8.12-alpine`, `traefik:v3.0`), deferring to the target repo's already-pinned versions when present.
- Use dedicated non-root users (`USER appuser:appgroup`) for all production runtime containers.
- Use `x-limits` and `x-worker` YAML anchors in Compose files to standardize resource limits and worker heartbeat checks.
- Use `depends_on` with `condition: service_healthy` when services depend on databases, caches, or upstream readiness.
- Isolate internal services (databases, Redis) on `internal: true` bridge networks.
- Never run production containers as `root`, hardcode secrets in `ENV`, mount `/var/run/docker.sock` read-write, or expose database ports publicly in production.

## Verification

- Validate Compose files with `docker compose config --quiet`. Inspect existing service health with `docker compose ps`.
- Check the configured non-root user in the final Dockerfile stage and any Compose overrides.
- Report failed or skipped checks.

## References

- [dockerfile.md](./references/dockerfile.md) — Read when writing or optimizing multi-stage, FastAPI, or frontend Dockerfiles.
- [compose.md](./references/compose.md) — Read when defining Docker Compose dev/prod stacks, `x-limits`/`x-worker` anchors, or service healthchecks.
- [networking.md](./references/networking.md) — Read when configuring internal networks, `depends_on` readiness, or Traefik v3 TLS ingress.
- [security.md](./references/security.md) — Read when hardening containers, enforcing non-root execution, managing secrets, or scanning images.
