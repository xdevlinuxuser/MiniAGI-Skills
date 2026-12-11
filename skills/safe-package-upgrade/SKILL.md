---
name: Safe Package Upgrade
description: Upgrade system packages with a snapshot of state, dry runs, and rollback awareness.
version: 1
author: xdevlinuxuser
tags: linux, packages, maintenance
---

# Safe Package Upgrade

Use when the user asks to update a Linux system or install a package.

## Steps
1. Detect the distribution and package manager from `/etc/os-release`.
2. Read the configured repositories. Refuse to add an untrusted repository without explicit approval.
3. Snapshot the current package list or transaction state when the package manager supports it.
4. Run the package manager's dry-run or check mode first.
5. Upgrade with the distribution's normal command, never by mixing incompatible package managers.
6. Check whether a reboot or service restart is required.
7. Verify the reboot-required flag, failed services, and the versions of critical packages.
8. Report what changed and what still needs attention.

## Rules
- Do not use `--force`, `--nodeps`, or `--allow-unauthenticated` unless the user explicitly accepts the risk.
- Do not remove packages to resolve a conflict without explaining the dependency impact.
- Keep a log of the exact command and result.
