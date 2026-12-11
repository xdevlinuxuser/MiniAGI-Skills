---
name: GitHub Issue Triage
description: Read, reproduce, label, and respond to GitHub issues with evidence.
version: 1
author: xdevlinuxuser
tags: github, issues, triage
---

# GitHub Issue Triage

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
