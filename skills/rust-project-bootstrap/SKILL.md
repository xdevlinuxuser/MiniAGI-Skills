---
name: Rust Project Bootstrap
description: Create a new Rust crate with tests, formatting, clippy, and an honest verification pass.
version: 1
author: xdevlinuxuser
tags: rust, scaffolding, testing
---

# Rust Project Bootstrap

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
