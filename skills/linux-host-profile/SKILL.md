---
name: Linux Host Profile
description: Build an honest snapshot of a Linux machine: OS, hardware, storage, services, network, and tools.
version: 1
author: xdevlinuxuser
tags: linux, diagnostics, inventory
---

# Linux Host Profile

Use when the user asks what machine this is or whether a workload will fit.

## Steps
1. Collect identity: `uname -a`, `cat /etc/os-release`, `hostnamectl` if available.
2. Collect compute: `nproc`, `lscpu | head -30`, `free -h`.
3. Collect storage: `lsblk -f`, `df -hT`, and `findmnt -no SOURCE,TARGET,FSTYPE,OPTIONS /`.
4. Collect network: `ip -brief addr`, `ip route`, and the default DNS resolver.
5. Collect service state: `systemctl --failed --no-pager` and `systemctl list-units --type=service --state=running --no-pager | head -30`.
6. Check tooling that matters: `command -v git curl jq rg python3 cargo node docker`.
7. Report only facts you actually collected. Mark missing commands as unavailable.
8. Save durable facts with `remember` if they will matter in future sessions; do not store secrets.

## Output
- OS and kernel
- CPU, memory, swap
- Disks and free space
- Network addresses and default route
- Failed services
- Notable tool versions
