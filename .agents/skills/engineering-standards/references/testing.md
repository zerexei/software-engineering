## Guidelines

- Follow the testing pyramid: fast unit tests (~70%), integration tests (~20%), and lean E2E tests (~10%) covering critical user journeys.
- Enforce at least **80% line coverage** on domain/business logic in CI; reject PRs that drop coverage on changed files.
- Follow Red-Green-Refactor (TDD) for new business rules and bug fixes: write a failing regression test before changing code.
- Keep every test deterministic, isolated, and runnable in parallel (no shared mutable DB state, fixed clocks/seeds, no real external network calls).
- Test both the happy path and edge/error cases: invalid input, unauthorized access, cross-tenant access (`403`/`404`), and transient upstream failures (`503`/timeout).
- Never mock the system under test, rely on test execution order, sleep for arbitrary durations, or skip flaky tests without a tracked issue.

## Patterns

### Testing Layer Contract

| Layer | Scope | External Dependencies | Target Speed |
| :--- | :--- | :--- | :--- |
| **Unit** | Pure domain logic, services, validators, mappers | Faked / stubbed in memory | < 10ms / test |
| **Integration** | DB queries, RLS/tenant scoping, cache, HTTP contracts | Ephemeral real DB/Redis (containers) | < 500ms / test |
| **E2E** | Critical user flows (auth, checkout, core CRUD) | Full running app against seeded test env | < 30s / flow |

### Test Case Structure (AAA)

```text
# Name: <behavior> when <condition> -> <expected outcome>
# Example: reject_order_cancellation when status_is_shipped -> returns_409_conflict

Arrange:
  - Seed isolated tenant A and tenant B records
  - Configure clock/random seed and upstream stubs

Act:
  - Invoke the single unit, API endpoint, or user action under test

Assert:
  - Assert return value / HTTP status & RFC 7807 error body (if error)
  - Assert persisted state change (and no cross-tenant side effects)
  - Assert expected side effects (events, logs, outbound calls)
```

## Verification

- Verify every bug fix includes a regression test that fails without the fix.
- Verify multi-tenant endpoints have explicit cross-tenant isolation tests.
- Run unit, integration, and E2E suites in CI with domain line coverage reporting (`>= 80%`) and zero skipped-without-reason tests.
- Report failed or skipped checks.
