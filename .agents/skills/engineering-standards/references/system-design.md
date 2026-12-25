## Design from workload constraints

1. Define the critical journey, data invariants, acceptable staleness, availability and latency targets. Mark estimates separately from measured traffic.
2. Estimate peak requests per second, payload size, read/write mix, retention and hot keys. Estimate in-flight work using average arrival rate times mean service time for a stable workload.
3. Sketch the simplest viable request and write paths. Mark the source of truth, transaction boundaries and where a caller sees success.
4. Compare one alternative against the same constraints. For a queue, specify delivery semantics, duplicate handling, backlog recovery and the user-visible pending state. For a cache, specify invalidation and behavior on a miss storm.
5. Trace a timeout after commit, a dependency outage and a rolling upgrade. Identify which operations can retry and what evidence proves recovery.

## Example

At 200 jobs per second a ten-minute pause creates 120,000 pending jobs. Processing 300 per second while arrivals continue drains the backlog at 100 per second, taking 20 minutes. Check downstream capacity before increasing worker count.

## Deliverable

Record the decision, rejected alternative, limiting resource, load test, rollout and a measurable threshold for revisiting the design.
