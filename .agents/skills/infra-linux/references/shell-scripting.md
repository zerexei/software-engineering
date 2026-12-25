## Guidelines

- Start every Bash script with `set -euo pipefail`, quote all variable expansions (`"$var"`), and use `mktemp` + `trap` cleanup for temporary files.
- Authenticate database backups via `.pgpass` (`PGPASSFILE` mode `0600`) rather than `PGPASSWORD=...` environment variables or weak fallback defaults (`:-postgres`).
- Design operational scripts to be idempotent and redirect cron `stdout`/`stderr` to a rotated log file or `logger`.
- Never leave unquoted variables, silent cron failures, or hardcoded fallback credentials in scripts.

## Patterns

### Safe Idempotent PostgreSQL Backup Script

```bash
#!/usr/bin/env bash
set -euo pipefail
IFS=$'\n\t'

BACKUP_DIR="/var/backups/postgres"
TIMESTAMP="$(date -u +%Y%m%dT%H%M%SZ)"
BACKUP_FILE="${BACKUP_DIR}/db_backup_${TIMESTAMP}.sql.gz"
TMP_FILE="${BACKUP_FILE}.tmp"

trap 'rm -f "${TMP_FILE}"' EXIT

mkdir -p "${BACKUP_DIR}"
# Uses ~/.pgpass or PGPASSFILE (chmod 0600) — no inline password
pg_dump --no-password -h "${DB_HOST}" -U "${DB_USER}" -d "${DB_NAME}" | gzip > "${TMP_FILE}"
mv "${TMP_FILE}" "${BACKUP_FILE}"

find "${BACKUP_DIR}" -type f -name "*.sql.gz" -mtime +7 -delete
```

## Verification

- Run `shellcheck <script>.sh` verifying zero warnings or errors.
- Test backup script writes atomically via temp file + `mv` and cleans up on failure.
- Confirm `.pgpass` / credential files have mode `0600`.
- Report failed or skipped checks.
