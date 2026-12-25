## Guidelines

- Run app services under dedicated unprivileged users with Systemd sandboxing (`NoNewPrivileges=true`, `ProtectSystem=strict`, `PrivateTmp=true`).
- Configure `Restart=on-failure` with bounded `RestartSec` and load secrets via `EnvironmentFile=` (mode `0600`) or `LoadCredential=`.
- Configure `logrotate` with compression and retention limits, and cap `journald` storage (`SystemMaxUse=`) to prevent disk-full outages.
- Never embed plaintext secrets directly in `.service` unit files or run app daemons as `root`.

## Patterns

### Hardened Systemd Service Unit

```ini
[Unit]
Description=Application API Service
After=network-online.target
Wants=network-online.target

[Service]
Type=exec
User=appuser
Group=appgroup
WorkingDirectory=/var/www/app
EnvironmentFile=/etc/app/env
ExecStart=/var/www/app/.venv/bin/uvicorn app.main:app --host 127.0.0.1 --port 8000
Restart=on-failure
RestartSec=5
NoNewPrivileges=true
ProtectSystem=strict
ProtectHome=true
PrivateTmp=true
ReadWritePaths=/var/www/app/var

[Install]
WantedBy=multi-user.target
```

### Logrotate Policy

```text
/var/log/app/*.log {
    daily
    rotate 14
    compress
    delaycompress
    missingok
    notifempty
    copytruncate
}
```

## Verification

- Run `systemd-analyze verify /etc/systemd/system/app.service`.
- Run `logrotate -d /etc/logrotate.d/app` to verify syntax with zero errors.
- Report failed or skipped checks.
