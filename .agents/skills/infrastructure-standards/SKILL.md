---
name: infrastructure-standards
description: Use when designing infrastructure across services or reviewing environment isolation, networking, delivery, recovery objectives and operational ownership. For a single tool configuration use its implementation guidance.
---

## Design review

1. Map the request path from ingress to compute, data stores and outbound dependencies. Label public endpoints, private routes, identities and trust boundaries.
2. Separate production from development across credentials, state and data. Record which repository and deployment process owns each resource.
3. Start with the smallest topology that meets the availability target. Identify shared failure domains, capacity limits and the cost of redundancy, storage and network transfer.
4. Define how the same immutable artifact advances through environments. Keep runtime configuration separate and retrieve secrets through workload identity.
5. Specify the readiness signal, rollout stages, abort threshold and last compatible version. Account for migrations before promising rollback.

## Recovery

- Agree on maximum data loss (RPO) and restoration time (RTO). Include dependencies such as encryption keys, DNS and queues.
- Restore a backup into an isolated environment. Verify data invariants, replay safety and application reads before recording the measured recovery time.
- For a failed rollout, stop promotion, preserve diagnostics and choose rollback or forward repair based on schema compatibility.

## Verification

Deliver a dependency map, the main failure scenario, monitoring signals and a recovery procedure with an owner. Distinguish tested recovery from an estimate.
