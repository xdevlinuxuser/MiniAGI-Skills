---
name: SQLite Inspect And Repair
description: Inspect a SQLite database, check integrity, and repair only after a verified backup.
version: 1
author: xdevlinuxuser
tags: sqlite, database, repair
---

# SQLite Inspect And Repair

Use when a SQLite database is corrupt, locked, or needs inspection.

## Steps
1. Copy the database file, including `-wal` and `-shm` companions, to a backup location before touching it.
2. Run `sqlite3 <db> "PRAGMA integrity_check;"`.
3. Inspect schema with `.schema` and table counts with `SELECT COUNT(*)`.
4. Run `PRAGMA foreign_key_check;` and look for orphaned rows.
5. Check for long-running locks and open handles before assuming corruption.
6. For a corrupt file, recover with `.recover` into a new database, then verify integrity.
7. Swap in the repaired file only after checks pass, keeping the original backup.
8. Report the exact corruption, recovery path, and any lost rows.

## Rules
- Do not run `VACUUM` on a database that may still be written by another process.
- Do not delete the original database file after a repair attempt.
