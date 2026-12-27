## Guidelines

- Run lint, type-check, unit/integration tests, and secret/CVE scans on every pull request before building release artifacts.
- Use matrix testing for supported runtime versions and fail fast (`fail-fast: true`) only when appropriate.
- Build and push container images with Docker Buildx, `cache-from`/`cache-to: type=gha`, and immutable `sha`/`semver` tags; scan with Trivy before pushing to production registries.
- Never push images tagged only as `:latest` or skip failed test/scan jobs to unblock a release.

## Patterns

### Build and Scan Without Publishing

```yaml
jobs:
  validate-image:
    runs-on: ubuntu-latest
    permissions:
      contents: read
    steps:
      - uses: actions/checkout@v4
      - uses: docker/setup-buildx-action@v3
      - uses: docker/build-push-action@v6
        with:
          context: .
          load: true
          push: false
          tags: app:ci-scan
          cache-from: type=gha
          cache-to: type=gha,mode=max
      - uses: aquasecurity/trivy-action@0.28.0
        with:
          image-ref: app:ci-scan
          severity: HIGH,CRITICAL
          exit-code: "1"
```

For release workflows, publish the exact scanned image under an immutable
commit SHA tag. Grant ECR access via OIDC only in the protected publishing
job after tests and scans pass. Keep registry credentials out of PR jobs.

## Verification

- Verify `trivy` gates the push step and fails on `HIGH`/`CRITICAL` CVEs.
- Verify pushed images carry immutable commit SHA tags in the registry.
- Report failed or skipped checks.
