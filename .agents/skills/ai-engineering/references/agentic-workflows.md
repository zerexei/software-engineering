## Guidelines

- **Work spec-first, not vibe-first**: Define requirements, acceptance criteria, constraints, and non-goals before asking an agent to write code.
- **Scope context tightly**: Feed the agent only authoritative local files, schemas, and relevant skills; verify generated code against real repo APIs rather than guessed names.
- **Keep iterations small and verifiable**: Decompose large changes into reviewable steps, each gated by linters, type checks, and tests.
- **Review AI-generated code rigorously**: Check architectural boundaries, edge cases, security, `tenant_id` scoping, error handling, and unnecessary abstractions—do not rubber-stamp green diffs.
- **Capture lessons in reusable rules**: When an agent repeats a mistake, update repo instructions, skills, or automated linter/test rules rather than repeating prompt fixes.
- Never merge unreviewed AI-generated code, disable failing tests/linters to make an agent pass, or expand task scope silently.

## Patterns

### Disciplined Agentic Development Loop

```text
1. Specify  -> Clear goal, constraints, acceptance criteria, impacted files
2. Inspect  -> Read authoritative local code and domain SKILL.md first
3. Plan     -> Minimal vertical slice with explicit verification steps
4. Execute  -> Implement changes adhering to repo standards
5. Verify   -> Run linters, type checks, and tests; inspect diff
6. Review   -> Human/peer review for correctness, security, and maintainability
```

### Brownfield Debugging & Safe Refactoring Loop

Use when fixing production bugs or changing legacy code without full test coverage.

```text
1. Reproduce -> Trigger the failure deterministically (minimal test or command)
2. Isolate   -> Trace root cause in local source/logs; do not guess or patch symptoms
3. Characterize -> Add a failing regression test (or lock current behavior before refactoring)
4. Fix       -> Apply the smallest root-cause fix; avoid unrelated rewrites
5. Verify    -> Confirm regression test + existing suite pass; check rollback safety
```

## Verification

- Verify every AI-authored PR passes static analysis, type checks, and relevant test suites.
- Ensure diffs are minimal, scoped to the task, and introduce zero hallucinated dependencies or APIs.
- Confirm high-risk changes (auth, billing, migrations, infra) receive explicit human review.
- Report failed or skipped checks.
