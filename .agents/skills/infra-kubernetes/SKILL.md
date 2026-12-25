---
name: infra-kubernetes
description: Use for Kubernetes manifests, Helm or Kustomize changes, Deployments, Services, probes, workload identity, scaling and rollout diagnosis.
---

## Workload review

- Identify context, namespace, release owner and the source manifests. Edit the chart or overlay that owns the workload. Preserve existing selectors and match Service ports to container ports.
- Use a Deployment for replaceable replicas, a Job for finite work and a StatefulSet when stable identity or persistent volume ownership matters.
- Pin the image digest. Use a dedicated service account, disable token mounting when unused and grant only the permissions required by the workload.
- Size requests from measurements. Check scheduling headroom during rollout and verify that autoscaling has metrics and appropriate requests.

## Health and rollout

- Use startup probes for slow initialization. Readiness controls traffic. Liveness should detect local failure that a restart can fix. Keep shared dependencies out of liveness checks.
- Match termination grace to drain time. Check surge and unavailable counts against replica count, quota and spare capacity. Budget for voluntary disruptions separately.
- For a stalled rollout inspect events, scheduling, image pulls, readiness, previous logs and Service endpoints before proposing a restart.

## Verification

Render the affected overlay with `kubectl kustomize` or the chart with `helm template` and the intended values. Protect rendered secrets. When cluster access is appropriate, verify context and namespace before a server-side dry run. Report unverified admission policies and runtime behavior. Apply or roll back only within authorized deployment work.
