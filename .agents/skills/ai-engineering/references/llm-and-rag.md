## Guidelines

- **Right-size the model**: Use fast, lower-cost models for classification/extraction/routing and stronger reasoning models only where evals show a quality gap.
- **Keep prompts versioned and modular**: Store system prompts and templates in source control alongside tests; separate instructions from untrusted user/document data.
- **Require structured outputs** (JSON Schema / typed contracts) for downstream code integration, with bounded retries on schema mismatch.
- **Optimize RAG end-to-end**: Chunk by semantic boundaries (preserving headings/metadata), combine dense + lexical (hybrid) retrieval, apply re-ranking when needed, and include citations/source IDs.
- **Manage latency and cost**: Track token usage, cache repeated embeddings/prefixes, set explicit timeouts, and cap max output tokens.
- Never stuff entire raw corpora into context without relevance filtering or silently fall back to ungrounded guesses when retrieval returns empty.

## Patterns

### RAG Pipeline Stages

```text
Ingest:   parse -> semantic chunk (+ metadata, tenant_id) -> embed -> index (vector + BM25)
Query:    rewrite/filter (tenant_id!) -> hybrid retrieve -> rerank -> ground prompt -> cite sources
Fallback: if confidence/score < threshold -> respond "insufficient context" (do not hallucinate)
```

## Verification

- Verify retrieval enforces `tenant_id` and ACL filtering **before** ranking and prompting.
- Ensure responses cite valid source IDs and gracefully abstain when context is missing.
- Measure recall@k, latency (`p95`), and cost per request on a representative eval set.
- Report failed or skipped checks.
