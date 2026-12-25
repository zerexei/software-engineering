# Personal engineering skills

Choose the skills a project needs. Each directory under [`.agents/skills`](.agents/skills/) is a standalone import with its own guidance and references. The [workspace router](.agents/AGENTS.md) is for this repository.

## Import with the skills CLI

List the published skills or select the stack from the target project. Quote wildcard selectors so your shell passes them to the CLI.

```bash
npx skills add zerexei/software-engineering --list
npx skills add zerexei/software-engineering --skill engineering-standards backend-fastapi data-systems
npx skills add zerexei/software-engineering --skill 'frontend-*'
npx skills add zerexei/software-engineering --skill infrastructure-standards 'infra-*'
```

Use a local checkout path in place of `zerexei/software-engineering` to test unpublished changes. For an existing project, review local edits and remove superseded skill IDs after checking the new imports.

| Selector | Included skills |
| --- | --- |
| `backend-*` | `backend-fastapi`, `backend-laravel` |
| `frontend-*` | `frontend-standards`, `frontend-react`, `frontend-vue` |
| `infra-*` | `infra-aws`, `infra-terraform`, `infra-kubernetes`, `infra-docker`, `infra-linux`, `infra-cicd` |
| `*-standards` | `engineering-standards`, `frontend-standards`, `infrastructure-standards` |

Select `data-systems`, `ai-engineering` and `adrelle-design-system` individually. The Adrelle skill applies only to projects using that package.

## Where guidance belongs

- Keep architecture, system design, testing, application security, observability, developer tooling and reviews in `engineering-standards`. Framework skills own the concrete implementation.
- Keep PostgreSQL, Redis, migrations, consistency and messaging in `data-systems`.
- Use `infrastructure-standards` for cross-service decisions and recovery. Pair `infra-aws` with `infra-terraform` for AWS resources authored in HCL.
- Add a reference when a topic shares an existing activation and installation boundary. Add a skill when a project would select it independently.

## Validate changes

Use Python 3.12 with PyYAML and Node 22.23.2 for parity with CI.

```bash
python3 -m pip install PyYAML==6.0.2
python3 scripts/validate_skills.py
python3 -m unittest discover -s scripts -p 'test_skills.py'
npx --yes skills@1.12.2 add . --list
```

CI also compares CLI discovery with the local collection. These checks cover structure and discovery. To evaluate agent behavior, try prompts without skill names in a fresh project.

| Prompt | Expected behavior |
| --- | --- |
| Add an orders endpoint in FastAPI | Use backend-fastapi and local schema and test conventions |
| Review an ECS service in Terraform | Check AWS resources and Terraform resource identity without applying |
| Debug a GitLab CI job | Avoid GitHub Actions-specific instructions |
| Style a Vue form without Adrelle | Use Vue and project tokens, skip Adrelle |
| Fix a typo in the changelog | Skip ai-engineering |
