## Guidelines

- Disable SSH password login (`PasswordAuthentication no`) and root login (`PermitRootLogin no`); limit auth attempts and disable X11 forwarding.
- Configure UFW default-deny incoming (`ufw default deny incoming`) and open only explicitly required ports for the actual services and management sources.
- Enable `fail2ban` for SSH brute-force protection.
- Enforce least-privilege ownership (`service_user:service_group`) on runtime data, preserving executable bits where needed; monitor disk usage via `df -hT` and `du -sh`.
- Never execute `chmod -R 777`, or disable the host firewall in production.

## Patterns

### SSH & UFW Hardening Baseline

Example SSH drop-in for a host with verified non-root administrator key access.
Keep the current session open and confirm console access before applying changes.

```text
PermitRootLogin no
PasswordAuthentication no
PubkeyAuthentication yes
MaxAuthTries 3
X11Forwarding no
```

Check syntax with `sshd -t` and effective settings with `sshd -T` before
reloading. Allow the actual SSH port from the management network before
enabling default-deny filtering. Test a second administrator login after
each change. If it fails, restore the previous rules or SSH configuration
from the open session or console and revalidate before reloading.

### Secure Ownership & Permissions

For example, a private runtime directory at `/var/www/app/run` can use
`appuser:appgroup` and mode `750`. Inspect the directory itself with
`ls -ld /var/www/app/run`. Leave application code and sibling paths unchanged.

## Verification

- Verify `sshd -T` reports `permitrootlogin no` and `passwordauthentication no`.
- Verify `ufw status verbose` shows default-deny incoming and only required ports open.
- Verify `ls -ld /var/www/app/run` for this example shows `drwxr-x--- appuser appgroup`.
- Report failed or skipped checks.
