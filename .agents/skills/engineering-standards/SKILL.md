---
name: engineering-standards
description: Use for system design, application boundaries, API contracts, multi-tenancy, application security, observability, testing strategy, reliability, Git conventions, code reviews, Makefiles and shared developer commands for local development and CI.
---

## Guidelines

Read only the references relevant to the change. Follow pinned project versions and preserve established interfaces.

- Prefer small reviewable changes, short-lived branches and Conventional Commits.
- Authorize tenant access before scoping data, caches and jobs to that tenant.
- Bound external calls with timeouts. Retry only transient failures when repeating the operation is safe.
- Include tenant metadata in structured logs only for tenant-scoped operations. Exclude secrets and personal data.
- Test behavior at the affected boundary. Use 80% line coverage on domain logic as the default CI target.

## Verification

Run the affected tests, static analysis and repository checks. Report skipped checks and remaining risks. For design reviews, document assumptions and trade-offs.

## References

- [craftsmanship.md](references/craftsmanship.md) — Read when designing modules, writing/refactoring code, or reviewing Clean Code, Pragmatic Programmer, and Clean Architecture principles.
- [architecture.md](references/architecture.md) — Read when implementing multi-tenancy or service/domain boundaries.
- [system-design.md](references/system-design.md) — Read when estimating capacity, comparing topologies or evaluating distributed failure modes.
- [api-design.md](references/api-design.md) — Read when designing or modifying HTTP APIs, pagination, idempotency, versioning, or async job contracts.
- [resilience.md](references/resilience.md) — Read when configuring timeouts, retries, circuit breakers, bulkheads, backpressure, or graceful degradation.
- [security.md](references/security.md) — Read when writing security-sensitive code, validating input, handling authz/secrets, or configuring HTTP security boundaries.
- [observability.md](references/observability.md) — Read when adding structured logging, OpenTelemetry tracing, or metrics and alerts.
- [testing.md](references/testing.md) — Read when writing unit, integration, or Playwright E2E tests or following TDD.
- [git-and-reviews.md](references/git-and-reviews.md) — Read when naming branches, writing commits, opening PRs, or reviewing code.
- [developer-tooling.md](references/developer-tooling.md) — Read when defining Make targets, setup scripts or shared local and CI commands.
