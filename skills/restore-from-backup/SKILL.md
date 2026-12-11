---
name: Restore From Backup
description: Restore a backup into a temporary location first, verify it, then swap safely.
version: 1
author: xdevlinuxuser
tags: backup, restore, verification
---

# Restore From Backup

Use when data must be recovered from a backup.

## Steps
1. Identify the exact backup, its timestamp, and the source it came from.
2. Never restore directly over live data as the first action.
3. Restore into a temporary directory on the same filesystem as the target.
4. Verify file counts, sizes, and checksums against the manifest.
5. Spot-check the files or database the user cares about.
6. Show the planned replacement paths and ask for confirmation before swapping.
7. Move the current live data aside, install the restored copy, then verify again.
8. Keep the old copy until the user confirms the restore is correct.

## Rules
- Do not restore an older database over a newer one without checking schema and downtime implications.
- Do not claim success from an exit code alone; read the restored data.
