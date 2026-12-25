---
name: infra-terraform
description: Use for Terraform HCL, modules, provider constraints, state backends, imports, refactors and plan reviews across providers.
---

## Workflow

1. Identify the root module, backend, workspace, variable sources and target account. Inspect required versions and the provider lockfile before editing.
2. Reuse existing module boundaries. Pass provider aliases explicitly across account or region boundaries. Use stable keys for resources whose list order can change.
3. Keep remote state encrypted, access controlled and locked. Treat plans and state as sensitive even when outputs are marked sensitive.
4. Preserve resource identity during refactors. For a rename within the same module, declare the mapping and check the plan for unintended replacement.

```hcl
moved {
  from = aws_s3_bucket.uploads
  to   = aws_s3_bucket.documents
}
```

## Verification

- From the root module run `terraform fmt -check -recursive`. In a clean checkout initialize with `terraform init -backend=false` for offline-backend validation, then run `terraform validate`. Provider downloads may still require network access.
- For a live plan use the project's initialized backend and intended variables. Review adds, replacements, deletions, drift and unknown values. Explain any replacement of a stateful resource.
- Keep plan review separate from apply. Do not mutate state, force unlock or apply infrastructure as part of validation.
