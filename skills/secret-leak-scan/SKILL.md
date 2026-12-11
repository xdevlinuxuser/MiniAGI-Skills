---
name: Secret Leak Scan
description: Scan a repository for likely secrets, redact the evidence, and plan rotation.
version: 1
author: xdevlinuxuser
tags: security, secrets, git
---

# Secret Leak Scan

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
