---
name: Cron To systemd Timer
description: Convert a cron schedule into a systemd service and timer with logs and verification.
version: 1
author: xdevlinuxuser
tags: linux, systemd, scheduling
---

# Cron To systemd Timer

Use when replacing cron with a systemd timer.

## Steps
1. Capture the existing schedule, command, user, environment, and working directory.
2. Create `/etc/systemd/system/<name>.service` with an absolute `ExecStart`, the correct `User=`, and any required environment.
3. Create `/etc/systemd/system/<name>.timer` with `OnCalendar=` (or `OnUnitActiveSec=`), `Persistent=true`, and the matching unit.
4. Run `systemd-analyze calendar '<expression>'` to confirm the schedule means what the user expects.
5. Run `systemctl daemon-reload`, then `systemctl enable --now <name>.timer`.
6. Verify with `systemctl list-timers --all` and `journalctl -u <name>.service`.
7. Trigger one manual run with `systemctl start <name>.service` and inspect the result.
8. Remove the old cron entry only after the timer has run successfully.

## Rules
- Do not guess time zones; state them explicitly.
- Keep environment files private and out of logs.
