# Developer tooling

## Choose the entry point

- Prefer a root GNU Makefile when a project combines services or languages. Keep an established runner such as Just, Task or npm when it already covers the workflow.
- Put short commands and task dependencies in Make. Move branching, loops, cleanup and environment preparation into Bash scripts under `scripts/`. Use Python for structured data, complex state or logic that needs unit tests.
- Delegate to existing package scripts and pinned tools. For example, use `npm --prefix frontend run lint` or `uv run pytest` in the appropriate working directory. Avoid duplicating their flags in CI.
- Document prerequisites and working directories. Use literal tabs for Make recipes and preserve them in editor settings. Each recipe line normally runs in a separate shell, so use `cd backend && uv run pytest` when a directory change must persist.

## Example Makefile

This example assumes a Compose file at `infra/docker-compose.yml` and a running Python service named `backend` with Ruff and pytest installed. Adapt service names and checks to the project. The default target lists commands without changing the environment.

```makefile
.DEFAULT_GOAL := help
COMPOSE := docker compose -f infra/docker-compose.yml

.PHONY: help setup up down logs ps lint test check

help: ## List commands
	@awk -F ':.*## ' '/^[a-zA-Z0-9_-]+:.*## / {printf "  %-12s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

setup: ## Prepare local configuration and build images
	bash scripts/setup.sh
	$(COMPOSE) build

up: ## Start services and wait for readiness
	$(COMPOSE) up -d --wait

down: ## Stop services and retain named volumes
	$(COMPOSE) down

logs: ## Follow service logs
	$(COMPOSE) logs -f

ps: ## Show service status
	$(COMPOSE) ps

lint: ## Run static checks
	$(COMPOSE) exec -T backend ruff check .

test: ## Run backend tests
	$(COMPOSE) exec -T backend pytest

check: lint test ## Run all quality checks
```

## Example scripts/setup.sh

Run from the repository root. Track a sanitized `.env.example`, ignore `.env` in Git and configure Compose to read the intended file. A second run should preserve local values.

```bash
#!/usr/bin/env bash
set -euo pipefail

if [[ ! -e .env && ! -L .env ]]; then
    umask 077
    cp .env.example .env
fi
```

## Local and CI workflow

- Run `make setup`, `make up`, then `make check`. In CI use isolated test configuration and run `make down` in a cleanup step even after failure. Provide health checks for dependencies that need more than a running process to become ready.
- Keep `check` read-only with respect to source files. Expose formatting fixes through a separate `format` target. Keep migrations, deployments and volume removal out of default targets. Require an explicit environment and confirmation for destructive operations.
- Verify `make help` and inspect `make -n check`. Run `bash -n` and ShellCheck on scripts. In an isolated project, run setup twice, confirm existing settings survive and verify a failed test makes `make check` exit nonzero.
