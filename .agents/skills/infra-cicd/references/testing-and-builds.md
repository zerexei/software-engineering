## Guidelines

- Run lint, type-check, unit/integration tests, and secret/CVE scans on every pull request before building release artifacts.
- Use matrix testing for supported runtime versions and fail fast (`fail-fast: true`) only when appropriate.
- Build and push container images with Docker Buildx, `cache-from`/`cache-to: type=gha`, and immutable `sha`/`semver` tags; scan with Trivy before pushing to production registries.
- Never push images tagged only as `:latest` or skip failed test/scan jobs to unblock a release.

## Patterns

### Build, Scan & Push Image (OIDC + Buildx)

```yaml
jobs:
  build-and-push:
    runs-on: ubuntu-latest
    permissions:
      id-token: write
      contents: read
    steps:
      - uses: actions/checkout@v4
      - uses: aws-actions/configure-aws-credentials@v4
        with:
          role-to-assume: ${{ vars.AWS_DEPLOY_ROLE_ARN }}
          aws-region: ${{ vars.AWS_REGION }}
      - id: login-ecr
        uses: aws-actions/amazon-ecr-login@v2
      - uses: docker/setup-buildx-action@v3
      - id: meta
        uses: docker/metadata-action@v5
        with:
          images: ${{ steps.login-ecr.outputs.registry }}/${{ vars.ECR_REPO }}
          tags: |
            type=sha,format=long
            type=semver,pattern={{version}}
      - uses: docker/build-push-action@v6
        with:
          context: .
          load: true
          tags: app:ci-scan
          cache-from: type=gha
          cache-to: type=gha,mode=max
      - uses: aquasecurity/trivy-action@0.28.0
        with:
          image-ref: app:ci-scan
          severity: HIGH,CRITICAL
          exit-code: "1"
      - uses: docker/build-push-action@v6
        with:
          context: .
          push: true
          tags: ${{ steps.meta.outputs.tags }}
          cache-from: type=gha
```

## Verification

- Verify `trivy` gates the push step and fails on `HIGH`/`CRITICAL` CVEs.
- Verify pushed images carry immutable commit SHA tags in the registry.
- Report failed or skipped checks.
