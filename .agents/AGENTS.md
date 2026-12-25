# Workspace Rules: `.agents/AGENTS.md`

Thin router and execution governance for AI coding agents. Detailed conventions live in `.agents/skills/`; do not duplicate them here.

## Precedence Order
1. Authoritative local source files, lockfiles, tests, and schemas in the target repo.
2. Repo-specific `AGENTS.md` or user instructions for the current task.
3. Project design system (`adrelle-design-system` when `@adrelle/design-system` is in `package.json`).
4. Domain / framework skills (`infra-terraform`, `infra-kubernetes`, `backend-fastapi`, `backend-laravel`, `frontend-react`, `frontend-vue`, `infra-docker`, `infra-aws`, `infra-cicd`, `infra-linux`).
5. Shared standards and domain guidance (`infrastructure-standards`, `engineering-standards`, `data-systems`, `ai-engineering`, `frontend-standards`).

## Skill Routing Matrix
- Architecture, system design, testing, security, observability, developer tooling & reviews: `.agents/skills/engineering-standards/`
- PostgreSQL, Redis, data modeling, transactions & pipelines: `.agents/skills/data-systems/`
- LLMs, RAG, agents, evals & agentic workflows: `.agents/skills/ai-engineering/`
- Backend Python (FastAPI): `.agents/skills/backend-fastapi/`
- Backend PHP (Laravel): `.agents/skills/backend-laravel/`
- Frontend standards & tokens: `.agents/skills/frontend-standards/`
- Design system (`@adrelle/design-system`): `.agents/skills/adrelle-design-system/`
- Frontend React: `.agents/skills/frontend-react/`
- Frontend Vue: `.agents/skills/frontend-vue/`
- Infrastructure design, deployment and recovery: `.agents/skills/infrastructure-standards/`
- Terraform modules, state & plans: `.agents/skills/infra-terraform/`
- Kubernetes workloads & services: `.agents/skills/infra-kubernetes/`
- Containers & Compose: `.agents/skills/infra-docker/`
- AWS services: `.agents/skills/infra-aws/`
- Linux & shell scripting: `.agents/skills/infra-linux/`
- CI/CD (GitHub Actions): `.agents/skills/infra-cicd/`

## Execution & Scope Discipline
- **Inspect first**: Read authoritative local files and the relevant `SKILL.md` before proposing or editing code. Never guess file paths, schemas, APIs, or dependency versions.
- **Minimal scope**: Keep diffs focused on the requested task. No drive-by refactors or unrequested dependency changes.
- **Multi-tenant repos**: Enforce `tenant_id` scoping on all queries, mutations, and lookups whenever the repo is multi-tenant.
- **Verify before completing**: Run the repo's relevant linters, type checks, and test suites; report any failed or skipped checks explicitly.

## Escalation Gates (Stop & Ask First)
- Destructive database migrations (column/table drops, irreversible backfills)
- Auth, RBAC, IAM, or security-boundary changes
- Adding new runtime dependencies or upgrading major versions
- Disabling failing tests, linters, or CI checks
- Modifying production deployment workflows, secrets, or infrastructure state
