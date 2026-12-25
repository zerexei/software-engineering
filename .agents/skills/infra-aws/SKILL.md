---
name: infra-aws
description: Use for AWS service configuration and reviews involving ECS, EC2, Lambda, RDS, CloudFront, S3, VPC or IAM, including AWS resources defined in Terraform.
---

## Guidelines

- Identify the AWS account, region and workload role. Prefer Terraform for provisioning and follow existing resource ownership.
- Use immutable image tags (commit SHA or semver) in ECS/Lambda deployments; never deploy `:latest` in production.
- Enforce least-privilege IAM roles and policies (exact actions and resource ARNs); use OIDC or service roles instead of static access keys.
- Require IMDSv2 on EC2, encryption at rest (KMS) and in transit (TLS) on data stores, and private subnets for compute and databases.
- Keep S3 buckets private behind CloudFront Origin Access Control (OAC); enable RDS Multi-AZ, automated backups, `max_allocated_storage`, and deletion protection.

## Patterns

### Least-Privilege Terraform S3 Public Access Block

```hcl
resource "aws_s3_bucket_public_access_block" "app" {
  bucket                  = aws_s3_bucket.app.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}
```

## Verification

- Check the proposed resource changes against the intended account, region, network boundaries and availability requirements.
- Verify no security group exposes database/cache ports (`5432`, `3306`, `6379`) to `0.0.0.0/0`.
- Ensure IAM policies contain no unjustified wildcard (`*`) actions or resources.
- Report failed or skipped checks.

## References

- [compute.md](references/compute.md) — Read when deploying ECS Fargate services, EC2 launch templates (IMDSv2/SSM), or Lambda functions.
- [data-and-storage.md](references/data-and-storage.md) — Read when configuring RDS Multi-AZ databases or private S3 buckets with CloudFront OAC.
- [networking-and-iam.md](references/networking-and-iam.md) — Read when designing VPC subnets, NAT gateways, security groups, or least-privilege IAM roles.
