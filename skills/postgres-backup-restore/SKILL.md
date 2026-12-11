---
name: Postgres Backup And Restore
description: Back up and restore PostgreSQL with custom-format dumps and verification.
version: 1
author: xdevlinuxuser
tags: postgres, database, backup
---

# Postgres Backup And Restore

Use when backing up or restoring a PostgreSQL database.

## Steps
1. Identify the database, host, port, user, and whether downtime is acceptable.
2. Keep credentials in environment variables or a protected file; never put them in the command line history.
3. Take a custom-format dump: `pg_dump -Fc -d <db> -f <file>.dump`.
4. Record the dump size, timestamp, and PostgreSQL server version.
5. List the dump contents with `pg_restore -l <file>.dump | head`.
6. For a restore, create or use a temporary database first.
7. Restore with `pg_restore --clean --if-exists -d <target> <file>.dump` only after confirming the target.
8. Verify table counts, row counts for critical tables, and application queries.
9. Never overwrite production without explicit approval and a fresh backup.

## Rules
- Do not use `--no-owner` or `--no-privileges` unless you understand the effect.
- Do not pipe a dump through an untrusted process.
