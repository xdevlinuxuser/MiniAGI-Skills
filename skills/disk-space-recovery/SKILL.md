---
name: Disk Space Recovery
description: Find what is consuming disk space and reclaim it safely with explicit approval for deletions.
version: 1
author: xdevlinuxuser
tags: linux, disk, cleanup
---

# Disk Space Recovery

Use when `df` reports a full or nearly full filesystem.

## Steps
1. Record the baseline: `df -hT` and the exact filesystem that is full.
2. Find large directories without crossing filesystems: `du -x -h --max-depth=2 <mount> 2>/dev/null | sort -h | tail -30`.
3. Find large files: `find <mount> -xdev -type f -size +500M -printf '%s %p\n' 2>/dev/null | sort -n | tail -20`.
4. Check deleted-but-open files: `lsof +L1 2>/dev/null | head -30`.
5. Inspect package caches and old logs before deleting anything.
6. Propose a ranked list of safe candidates with sizes and consequences.
7. Ask for explicit confirmation before deleting user data, snapshots, databases, or logs still being written.
8. For systemd journals, prefer bounded vacuuming such as `journalctl --vacuum-size=500M` over deleting files.
9. Re-run `df -hT` and report the reclaimed amount.

## Rules
- Never run `rm -rf` on a guessed path.
- Never delete the active database, VM image, or backup target just to free space.
- Prefer moving data to another disk over destructive deletion when possible.
