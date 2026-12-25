## Guidelines

- Isolate staging and production credentials using GitHub Environments with required reviewers on production.
- Use OIDC federation (`id-token: write`) to assume scoped cloud IAM roles for short-lived credentials.
- Fetch runtime secrets dynamically from AWS Secrets Manager (or Vault) rather than duplicating them across CI configs.
- Mask any dynamically derived secret values with `::add-mask::` and never interpolate untrusted PR inputs directly into shell `run:` blocks (script injection risk).
- Never commit `.env.production`, print secrets in logs, or share production secrets with pull request workflows from forks.

## Patterns

### OIDC + Secrets Manager Retrieval

```yaml
steps:
  - name: Configure AWS Credentials (OIDC)
    uses: aws-actions/configure-aws-credentials@v4
    with:
      role-to-assume: ${{ vars.AWS_DEPLOY_ROLE_ARN }}
      aws-region: ${{ vars.AWS_REGION }}

  - name: Fetch Secrets from AWS Secrets Manager
    uses: aws-actions/aws-secretsmanager-get-secrets@v2
    with:
      secret-ids: |
        PROD_DB_SECRET, saas/production/database
      parse-json-secrets: true

  - name: Mask Secret Output
    env:
      SECRET_VAL: ${{ env.PROD_DB_SECRET_PASSWORD }}
    run: |
      echo "::add-mask::${SECRET_VAL}"
```

## Verification

- Verify CI logs show `***` for masked values and contain zero plaintext credentials.
- Confirm fork PR workflows cannot access production secrets or OIDC deploy roles.
- Report failed or skipped checks.
