---
name: GitHub Release Notes
description: Write accurate release notes from commits and pull requests, grouped by impact.
version: 1
author: xdevlinuxuser
tags: github, release, writing
---

# GitHub Release Notes

Use when preparing release notes for a tag.

## Steps
1. Find the previous tag and list commits since then: `git log --oneline <prev>..HEAD`.
2. Collect merged pull requests and linked issues with `gh pr list --state merged`.
3. Group changes into features, fixes, breaking changes, performance, security, and internal work.
4. Write user-facing impact first, then upgrade instructions, then full change links.
5. Include exact version numbers, migration steps, and known limitations.
6. Remove duplicates and internal noise that users do not need.
7. Verify every claim against the actual diff or test result.
8. Publish with `gh release edit <tag> --notes-file <file>` or include the notes when creating the release.

## Rules
- Do not invent features or imply a fix that was not released.
- Call out breaking changes prominently.
- Keep links to commits and pull requests accurate.
