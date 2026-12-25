## Guidelines

- Branch from `main` using short-lived branches: `feat/<issue-desc>`, `fix/<bug-desc>`, `refactor/<desc>`, `docs/<desc>`, `chore/<desc>`.
- Delete branches after merge and keep `main` protected (PR required, green CI required, linear history via squash-and-merge).
- Follow Conventional Commits 1.0.0: `<type>(<scope>): <imperative lowercase summary>` with no trailing period (≤ 72 chars on the subject line).
- Use allowed commit types only: `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, `chore`, `revert`; mark breaking changes with `!` or a `BREAKING CHANGE:` footer.
- Keep PRs small and single-purpose (target ≤ 400 changed lines excluding generated files/lockfiles) and link the issue (`Closes #123`).
- Review PRs for correctness, `tenant_id` isolation, input validation, error handling, observability, security, and test coverage—not style nitpicks handled by formatters.
- Never push directly to `main`, force-push shared branches, bypass CI hooks (`--no-verify`), or merge without approval.

## Patterns

### Conventional Commit Format

```text
fix(billing)!: enforce idempotency key on webhook invoice creation

- Require Idempotency-Key header inside database transaction
- Return 409 Problem Details on conflicting payload replay
- Add integration test for duplicate webhook delivery

BREAKING CHANGE: webhook callers must supply Idempotency-Key header
Closes #218
```

### Pull Request Description Template

```markdown
## Summary
- <What changed and why (1-3 bullets)>

## Risk & Migration
- <DB migrations, env vars, feature flags, or "None">

## Verification
- <Commands run and results>
- <Screenshots/recordings for UI changes>

## Checklist
- [ ] Scoped to one concern; no unrelated edits
- [ ] Multi-tenant queries scoped by `tenant_id`
- [ ] Errors follow RFC 7807 (no silent catches or leaked internals)
- [ ] Security headers, authz, and secret hygiene preserved
- [ ] Tests added/updated and passing
```

## Verification

- Verify commit messages pass `commitlint` from `origin/main` to `HEAD`.
- Ensure branch protection blocks direct pushes and merges with failing CI.
- Run repository linters, type checks, and relevant test suites before requesting review.
- Report failed or skipped checks.
