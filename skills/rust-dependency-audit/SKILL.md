---
name: Rust Dependency Audit
description: Inspect duplicate, outdated, or vulnerable Rust dependencies without blindly upgrading everything.
version: 1
author: xdevlinuxuser
tags: rust, security, dependencies
---

# Rust Dependency Audit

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
