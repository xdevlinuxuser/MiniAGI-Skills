---
name: Rust Test Triage
description: Reproduce a failing Rust test, isolate the cause, and add a regression test before fixing it.
version: 1
author: xdevlinuxuser
tags: rust, testing, debugging
---

# Rust Test Triage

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
