## Guidelines

- **Build golden eval datasets early**: Include happy paths, edge cases, ambiguous queries, unanswerable questions, and historical production failures.
- **Prefer deterministic checks first** (schema validity, exact match, assertions, tool-call correctness, unit tests) before using LLM-as-a-judge for subjective quality.
- **Calibrate LLM judges**: Use explicit rubrics, anchor examples, and periodic human spot-checks to mitigate position/verbosity bias.
- **Defend against prompt injection**: Isolate untrusted content (web pages, emails, PDFs, tool outputs), apply least-privilege tool permissions, and validate side effects outside the LLM.
- **Monitor production behavior**: Log model version, prompt version, latency, token cost, tool calls, and guardrail triggers (with PII scrubbed).
- Never trust an LLM to authorize its own privileged actions or ship prompt edits without running the regression suite.

## Patterns

### Layered Guardrail Stack

```text
Input Guard:  size limits, PII redaction, authz/tenant scoping
Prompt Layer: clear instruction/data delimiters, minimal tool surface
Output Guard: strict schema validation, citation check, policy/safety filter
Action Guard: server-side permission checks + HITL for high-impact mutations
```

## Verification

- Verify eval suite passes target thresholds before merging prompt/model/retrieval changes.
- Test prompt-injection cases (e.g., instructions hidden in retrieved documents) to confirm tools are not abused.
- Confirm guardrail blocks log structured metadata without exposing secrets or PII.
- Report failed or skipped checks.
