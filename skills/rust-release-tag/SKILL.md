---
name: Rust Release Tag
description: Cut a versioned Rust release, push the tag, and verify the published GitHub assets.
version: 1
author: xdevlinuxuser
tags: rust, git, release, github
---

# Rust Release Tag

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
