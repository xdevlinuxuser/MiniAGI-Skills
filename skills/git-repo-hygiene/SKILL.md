---
name: Git Repository Hygiene
description: Inspect branches, uncommitted work, ignored files, and recent history without destroying anything.
version: 1
author: xdevlinuxuser
tags: git, maintenance
---

# Git Repository Hygiene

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
