## Guidelines

- **ECS Fargate**: Use immutable image tags (commit SHA/semver), separate Task Execution Role (ECR/logs) from Task Role (app permissions), configure container `healthCheck`, set `deployment_minimum_healthy_percent = 100`, and enable target-tracking auto-scaling.
- **EC2**: Enforce IMDSv2 (`http_tokens = "required"`, `http_put_response_hop_limit = 1`), prefer Graviton ARM64 (`t4g`/`c7g`), and access instances via SSM Session Manager rather than inbound SSH on `0.0.0.0/0`.
- **Lambda**: Use synchronous `def handler(event, context)` in Python (wrap async work with `asyncio.run(...)`), initialize clients outside the handler for warm reuse, and cap `reserved_concurrent_executions` to protect downstream databases.
- Never deploy `:latest` tags in production, expose SSH (`22`) publicly, or leave `deployment_minimum_healthy_percent = 0`.

## Patterns

### ECS Fargate Task Definition & Rolling Update

```hcl
resource "aws_ecs_task_definition" "app" {
  family                   = "app-task"
  network_mode             = "awsvpc"
  requires_compatibilities = ["FARGATE"]
  cpu                      = "256"
  memory                   = "512"
  execution_role_arn       = aws_iam_role.ecs_execution.arn
  task_role_arn            = aws_iam_role.ecs_task.arn

  container_definitions = jsonencode([{
    name                   = "app"
    image                  = "${aws_ecr_repository.app.repository_url}:${var.image_tag}"
    essential              = true
    readonlyRootFilesystem = true
    portMappings           = [{ containerPort = 8000 }]
    healthCheck = {
      command     = ["CMD-SHELL", "curl -f http://localhost:8000/healthz || exit 1"]
      interval    = 15
      timeout     = 5
      retries     = 3
      startPeriod = 20
    }
    logConfiguration = {
      logDriver = "awslogs"
      options = {
        "awslogs-group"         = "/ecs/app"
        "awslogs-region"        = var.aws_region
        "awslogs-stream-prefix" = "ecs"
      }
    }
  }])
}

resource "aws_ecs_service" "app" {
  name                               = "app-prod"
  cluster                            = aws_ecs_cluster.main.id
  task_definition                    = aws_ecs_task_definition.app.arn
  desired_count                      = 2
  deployment_minimum_healthy_percent = 100
  deployment_maximum_percent         = 200
}
```

### EC2 IMDSv2 Launch Template

```hcl
resource "aws_launch_template" "ec2" {
  name_prefix   = "app-ec2-"
  image_id      = data.aws_ami.ubuntu_arm64.id
  instance_type = "t4g.medium"

  metadata_options {
    http_endpoint               = "enabled"
    http_tokens                 = "required"
    http_put_response_hop_limit = 1
  }

  monitoring { enabled = true }
}
```

### Python Lambda Handler (Warm Client Reuse)

```python
import asyncio
import httpx

http_client = httpx.AsyncClient(timeout=httpx.Timeout(5.0, connect=2.0))


def handler(event: dict, context: object) -> dict:
    return asyncio.run(_handle(event))


async def _handle(event: dict) -> dict:
    resp = await http_client.get("https://api.example.com/status")
    resp.raise_for_status()
    return {"statusCode": 200, "body": resp.text}
```

## Verification

- Verify ECS task definitions use immutable image tags, health checks, and separated roles.
- Verify EC2 instances require IMDSv2 and are accessible via `aws ssm start-session`.
- Run `terraform validate` and confirm Lambda handlers use a valid runtime signature.
- Report failed or skipped checks.
