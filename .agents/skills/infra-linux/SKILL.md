---
name: infra-linux
description: Guides Linux server administration, Systemd service units, security hardening (UFW, SSH, fail2ban, permissions), defensive Bash scripting, and logrotate/journald management. Use when administering Linux hosts or writing operational shell scripts.
---

## Guidelines

- Default to inspection, configuration drafting and validation. Apply live changes only when explicitly requested. Save the current configuration and identify rollback steps first.
- Before changing SSH or firewall rules, verify administrative access and a recovery path. Limit ownership and mode changes to the intended paths.

- Write defensive Bash scripts starting with `set -euo pipefail`, quote all variable expansions (`"$var"`), and avoid passing secrets on command lines or default weak passwords.
- Run services under dedicated non-root system users with Systemd hardening (`NoNewPrivileges=true`, `ProtectSystem=strict`, `PrivateTmp=true`).
- Enforce SSH key-only auth (`PasswordAuthentication no`, `PermitRootLogin no`) and default-deny UFW rules exposing only required ports.
- Use restrictive modes appropriate to each path and rotate logs via `logrotate` with capped `journald` disk usage.
- Never run unverified scripts with `sudo`, use `chmod -R 777`, or leave plaintext secrets in unit files or crontabs.

## Patterns

### Defensive Bash Script Header

```bash
#!/usr/bin/env bash
set -euo pipefail
IFS=$'\n\t'
```

## Verification

- Run `shellcheck` on all `.sh` scripts and `systemd-analyze verify` on modified unit files.
- Verify SSH disables password/root login and `ufw status` allows only required ports.
- Report failed or skipped checks.

## References

- [services-and-logging.md](references/services-and-logging.md) — Read when configuring Systemd units, restart policies, `logrotate`, or `journald` retention.
- [hardening-and-storage.md](references/hardening-and-storage.md) — Read when hardening SSH, UFW, fail2ban, file ownership/permissions, or disk usage.
- [shell-scripting.md](references/shell-scripting.md) — Read when writing or auditing Bash automation scripts, backups, or cron jobs.
