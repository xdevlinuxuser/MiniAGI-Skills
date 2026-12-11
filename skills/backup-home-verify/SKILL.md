---
name: Backup Home And Verify
description: Create a home-directory backup, record a manifest, and verify it can be read back.
version: 1
author: xdevlinuxuser
tags: backup, rsync, verification
---

# Backup Home And Verify

Use when asked to back up a user's files.

## Steps
1. Confirm the source, destination, and whether hidden files should be included.
2. Check free space on the destination before starting.
3. Use an incremental copy such as `rsync -aHAX --info=progress2 --exclude-from=<file> <src>/ <dest>/`.
4. Prefer a timestamped destination directory so the previous backup is never overwritten.
5. Write a manifest of the copied files and a SHA-256 checksum for the most important files.
6. Verify by reading a sample back and comparing checksums.
7. Report the source, destination, file count, total size, duration, and any skipped paths.
8. Never delete the old backup until the new one has been verified.

## Rules
- Do not follow symlinks blindly across the filesystem; use `-x` when a single filesystem is intended.
- Do not back up secrets, browser profiles, or private keys unless the user explicitly asked and the destination is protected.
