---
name: Linux Incident Triage
description: Diagnose a Linux incident in order: symptoms, evidence, recent changes, then mitigation.
version: 1
author: xdevlinuxuser
tags: linux, incident, systemd, logs
---

# Linux Incident Triage

Use when a Linux host is slow, unreachable, or a service is failing.

## Steps
1. Define the symptom and start time. Ask the user what changed if that is unknown.
2. Check uptime, load, memory, and disk first: `uptime`, `free -h`, `df -h`.
3. Check kernel evidence: `dmesg --level=err,warn -T | tail -80`.
4. Check the failing unit: `systemctl status <unit> --no-pager` and `journalctl -u <unit> --since "<time>" --no-pager`.
5. Check processes: `ps -eo pid,ppid,stat,%cpu,%mem,etime,cmd --sort=-%cpu | head -20`.
6. Check network only after local resource exhaustion is ruled out.
7. Identify recent package, config, or deploy changes with package-manager history and file mtimes.
8. Apply the least destructive mitigation. Ask before rebooting, deleting data, or restarting a production service.
9. Verify recovery with the same checks used to establish the symptom.

## Rules
- Preserve evidence before cleanup.
- Do not restart blindly; a restart destroys the state needed to find the cause.
- Report uncertainty explicitly.
