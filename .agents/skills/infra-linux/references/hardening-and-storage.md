## Guidelines

- Disable SSH password login (`PasswordAuthentication no`) and root login (`PermitRootLogin no`); limit auth attempts and disable X11 forwarding.
- Configure UFW default-deny incoming (`ufw default deny incoming`) and open only explicitly required ports (`22`, `80`, `443`).
- Enable `fail2ban` for SSH brute-force protection.
- Enforce least-privilege ownership (`service_user:service_group`) with `750` on directories and `640` on files; monitor disk usage via `df -hT` and `du -sh`.
- Never execute `chmod -R 777`, leave app files owned by `root`, or disable the host firewall in production.

## Patterns

### SSH & UFW Hardening Baseline

```bash
# /etc/ssh/sshd_config.d/99-hardening.conf
PermitRootLogin no
PasswordAuthentication no
PubkeyAuthentication yes
MaxAuthTries 3
X11Forwarding no

# Firewall
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw allow 22/tcp comment 'SSH'
sudo ufw allow 80/tcp comment 'HTTP'
sudo ufw allow 443/tcp comment 'HTTPS'
sudo ufw --force enable
```

### Secure Ownership & Permissions

```bash
sudo chown -R appuser:appgroup /var/www/app
find /var/www/app -type d -exec chmod 750 {} +
find /var/www/app -type f -exec chmod 640 {} +
df -hT /var
```

## Verification

- Verify `sshd -T` reports `permitrootlogin no` and `passwordauthentication no`.
- Verify `ufw status verbose` shows default-deny incoming and only required ports open.
- Verify `ls -ld /var/www/app` outputs `drwxr-x--- appuser appgroup`.
- Report failed or skipped checks.
