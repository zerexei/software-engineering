## Guidelines

- **Validate at every trust boundary**: Treat all external input (HTTP bodies, query params, headers, webhooks, queue payloads, env vars, DB values from third parties) as untrusted; validate type, length, format, and range before passing to domain logic.
- **Fail closed by default**: Deny access on missing, expired, or ambiguous authentication/authorization state; return `401`/`403` (or `404` to avoid resource enumeration on cross-tenant lookups).
- **Enforce least privilege**: Scope API tokens, DB users, service accounts, and RBAC roles to the minimum permissions required for the operation.
- **Never concatenate untrusted input into interpreters**: Use parameterized queries/ORM bindings for SQL, safe APIs for shell commands (no shell string interpolation), and context-appropriate escaping for HTML/templates.
- **Keep secrets out of code and logs**: Load credentials from a secrets manager or runtime environment; mask or omit tokens, passwords, keys, and PII from logs, error responses, and exception trackers.
- **Protect transport and browser boundaries**: Enable TLS everywhere, use secure/HTTP-only cookies for sessions, set strict CORS allow-lists (never `*` with credentials), and apply standard security headers (`HSTS`, `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `CSP`).
- **Maintain dependency hygiene**: Pin lockfiles, scan dependencies and container images for CVEs in CI, and remediate `HIGH`/`CRITICAL` findings promptly.

## Patterns

### Secure Coding Checklist (PR & Implementation)

```markdown
- [ ] All external inputs validated against explicit schemas at the boundary
- [ ] Authorization checked server-side on every mutation and resource read (including `tenant_id`)
- [ ] Queries use parameterized bindings; no raw string interpolation for SQL/shell/HTML
- [ ] Passwords hashed with a modern KDF (Argon2id / bcrypt); tokens generated with CSPRNG
- [ ] No hardcoded secrets, API keys, or sensitive values in source, tests, or logs
- [ ] Errors fail closed without leaking stack traces, SQL errors, or internal paths
- [ ] Security headers and strict CORS configured at the HTTP boundary / reverse proxy
```

## Verification

- Verify unauthorized and cross-tenant requests return `401`/`403`/`404` and leak no data.
- Ensure secret scanning (`gitleaks detect`) and dependency/SAST scans pass in CI with zero unaddressed critical issues.
- Verify HTTP boundary responses include `Strict-Transport-Security`, `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, and `Content-Security-Policy`.
- Report failed or skipped checks.
