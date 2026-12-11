---
name: GitHub Pull Request Review
description: Review a pull request for correctness, tests, security, and unintended changes.
version: 1
author: xdevlinuxuser
tags: github, review, code-quality
---

# GitHub Pull Request Review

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
