---
name: systemd Service Debug
description: Debug a failing systemd unit from status, journal, unit file, and runtime environment.
version: 1
author: xdevlinuxuser
tags: linux, systemd, services
---

# systemd Service Debug

Use when a systemd service fails, restarts, or refuses to start.

## Steps
1. Get the unit name and state: `systemctl status <unit> --no-pager -l`.
2. Read recent logs: `journalctl -u <unit> --since "-30 min" --no-pager`.
3. Inspect the unit: `systemctl cat <unit>`.
4. Check the exact `ExecStart` path and permissions, `User=`, `WorkingDirectory=`, `Environment=`, and `EnvironmentFile=`.
5. Run the command manually as the same user and from the same directory when safe.
6. Check dependencies: `systemctl list-dependencies <unit>`.
7. After editing a unit, run `systemctl daemon-reload` and validate with `systemd-analyze verify <unit>`.
8. Restart only after the cause is understood, then verify with status and logs.

## Rules
- Do not edit vendor unit files in place; use a drop-in under `/etc/systemd/system/<unit>.d/`.
- Do not paste secrets from environment files into the transcript.
- Report the first real error, not a later cascading one.
