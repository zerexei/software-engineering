## Guidelines

- **Define narrow, typed tool contracts**: Give each tool a single clear purpose, explicit JSON schema, safe defaults, and concise descriptions so models select tools reliably.
- **Enforce hard execution budgets**: Bound `max_steps`, wall-clock timeout, token budget, and per-tool rate limits on every agent run to prevent infinite loops.
- **Separate memory scopes**: Keep short-term working context (current task) distinct from durable user/project memory and read-only knowledge retrieval.
- **Design for partial failure**: Return structured, actionable error messages from tools so the agent can recover or escalate cleanly instead of crashing.
- **Require human-in-the-loop (HITL)** for destructive, financial, external-communication, or privilege-escalating actions.
- Never grant agents unrestricted shell/DB/network access when scoped, read-only, or sandboxed tools suffice.

## Patterns

### Safe Agent Loop

```text
state = init(goal, max_steps=10, max_tokens=..., timeout=...)
while not done and within_budget(state):
  action = model.next_action(state.context, allowed_tools)
  validate_schema(action)
  if action.requires_approval:
    pause_for_human_approval(action)
  result = execute_sandboxed(action)  # structured ok/error result
  state.record(action, result)
if not done:
  escalate_with_summary(state)
```

## Verification

- Verify the agent terminates cleanly when hitting `max_steps`, timeout, or repeated tool errors.
- Ensure tool arguments are validated server-side and scoped to the caller's permissions and `tenant_id`.
- Confirm irreversible actions pause for explicit approval.
- Report failed or skipped checks.
