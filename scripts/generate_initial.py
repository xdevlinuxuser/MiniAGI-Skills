#!/usr/bin/env python3
"""One-shot generator for the initial MiniAGI-Skills catalog."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"

SKILLS = [
    (
        "rust-project-bootstrap",
        "Rust Project Bootstrap",
        "Create a new Rust crate with tests, formatting, clippy, and an honest verification pass.",
        "rust, scaffolding, testing",
        '''# Rust Project Bootstrap

Use when starting a Rust binary or library from scratch.

## Steps
1. Confirm the target directory and project name. Do not overwrite a non-empty directory.
2. Run `cargo new --bin <name>` (or `--lib`). If `cargo` is missing, report it and stop.
3. Read `Cargo.toml`. Keep `edition = "2021"` unless the user asks for another edition, add only dependencies that are actually used, and add a `[profile.release]` with `lto = "thin"` and `strip = true`.
4. Write a compiling skeleton and one unit test that asserts real behavior, not a tautology.
5. Run `cargo fmt --all`, `cargo test --all-targets`, and `cargo clippy --all-targets -- -D warnings`.
6. Fix every warning. Do not hide problems with a blanket `#[allow(...)]`.
7. Report the exact commands and their results.

## Verification
- The test suite passes.
- Clippy is clean with `-D warnings`.
- No placeholder `TODO` remains unless the user explicitly asked for a scaffold.
''',
    ),
    (
        "rust-release-tag",
        "Rust Release Tag",
        "Cut a versioned Rust release, push the tag, and verify the published GitHub assets.",
        "rust, git, release, github",
        '''# Rust Release Tag

Use when publishing a new tagged release of a Rust project.

## Steps
1. Run `git status --short` and `git log --oneline -5`. Stop if unrelated changes are uncommitted.
2. Run `cargo fmt --all --check`, `cargo test --all-targets`, and `cargo clippy --all-targets -- -D warnings`.
3. Choose the next semantic version. Update `Cargo.toml`, `Cargo.lock`, and any installer or docs that mention the version.
4. Commit the version bump with a focused message. Do not mix unrelated edits into the release commit.
5. Create an annotated tag: `git tag -a vX.Y.Z -m "..."`.
6. Push the branch and tag: `git push origin HEAD` then `git push origin vX.Y.Z`.
7. Wait for the release workflow with `gh run list` and `gh run watch <id> --exit-status`.
8. Verify `gh release view vX.Y.Z` lists the expected assets and checksums.
9. Never move or force-push a published tag. Ship a new patch release instead.

## Verification
- The workflow is green.
- The release page exists and includes the binary plus checksum files.
- `./target/release/<binary> --version` matches the tag.
''',
    ),
    (
        "rust-test-triage",
        "Rust Test Triage",
        "Reproduce a failing Rust test, isolate the cause, and add a regression test before fixing it.",
        "rust, testing, debugging",
        '''# Rust Test Triage

Use when a Rust test fails or a build breaks.

## Steps
1. Reproduce the smallest failing unit: `cargo test <test_name> -- --nocapture`.
2. Read the complete error, including the assertion values and backtrace when available.
3. Classify the failure: compile error, wrong expectation, logic bug, environment dependency, or flaky timing.
4. Reduce the input until the behavior is obvious. Prefer a tiny temporary test over changing production code blindly.
5. Add or tighten a regression test that fails for the right reason before the fix.
6. Make the smallest correct code change.
7. Re-run the single test, the full suite, `cargo fmt --all --check`, and clippy.
8. Record the root cause and the fix in a lesson if it is reusable.

## Rules
- Do not delete or ignore a failing test to make the suite green.
- Do not add arbitrary sleeps to hide a race.
- If the failure depends on network or credentials, say so instead of claiming a code fix.
''',
    ),
    (
        "rust-dependency-audit",
        "Rust Dependency Audit",
        "Inspect duplicate, outdated, or vulnerable Rust dependencies without blindly upgrading everything.",
        "rust, security, dependencies",
        '''# Rust Dependency Audit

Use when reviewing supply-chain risk or a suspicious dependency warning.

## Steps
1. Read `Cargo.toml` and inspect the direct dependency set. Remove anything unused.
2. Run `cargo tree -d` and list duplicate major versions.
3. If installed, run `cargo audit` and `cargo deny check`. If they are missing, report that instead of pretending they ran.
4. For each advisory or duplicate, identify which direct dependency brings it in with `cargo tree -i <crate>`.
5. Prefer a targeted version bump or feature reduction over a broad `cargo update`.
6. After any change, run the full test suite, clippy, and a release build.
7. Summarize: package, current version, proposed version, reason, and residual risk.

## Rules
- Never upgrade a major version just because a newer one exists.
- Never disable an advisory check to make the output clean.
- Keep `Cargo.lock` changes reviewable.
''',
    ),
    (
        "cargo-workspace-layout",
        "Cargo Workspace Layout",
        "Split a growing Rust project into a workspace only when there is a clear boundary.",
        "rust, cargo, architecture",
        '''# Cargo Workspace Layout

Use when a Rust project has multiple binaries, shared libraries, or a slow monolithic test suite.

## Steps
1. Read the current `Cargo.toml`, module tree, and build times before changing anything.
2. Identify real boundaries: shared library, CLI, server, procedural macro, or integration tests.
3. Create a virtual workspace `Cargo.toml` with `[workspace] members = [...]` and `resolver = "2"`.
4. Move code with `git mv` so history follows the files.
5. Share versions in `[workspace.dependencies]`; do not duplicate version strings across crates.
6. Keep the existing binary name and CLI behavior stable.
7. Run `cargo test --workspace --all-targets`, `cargo clippy --workspace --all-targets -- -D warnings`, and a release build.
8. Report the new layout and any increase in build time.

## Rules
- Do not split a 500-line project into ten crates.
- Do not change public APIs while moving files unless the user asked for it.
''',
    ),
    (
        "linux-host-profile",
        "Linux Host Profile",
        "Build an honest snapshot of a Linux machine: OS, hardware, storage, services, network, and tools.",
        "linux, diagnostics, inventory",
        '''# Linux Host Profile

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
''',
    ),
    (
        "linux-incident-triage",
        "Linux Incident Triage",
        "Diagnose a Linux incident in order: symptoms, evidence, recent changes, then mitigation.",
        "linux, incident, systemd, logs",
        '''# Linux Incident Triage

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
''',
    ),
    (
        "disk-space-recovery",
        "Disk Space Recovery",
        "Find what is consuming disk space and reclaim it safely with explicit approval for deletions.",
        "linux, disk, cleanup",
        '''# Disk Space Recovery

Use when `df` reports a full or nearly full filesystem.

## Steps
1. Record the baseline: `df -hT` and the exact filesystem that is full.
2. Find large directories without crossing filesystems: `du -x -h --max-depth=2 <mount> 2>/dev/null | sort -h | tail -30`.
3. Find large files: `find <mount> -xdev -type f -size +500M -printf '%s %p\\n' 2>/dev/null | sort -n | tail -20`.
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
''',
    ),
    (
        "systemd-service-debug",
        "systemd Service Debug",
        "Debug a failing systemd unit from status, journal, unit file, and runtime environment.",
        "linux, systemd, services",
        '''# systemd Service Debug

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
''',
    ),
    (
        "network-connectivity-triage",
        "Network Connectivity Triage",
        "Separate DNS, routing, firewall, and application failures instead of guessing.",
        "network, dns, linux",
        '''# Network Connectivity Triage

Use when a host or service cannot reach the network or another host.

## Steps
1. Establish scope: one host, one port, one DNS name, or all traffic?
2. Check interfaces and addresses: `ip -brief addr`.
3. Check routes: `ip route`.
4. Test name resolution separately: `getent hosts <name>` and `resolvectl query <name>` when available.
5. Test raw reachability by IP and by name. Do not treat a failed ping as proof that TCP is blocked.
6. Test the actual port with `curl -v --connect-timeout 5` or `nc -vz`.
7. Check listeners locally: `ss -lntup`.
8. Check firewall rules only when the earlier layers are healthy.
9. Compare with a known-good target to distinguish local failure from remote outage.
10. Report which layer failed and what evidence supports it.

## Rules
- Do not disable the firewall as a diagnostic shortcut.
- Do not expose credentials in curl commands or logs.
''',
    ),
    (
        "safe-package-upgrade",
        "Safe Package Upgrade",
        "Upgrade system packages with a snapshot of state, dry runs, and rollback awareness.",
        "linux, packages, maintenance",
        '''# Safe Package Upgrade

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
''',
    ),
    (
        "backup-home-verify",
        "Backup Home And Verify",
        "Create a home-directory backup, record a manifest, and verify it can be read back.",
        "backup, rsync, verification",
        '''# Backup Home And Verify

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
''',
    ),
    (
        "restore-from-backup",
        "Restore From Backup",
        "Restore a backup into a temporary location first, verify it, then swap safely.",
        "backup, restore, verification",
        '''# Restore From Backup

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
''',
    ),
    (
        "cron-to-systemd-timer",
        "Cron To systemd Timer",
        "Convert a cron schedule into a systemd service and timer with logs and verification.",
        "linux, systemd, scheduling",
        '''# Cron To systemd Timer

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
''',
    ),
    (
        "git-repo-hygiene",
        "Git Repository Hygiene",
        "Inspect branches, uncommitted work, ignored files, and recent history without destroying anything.",
        "git, maintenance",
        '''# Git Repository Hygiene

Use when a repository feels messy or before a release.

## Steps
1. Run `git status --short --branch` and `git log --oneline --decorate -10`.
2. Run `git fetch --all --prune` only when the user wants remote state refreshed.
3. List local branches with upstream and gone markers: `git branch -vv`.
4. List merged branches: `git branch --merged`.
5. Check untracked and ignored files separately; do not assume untracked means disposable.
6. Look for accidentally tracked secrets, build output, and large files.
7. Propose deletions or archiving explicitly. Ask before deleting a branch with unique commits.
8. Re-run status and report what changed.

## Rules
- Do not run `git reset --hard`, `git clean -fdx`, or `git gc --prune=now` without explicit confirmation.
- Do not rewrite published history.
''',
    ),
    (
        "git-merge-conflict",
        "Git Merge Conflict",
        "Resolve a merge or rebase conflict by understanding both sides and verifying the result.",
        "git, merge, debugging",
        '''# Git Merge Conflict

Use when a merge, rebase, or cherry-pick stops on conflicts.

## Steps
1. Run `git status` and list every conflicted path.
2. Identify the operation in progress: merge, rebase, cherry-pick, or revert.
3. Read the base, ours, and theirs versions with `git show :1:<path>`, `:2:<path>`, and `:3:<path>` when needed.
4. Understand the intent of both sides before editing.
5. Resolve the smallest correct combination. Do not blindly choose one side for the whole file.
6. Remove conflict markers and search for any remaining `<<<<<<<`, `=======`, `>>>>>>>`.
7. Run the relevant tests and build.
8. Mark resolved files with `git add` and continue the operation.
9. Verify with `git log`, `git diff --check`, and the test suite.

## Rules
- Never discard the other side without explaining why.
- Do not commit a conflict resolution that has not been built or tested.
''',
    ),
    (
        "github-issue-triage",
        "GitHub Issue Triage",
        "Read, reproduce, label, and respond to GitHub issues with evidence.",
        "github, issues, triage",
        '''# GitHub Issue Triage

Use when triaging issues in a GitHub repository.

## Steps
1. List open issues with `gh issue list --limit 50`.
2. Read the selected issue and its comments with `gh issue view <number> --comments`.
3. Reproduce the report against the current default branch when the environment allows it.
4. Identify missing information: version, platform, logs, minimal example, expected vs actual.
5. Ask for the smallest missing detail instead of a generic "need more info".
6. Apply accurate labels and link related issues or commits.
7. If fixing, reference the issue from the commit or pull request.
8. Close only when the fix is verified or the issue is clearly answered.

## Rules
- Do not claim a fix without a reproduction or a test.
- Do not paste private logs or credentials into a public issue.
''',
    ),
    (
        "github-pr-review",
        "GitHub Pull Request Review",
        "Review a pull request for correctness, tests, security, and unintended changes.",
        "github, review, code-quality",
        '''# GitHub Pull Request Review

Use when reviewing a pull request.

## Steps
1. Read the description and linked issue with `gh pr view <number>`.
2. Inspect the diff with `gh pr diff <number>`.
3. Check out the branch and run the project's real test and lint commands.
4. Look for correctness bugs, missing tests, security issues, and unrelated changes.
5. Check error handling, permissions, and data-loss paths carefully.
6. Leave specific comments tied to files and lines. Explain the risk, not just the preference.
7. Summarize blocking issues, non-blocking suggestions, and verification performed.
8. Approve only after reading the code and seeing the checks pass.

## Rules
- Do not approve based on the description alone.
- Do not request style changes that the formatter already enforces.
- Never push to a contributor's branch without permission.
''',
    ),
    (
        "github-release-notes",
        "GitHub Release Notes",
        "Write accurate release notes from commits and pull requests, grouped by impact.",
        "github, release, writing",
        '''# GitHub Release Notes

Use when preparing release notes for a tag.

## Steps
1. Find the previous tag and list commits since then: `git log --oneline <prev>..HEAD`.
2. Collect merged pull requests and linked issues with `gh pr list --state merged`.
3. Group changes into features, fixes, breaking changes, performance, security, and internal work.
4. Write user-facing impact first, then upgrade instructions, then full change links.
5. Include exact version numbers, migration steps, and known limitations.
6. Remove duplicates and internal noise that users do not need.
7. Verify every claim against the actual diff or test result.
8. Publish with `gh release edit <tag> --notes-file <file>` or include the notes when creating the release.

## Rules
- Do not invent features or imply a fix that was not released.
- Call out breaking changes prominently.
- Keep links to commits and pull requests accurate.
''',
    ),
    (
        "docker-compose-service",
        "Docker Compose Service",
        "Bring up a Compose stack with health checks, logs, and safe volume handling.",
        "docker, compose, services",
        '''# Docker Compose Service

Use when operating a Docker Compose stack.

## Steps
1. Read `compose.yaml` or `docker-compose.yml` and any `.env` references. Do not print secret values.
2. Validate the merged configuration with `docker compose config`.
3. Check that required host paths exist and have the right ownership.
4. Pull or build images, then start with `docker compose up -d`.
5. Watch logs with `docker compose logs --tail=100 -f <service>` until healthy.
6. Check health with `docker compose ps` and the service's own health endpoint.
7. Verify ports, volumes, and restart policy.
8. Report the service URLs, container names, and any degraded component.

## Rules
- Do not run `docker compose down -v` or `docker system prune` without explicit approval; both can delete data.
- Do not expose a database port publicly just to test it.
''',
    ),
    (
        "postgres-backup-restore",
        "Postgres Backup And Restore",
        "Back up and restore PostgreSQL with custom-format dumps and verification.",
        "postgres, database, backup",
        '''# Postgres Backup And Restore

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
''',
    ),
    (
        "sqlite-inspect-repair",
        "SQLite Inspect And Repair",
        "Inspect a SQLite database, check integrity, and repair only after a verified backup.",
        "sqlite, database, repair",
        '''# SQLite Inspect And Repair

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
''',
    ),
    (
        "csv-data-cleanup",
        "CSV Data Cleanup",
        "Profile, normalize, and validate a CSV without destroying the original.",
        "data, csv, cleaning",
        '''# CSV Data Cleanup

Use when cleaning or analyzing a CSV file.

## Steps
1. Inspect the first rows, row count, delimiter, encoding, and header names.
2. Profile columns: types, null counts, duplicates, min/max, and suspicious outliers.
3. Copy the source to a new output path. Never edit the original in place.
4. Normalize dates, numbers, whitespace, and category spellings with an explicit mapping.
5. Decide and document how duplicates are keyed and which record wins.
6. Validate the result: expected row count, required columns, and no broken quoting.
7. Write a short data-quality report with counts of changed, dropped, and rejected rows.
8. Keep the transformation script or command so the result is reproducible.

## Rules
- Do not silently drop rows that fail validation; report them.
- Do not guess ambiguous dates without stating the assumption.
- Do not include personal or secret data in logs.
''',
    ),
    (
        "json-api-debug",
        "JSON API Debug",
        "Call a JSON API, capture status and headers, inspect the body, and report the failure layer.",
        "api, json, http, debugging",
        '''# JSON API Debug

Use when an HTTP JSON API behaves unexpectedly.

## Steps
1. Capture the request method, URL, headers, and body without exposing secrets.
2. Use `curl -sS -D headers.txt -o body.json -w '%{http_code} %{time_total}'` or the `http` tool.
3. Read the status code and important headers first: content type, auth challenges, rate limits, retries.
4. Parse the body with `jq` or the `json` tool. Do not rely on visual inspection alone.
5. Check the documented schema and required fields against the actual response.
6. For errors, distinguish authentication, authorization, validation, rate limit, server error, and network failure.
7. Retry only idempotent requests, with bounded backoff.
8. Report the failing layer and a minimal reproduction.

## Rules
- Never log bearer tokens, cookies, or API keys.
- Do not retry a mutating request blindly.
''',
    ),
    (
        "log-forensics",
        "Log Forensics",
        "Narrow a large log to a time window and correlate errors before drawing conclusions.",
        "logs, debugging, incident",
        '''# Log Forensics

Use when investigating an incident from logs.

## Steps
1. Establish the incident window and timezone.
2. Identify the relevant log sources and their rotation boundaries.
3. Narrow by time first, then by level, unit, request ID, or user ID.
4. Count patterns before reading everything: `sort | uniq -c | sort -nr`.
5. Correlate the first error with upstream and downstream events.
6. Preserve the original logs; write filtered extracts to a separate file.
7. Distinguish root-cause errors from retries and cascading failures.
8. Report a timeline with timestamps, evidence, and remaining uncertainty.

## Rules
- Do not dump huge logs into the model context; filter and summarize.
- Do not delete or truncate evidence during the investigation.
- Redact credentials and personal data.
''',
    ),
    (
        "web-research-brief",
        "Web Research Brief",
        "Research a current question with primary sources, dates, and explicit uncertainty.",
        "research, web, writing",
        '''# Web Research Brief

Use when the answer depends on current information or multiple sources.

## Steps
1. Restate the question and define what would count as a good answer.
2. Search with several specific queries, not one broad phrase.
3. Prefer primary sources: official docs, release notes, standards, filings, and the project repository.
4. For each claim, record the URL, publication or update date, and the exact evidence.
5. Cross-check important claims against an independent source.
6. Separate fact, inference, and opinion.
7. Note conflicting sources and explain which is more credible and why.
8. Return a concise brief with inline links and a short "what remains uncertain" section.

## Rules
- Do not cite a search-result snippet as if you read the page.
- Do not present stale information without its date.
- Do not invent URLs, quotes, or statistics.
''',
    ),
    (
        "http-endpoint-check",
        "HTTP Endpoint Check",
        "Check an HTTP endpoint's status, TLS, redirects, and latency without leaking credentials.",
        "http, monitoring, tls",
        '''# HTTP Endpoint Check

Use when verifying that a website or API endpoint is healthy.

## Steps
1. Confirm the exact URL, method, expected status, and whether authentication is needed.
2. Check DNS first: `getent hosts <host>`.
3. Make a read-only request with redirects disabled, then with redirects followed.
4. Record status code, TLS certificate validity, response headers, and total time.
5. Check both `HEAD` and `GET` when the server supports them.
6. Verify the body contains the expected marker, not just a 200 status.
7. Test from a second network path if the failure may be local.
8. Report status, latency, TLS result, redirect chain, and body check separately.

## Rules
- Do not send credentials to an untrusted host.
- Do not use a mutating request for a health check.
- Do not disable certificate verification as a diagnostic shortcut.
''',
    ),
    (
        "secret-leak-scan",
        "Secret Leak Scan",
        "Scan a repository for likely secrets, redact the evidence, and plan rotation.",
        "security, secrets, git",
        '''# Secret Leak Scan

Use before publishing a repository or after a suspected leak.

## Steps
1. Identify the scan scope: working tree, full git history, or both.
2. Search for high-signal patterns: private keys, cloud access keys, bearer tokens, passwords, and connection strings.
3. Exclude vendored dependencies and build output from noise, but not from the final judgment.
4. Report file and line locations with the secret redacted.
5. Check whether the file is tracked and whether the secret appears in history.
6. If `gitleaks` or `trufflehog` is installed, run it and reconcile the findings.
7. Treat any real credential as compromised: rotate it, then remove it from history if appropriate.
8. Add a targeted ignore rule only for confirmed false positives.

## Rules
- Never paste the full secret into chat, logs, or an issue.
- Deleting the working-tree file does not remove it from git history.
- Do not rewrite published history without explicit approval.
''',
    ),
    (
        "local-ai-model-setup",
        "Local AI Model Setup",
        "Run a local model with Ollama and connect MiniAGI to it.",
        "ai, ollama, local, setup",
        '''# Local AI Model Setup

Use when the user wants a local model instead of a cloud API.

## Steps
1. Check hardware: RAM, free disk, and GPU acceleration if available.
2. Check whether `ollama` is installed and whether the daemon is reachable at `127.0.0.1:11434`.
3. If missing, install Ollama with the official installer only after confirming the user wants it.
4. Pull a model that fits the hardware, for example `ollama pull llama3.2` or a smaller quantized model.
5. Test the model with a tiny prompt before wiring it into MiniAGI.
6. Configure MiniAGI with `miniagi setup --provider ollama --model <model> --no-sync` or the equivalent config.
7. Run `miniagi doctor --ping` and a one-shot `miniagi run "reply with ok"`.
8. Report the model, memory footprint, and observed latency.

## Rules
- Do not claim a model fits when the machine lacks the memory.
- Do not download multi-gigabyte models without confirmation.
- Keep the Ollama service bound to localhost unless the user explicitly wants remote access.
''',
    ),
    (
        "skill-authoring",
        "Skill Authoring",
        "Write a reusable MiniAGI skill with clear triggers, steps, verification, and failure modes.",
        "skills, writing, meta",
        '''# Skill Authoring

Use when capturing a procedure as a permanent MiniAGI skill.

## Steps
1. Confirm the skill is reusable, not a one-off task.
2. Choose a lowercase slug with hyphens, such as `postgres-backup-restore`.
3. Add frontmatter with `name`, `description`, `version`, `author`, and `tags`.
4. Make the description say when to use the skill, not just what it does.
5. Write prerequisites, ordered steps, verification, and known failure modes.
6. Prefer real commands and tool names over vague advice.
7. Keep it focused; split unrelated procedures into separate skills.
8. Test the procedure on a real or disposable target.
9. Save it with `miniagi skills new` or the `learn` tool, then run `miniagi skills list`.
10. For the public catalog, add it under `skills/<slug>/SKILL.md`, run the index builder, and open a pull request.

## Rules
- Do not include secrets, tokens, or machine-specific private paths.
- Do not claim a step was verified if it was not.
- Keep the body readable without the original conversation.
''',
    ),
    (
        "custom-tool-authoring",
        "Custom Tool Authoring",
        "Create a persistent MiniAGI custom tool with a JSON Schema and a safe shell command.",
        "tools, meta, automation",
        '''# Custom Tool Authoring

Use when a repeated action deserves a real tool instead of another shell invocation.

## Steps
1. Check existing tools with `miniagi tools`; do not duplicate one.
2. Define the smallest useful input schema with types and required fields.
3. Choose a lowercase tool name that does not collide with a built-in.
4. Write a non-interactive command with a timeout and clear output.
5. Use `{{arg}}` placeholders or `MINIAGI_ARG_*` environment variables.
6. Set `mutating: false` only when the command truly cannot change state.
7. Create it with the `tool` tool, then run it with representative and invalid inputs.
8. Confirm the failure case returns a useful error, not a fake success.
9. Document it in the tool description so future sessions know when to use it.

## Rules
- Do not put secrets in the tool spec.
- Do not use `rm`, `sudo`, or network writes without a clear need and permission.
- Keep the command idempotent when possible.
''',
    ),
    (
        "iterative-debugging",
        "Iterative Debugging",
        "Debug systematically: reproduce, minimize, hypothesize, instrument, change one thing, verify.",
        "debugging, methodology",
        '''# Iterative Debugging

Use when a bug is not understood yet.

## Steps
1. Write the exact expected behavior and the exact observed behavior.
2. Reproduce it with the smallest command or input you can find.
3. Record the environment: version, platform, config, and recent changes.
4. Minimize the reproduction by removing irrelevant files, flags, and data.
5. Form one falsifiable hypothesis at a time.
6. Add targeted logging or a focused test to test that hypothesis.
7. Change one variable, then re-run the smallest reproduction.
8. Verify the fix against the original case and the full test suite.
9. Record the root cause as a lesson so the next session starts ahead.

## Rules
- Do not change several things at once and call it a fix.
- Do not claim a fix from a single passing run when the bug is intermittent.
- After three failed hypotheses, stop and report what is ruled out.
''',
    ),
    (
        "desktop-automation-safe",
        "Desktop Automation Safety",
        "Inspect the screen before acting, prefer reversible inputs, and verify desktop automation.",
        "desktop, automation, safety",
        '''# Desktop Automation Safety

Use when clicking, typing, or controlling a graphical desktop.

## Steps
1. Confirm the active display and session type (X11 or Wayland).
2. Take a screenshot and inspect the actual current state before acting.
3. Identify the target window and focus it explicitly.
4. Prefer keyboard shortcuts and menus over blind coordinate clicks.
5. Move in small steps and verify the result with another screenshot.
6. Avoid actions that spend money, delete data, send messages, or change account settings without confirmation.
7. If the screen does not match expectations, stop instead of guessing.
8. Report what was clicked, typed, and observed.

## Rules
- Do not type passwords or tokens into an unverified window.
- Do not automate destructive dialogs.
- Keep the mouse and keyboard available to the user.
''',
    ),
    (
        "incident-postmortem",
        "Incident Postmortem",
        "Write a blameless timeline, impact statement, root cause, and owned follow-ups.",
        "incident, writing, operations",
        '''# Incident Postmortem

Use after an outage or serious failure has been mitigated.

## Steps
1. State the impact: who was affected, for how long, and what degraded.
2. Build a timestamped timeline from logs, alerts, chat, and deploy records.
3. Separate trigger, root cause, contributing factors, detection, and response.
4. Mark facts, inferences, and unknowns distinctly.
5. List what worked and what made the response harder.
6. Define follow-up actions with an owner, priority, and due date.
7. Link to the relevant dashboards, commits, and runbooks.
8. Keep the tone blameless and specific.

## Rules
- Do not invent a root cause to make the document tidy.
- Do not stop at "human error"; explain the system conditions that allowed it.
- Do not publish customer names or secrets without approval.
''',
    ),
    (
        "python-venv-project",
        "Python Virtualenv Project",
        "Create an isolated Python project with pinned dependencies and real tests.",
        "python, virtualenv, testing",
        '''# Python Virtualenv Project

Use when starting or repairing a Python project.

## Steps
1. Detect the available Python versions with `python3 --version`.
2. Create an isolated environment: `python3 -m venv .venv`.
3. Use `.venv/bin/python` and `.venv/bin/pip` explicitly, or activate the environment for the shell.
4. Add only the dependencies the project actually uses. Pin versions in `requirements.txt` or the project's chosen lockfile.
5. Create a small package layout with `src/` when the project will be imported.
6. Add tests with `pytest` and one test that exercises real behavior.
7. Run `python -m pytest`, a formatter such as `ruff format --check`, and a linter such as `ruff check` if available.
8. Report the interpreter version, dependency set, and test result.

## Rules
- Do not install into the system Python.
- Do not use `pip install --break-system-packages` without explicit approval.
- Do not leave an unpinned dependency set for a production project.
''',
    ),
    (
        "node-project-bootstrap",
        "Node Project Bootstrap",
        "Create a Node project with a lockfile, scripts, tests, and a reproducible install.",
        "node, javascript, testing",
        '''# Node Project Bootstrap

Use when starting or repairing a Node.js project.

## Steps
1. Detect the package manager from the lockfile: `pnpm-lock.yaml`, `yarn.lock`, or `package-lock.json`.
2. Confirm the Node version from `.nvmrc`, `engines`, or the user's requirement.
3. Initialize only if there is no `package.json`; otherwise read it first.
4. Add `start`, `test`, `lint`, and `build` scripts that actually run.
5. Install with the detected package manager and keep exactly one lockfile.
6. Write one test that checks real behavior.
7. Run the test, lint, and build commands.
8. Report the Node version, package manager, scripts, and results.

## Rules
- Do not commit `node_modules`.
- Do not switch package managers and leave two lockfiles behind.
- Do not install a dependency with a known critical vulnerability without mentioning it.
''',
    ),
]


def main() -> None:
    for slug, name, description, tags, body in SKILLS:
        directory = SKILLS_DIR / slug
        directory.mkdir(parents=True, exist_ok=True)
        text = (
            "---\n"
            f"name: {name}\n"
            f"description: {description}\n"
            "version: 1\n"
            "author: xdevlinuxuser\n"
            f"tags: {tags}\n"
            "---\n\n"
            f"{body.strip()}\n"
        )
        (directory / "SKILL.md").write_text(text, encoding="utf-8")
    print(f"wrote {len(SKILLS)} skills to {SKILLS_DIR}")


if __name__ == "__main__":
    main()
