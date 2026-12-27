## Guidelines

- Gate production deploys on GitHub Environment protection rules, passing CI checks, and immutable artifact tags produced by the build job.
- Roll out new versions using blue/green, canary, or rolling updates requiring `/healthz` readiness before shifting traffic.
- Pair deployments with expand-and-contract database migrations so rollback remains safe.
- Define automatic rollback triggers when `5xx` error rates or latency SLOs breach thresholds.
- Never run destructive migrations during traffic cutover or skip post-deploy smoke checks.

## Patterns

### Staged Release Job Dependencies

```yaml
# Configure protection rules for release tags and the production environment.
on:
  release:
    types: [published]

jobs:
  test-and-scan:
    runs-on: ubuntu-latest
    # lint, typecheck, tests, gitleaks

  build-and-push:
    if: github.event.release.prerelease == false && github.ref_protected
    needs: test-and-scan
    # buildx + trivy + push immutable SHA tag

  deploy-staging:
    needs: build-and-push
    environment: staging
    # deploy SHA tag + run smoke test

  deploy-production:
    needs: deploy-staging
    environment: production # requires manual approval
    # deploy same immutable SHA tag + monitor healthz/5xx
```

## Verification

- Verify staging smoke tests run against the exact immutable image digest promoted to production.
- Verify rollback restores the prior task definition/tag cleanly on failed health checks.
- Report failed or skipped checks.
