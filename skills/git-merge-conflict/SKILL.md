---
name: Git Merge Conflict
description: Resolve a merge or rebase conflict by understanding both sides and verifying the result.
version: 1
author: xdevlinuxuser
tags: git, merge, debugging
---

# Git Merge Conflict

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
