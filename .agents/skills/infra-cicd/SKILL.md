---
name: infra-cicd
description: Use when writing, reviewing or debugging GitHub Actions workflows for testing, container builds, scanning, OIDC or deployments.
---

## Guidelines

- Default to authoring, reviewing and validating workflows. Treat publishing and deployment examples as reference configurations. Publish artifacts or trigger deployments only when explicitly requested.
- Restrict releases to trusted events and preserve environment protections, required approvals and rollback procedures.

- Set minimal `permissions:` per workflow/job and pin third-party GitHub Actions to full commit SHAs (or verified major tags where policy allows).
- Authenticate to cloud providers via OIDC federation; never store long-lived static AWS access keys in repository secrets.
- Gate builds and deployments on passing lint, type-check, test/coverage, and security scan (`trivy`, `gitleaks`) jobs.
- Tag container images immutably (commit SHA / semver) and enable Buildx cache (`type=gha`).
- Never echo secrets to logs, disable required status checks, or deploy untested branches to production.

## Patterns

### Least-Privilege Permissions & Concurrency

```yaml
permissions:
  id-token: write
  contents: read

concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true
```

## Verification

- Run `actionlint` on all modified `.github/workflows/*.yml` files.
- Verify workflows declare minimal `permissions:` and use OIDC instead of static cloud credentials.
- Confirm deploy jobs depend on passing test and security scan jobs.
- Report failed or skipped checks.

## References

- [testing-and-builds.md](references/testing-and-builds.md) — Read when configuring CI lint, matrix test, coverage, or Docker Buildx build/scan/push jobs.
- [secrets-and-oidc.md](references/secrets-and-oidc.md) — Read when configuring GitHub Environments, OIDC federation, or dynamic Secrets Manager retrieval.
- [deployments.md](references/deployments.md) — Read when wiring staging/production deployment workflows, approvals, and zero-downtime rollouts.
