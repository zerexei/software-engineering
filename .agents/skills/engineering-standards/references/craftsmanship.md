## Guidelines

### Clean Code
- **Name for intent**: Choose descriptive, pronounceable, domain-aligned names for variables, functions, and types; avoid abbreviations and generic labels (`data`, `info`, `mgr`, `handle`).
- **Keep functions small and cohesive**: Each function should do one thing at a single level of abstraction; prefer early returns/guard clauses over deep nesting.
- **Comment *why*, not *what***: Express intent in code and reserve comments for non-obvious invariants, trade-offs, or external constraints; delete dead/commented-out code.
- **Eliminate magic values**: Name constants, thresholds, status codes, and timeouts explicitly.
- **Apply the Boy Scout Rule**: Leave modified files slightly cleaner than you found them without turning bug fixes into unrelated rewrites.

### The Pragmatic Programmer
- **DRY (Don't Repeat Knowledge)**: Deduplicate *business rules and single sources of truth*, not every two lines that happen to look similar; avoid premature abstraction.
- **Orthogonality & Decoupling**: Keep modules independent so changing one component does not ripple through unrelated code.
- **Crash Early / Design by Contract**: Validate preconditions and invariants explicitly; never swallow errors silently or limp along with corrupted state.
- **Don't Program by Coincidence**: Understand *why* code works; rely on documented contracts, explicit ordering, and deterministic tests rather than accidental side effects.
- **Keep Decisions Reversible**: Hide volatile third-party SDKs, storage engines, and external APIs behind small internal interfaces.

### Clean Architecture
- **The Dependency Rule**: Source code dependencies must point **inward**—from frameworks/drivers → interface adapters → use cases → domain entities. Inner layers must never import outer layers.
- **Keep Domain Logic Pure**: Place business rules in cohesive services/use cases independent of HTTP frameworks, ORMs, CLI parsers, or UI components.
- **Follow SOLID Pragmatically**: Favor single responsibility, small role-specific interfaces, and dependency injection over god classes and rigid inheritance hierarchies.

## Patterns

### Layer Dependency Direction

```text
[ Frameworks & Drivers ]   HTTP server, DB driver, Queue SDK, External APIs
           │
           ▼  (depends on)
[ Interface Adapters ]     Controllers, Routers, Repositories, Presenters, DTOs
           │
           ▼  (depends on)
[ Application / Use Cases ] Service classes, Actions, Orchestration, Policies
           │
           ▼  (depends on)
[ Domain / Entities ]      Core business rules, invariants, value objects
```

## Verification

- Verify inner domain/use-case modules have zero imports from HTTP, ORM, or third-party transport libraries.
- Ensure functions have shallow nesting, clear names, and explicit error handling with no swallowed exceptions.
- Check PR diffs for duplicated business rules, dead code, or magic values.
- Report failed or skipped checks.
