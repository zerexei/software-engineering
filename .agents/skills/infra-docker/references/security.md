## Guidelines

- Run all production application processes as a dedicated unprivileged user (`USER appuser:appgroup`).
- Pass runtime secrets via environment variables or secret mounts; never bake secrets into `ENV` or image layers.
- Mount `/var/run/docker.sock` strictly read-only (`:ro`) when required by Traefik or monitoring agents.
- Scan production images with Trivy or Docker Scout in CI pipelines and remediate `HIGH`/`CRITICAL` CVEs.
- Never run containers as `root`, hardcode API keys/passwords in Dockerfiles, or deploy images with unpatched critical vulnerabilities.

## Patterns

### Non-Root Runtime User

Use in final runtime stages to drop root privileges.

```dockerfile
FROM python:3.12-slim

RUN groupadd -g 10001 appgroup && \
    useradd -u 10001 -g appgroup -s /bin/false appuser

WORKDIR /app
COPY --chown=appuser:appgroup . /app

USER appuser:appgroup

EXPOSE 8000
CMD ["uvicorn", "app_name.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Vulnerability Scan

Use in CI pipelines before pushing images to production registries.

```bash
trivy image --severity HIGH,CRITICAL my-app:latest
```

## Verification

- Verify non-root execution via `docker run --rm my-app:latest whoami` (must return `appuser`, not `root`).
- Ensure no secrets are committed or baked into image layers (`docker history my-app:latest`).
- Run `trivy image --severity HIGH,CRITICAL my-app:latest`.
- Report failed or skipped checks.
