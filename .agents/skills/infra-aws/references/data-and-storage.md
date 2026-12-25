## Guidelines

- **RDS**: Place instances in isolated private DB subnets (`publicly_accessible = false`), enable `storage_encrypted = true`, `multi_az = true`, `deletion_protection = true`, `max_allocated_storage` auto-scaling, and automated backup retention (`>= 14` days) in production.
- **S3 + CloudFront**: Block all 4 public access flags, enforce SSE-KMS/SSE-S3 encryption, restrict reads to CloudFront via Origin Access Control (OAC), and set explicit CORS allow-lists (never `*` for authenticated uploads).
- Never expose database instances publicly, omit `max_allocated_storage`, or attach `Principal: "*"` policies to S3 buckets.

## Patterns

### Production RDS Instance

```hcl
resource "aws_db_instance" "postgres" {
  identifier                = "app-postgres-prod"
  engine                    = "postgres"
  engine_version            = var.postgres_version
  instance_class            = "db.r6g.large"
  allocated_storage         = 50
  max_allocated_storage     = 500
  storage_encrypted         = true
  multi_az                  = true
  publicly_accessible       = false
  db_subnet_group_name      = aws_db_subnet_group.rds.name
  backup_retention_period   = 14
  deletion_protection       = true
  skip_final_snapshot       = false
  final_snapshot_identifier = "app-postgres-prod-final-snap"
}
```

### Private S3 Bucket with CloudFront OAC

```hcl
resource "aws_s3_bucket_public_access_block" "assets" {
  bucket                  = aws_s3_bucket.assets.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

resource "aws_cloudfront_origin_access_control" "oac" {
  name                              = "s3-oac"
  origin_access_control_origin_type = "s3"
  signing_behavior                  = "always"
  signing_protocol                  = "sigv4"
}
```

## Verification

- Run `aws rds describe-db-instances` and assert `PubliclyAccessible: false` and `MultiAZ: true`.
- Run `aws s3api get-public-access-block --bucket <name>` and confirm all 4 flags are `true`.
- Report failed or skipped checks.
