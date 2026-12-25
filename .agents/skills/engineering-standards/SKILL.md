---
name: engineering-standards
description: Defines software engineering standards for Git workflows, Conventional Commits, pull requests, code reviews, multi-tenant isolation, RFC 7807 error handling, structured JSON logging, fault tolerance, and testing strategies. Use when establishing, reviewing, or enforcing repository standards, architecture patterns, observability, or testing practices.
---

## Guidelines

- Follow Conventional Commits 1.0.0 (`type(scope): imperative summary`) and SemVer 2.0.0 (`MAJOR.MINOR.PATCH`).
- Use short-lived branches (`feature/issue-desc`, `fix/bug-desc`) merged into `main` via pull request and squash-and-merge.
- Enforce `tenant_id` scoping (or PostgreSQL RLS) on every multi-tenant database query, mutation, and lookup.
- Return RFC 7807 Problem Details (`type`, `title`, `status`, `detail`, `instance`) for API error responses.
- Emit machine-parseable JSON logs containing `timestamp`, `level`, `trace_id`, `span_id`, and `tenant_id`.
- Wrap external I/O with timeouts, circuit breakers, and retries with exponential backoff and jitter.
- Maintain at least 80% test coverage across unit, integration, and Playwright E2E layers.
- Never push directly to `main`, write vague commit messages (`"wip"`, `"fix stuff"`), swallow exceptions silently, log unstructured strings, or query multi-tenant tables without `tenant_id`.

## Patterns

### Structured JSON Log Event

Emit structured JSON log lines with OpenTelemetry W3C Trace Context and tenant metadata.

```json
{
  "timestamp": "2026-08-06T08:30:00.000Z",
  "level": "INFO",
  "logger": "app.services.order_service",
  "message": "Order created successfully",
  "trace_id": "4bf92f3577b34da6a3ce929d0e0e4736",
  "span_id": "00f067aa0ba902b7",
  "tenant_id": "tenant_12345",
  "user_id": "usr_9988",
  "order_id": "ord_7711",
  "amount": 149.99
}
```

### Conventional Commit Message

Use concise lowercase summaries without a trailing period, with optional body and issue footer.

```text
feat(auth): implement OAuth2 JWT refresh token rotation strategy

- Add refreshToken service method with Redis JTI blacklisting
- Add unit test coverage for expired refresh token revocation
- Enforce HTTP-only secure cookie flags on login response

Closes #142
```

## Verification

- Verify commit messages pass `npx commitlint`.
- Ensure CI enforces at least 80% test coverage and green unit, integration, and E2E suites before merge.
- Run static analysis and security checks against changed code.
- Report failed or skipped checks.

## References

- [craftsmanship.md](references/craftsmanship.md) — Read when designing modules, writing/refactoring code, or reviewing Clean Code, Pragmatic Programmer, and Clean Architecture principles.
- [git-and-reviews.md](references/git-and-reviews.md) — Read when naming branches, writing commits, opening PRs, or reviewing code.
- [architecture.md](references/architecture.md) — Read when implementing multi-tenancy, RFC 7807 errors, or retries/timeouts.
- [security.md](references/security.md) — Read when writing security-sensitive code, validating input, handling authz/secrets, or configuring HTTP security boundaries.
- [observability.md](references/observability.md) — Read when adding structured logging, OpenTelemetry tracing, or metrics and alerts.
- [testing.md](references/testing.md) — Read when writing unit, integration, or Playwright E2E tests or following TDD.
