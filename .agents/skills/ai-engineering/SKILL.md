---
name: ai-engineering
description: Use when designing or evaluating LLM applications, RAG pipelines, agent workflows, MCP tools or prompt-injection defenses.
---

## Guidelines

- Start with the simplest viable architecture (prompt → workflow → RAG → single agent → multi-agent) and add autonomy only when simpler flows fail evals.
- Ground model outputs with retrieval, structured schemas, and explicit tool contracts rather than relying on parametric memory.
- Treat all LLM outputs and retrieved/external content as **untrusted input**: validate against strict schemas and defend against prompt injection before executing side effects.
- Measure quality with versioned eval datasets and regression gates before and after changing prompts, models, or retrieval settings.
- Require human approval (or strict policy gates) for irreversible, high-cost, or privileged agent actions.
- Never deploy prompt/model changes without evals, pass secrets or raw PII into prompts unnecessarily, or let agents execute unvalidated tool calls.

## Patterns

### Architecture Escalation Ladder

```text
1. Direct Prompt      -> Single-turn classification, extraction, drafting
2. Deterministic Flow -> Fixed chain of LLM calls + code validation
3. RAG                -> Grounded answers over fresh/private knowledge
4. Single Agent       -> Iterative tool use with bounded steps & budgets
5. Multi-Agent        -> Only when specialized roles/contexts clearly beat #4 on evals
```

## Verification

- Verify prompts, tools, and retrieval changes pass automated evals with defined pass thresholds.
- Ensure structured outputs are schema-validated and bounded by step/token/timeout budgets.
- Run adversarial prompt-injection and tool-permission tests for agentic flows.
- Report failed or skipped checks.

## References

- [llm-and-rag.md](references/llm-and-rag.md) — Read when selecting models, engineering prompts, or building RAG/retrieval pipelines.
- [agent-architecture.md](references/agent-architecture.md) — Read when designing single/multi-agent loops, tool schemas, memory, or MCP integrations.
- [evals-and-guardrails.md](references/evals-and-guardrails.md) — Read when writing AI evals, regression gates, prompt-injection defenses, or human-in-the-loop approvals.
- [agentic-workflows.md](references/agentic-workflows.md) — Read when running spec-driven AI coding workflows, reviewing AI-generated code, or designing agentic CI/CD.
