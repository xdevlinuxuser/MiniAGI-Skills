---
name: Cargo Workspace Layout
description: Split a growing Rust project into a workspace only when there is a clear boundary.
version: 1
author: xdevlinuxuser
tags: rust, cargo, architecture
---

# Cargo Workspace Layout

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
