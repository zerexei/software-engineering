## Guidelines

- **VPC Subnet Tiers**: Separate Public (ALB), Private App (ECS/EC2), and Isolated Database subnets across at least 2 AZs; use Multi-AZ NAT Gateways (`single_nat_gateway = false`) in production.
- **Security Groups**: Allow inbound 80/443 only on the ALB; restrict app target groups to the ALB security group, and DB security groups to the app security group only.
- **IAM Least Privilege**: Specify exact actions and exact resource ARNs; use service roles and OIDC federation rather than static IAM access keys.
- Never place databases in public subnets, grant `Action: "*"` / `Resource: "*"` in app roles, or commit AWS access keys.

## Patterns

### Three-Tier VPC (Terraform Module)

```hcl
module "vpc" {
  source  = "terraform-aws-modules/vpc/aws"
  version = "~> 5.0"

  name                 = "app-vpc-prod"
  cidr                 = "10.0.0.0/16"
  azs                  = ["us-east-1a", "us-east-1b"]
  public_subnets       = ["10.0.1.0/24", "10.0.2.0/24"]
  private_subnets      = ["10.0.10.0/24", "10.0.20.0/24"]
  database_subnets     = ["10.0.100.0/24", "10.0.200.0/24"]
  enable_nat_gateway   = true
  single_nat_gateway   = false
  enable_dns_hostnames = true
}
```

### Scoped IAM Policy Document

```hcl
data "aws_iam_policy_document" "s3_read_only" {
  statement {
    effect    = "Allow"
    actions   = ["s3:GetObject", "s3:ListBucket"]
    resources = [aws_s3_bucket.assets.arn, "${aws_s3_bucket.assets.arn}/*"]
  }
}
```

## Verification

- Verify DB subnets have no route to an Internet Gateway.
- Verify IAM policies pass Access Analyzer / policy checks with no unjustified wildcards.
- Report failed or skipped checks.
