---
name: Iterative Debugging
description: Debug systematically: reproduce, minimize, hypothesize, instrument, change one thing, verify.
version: 1
author: xdevlinuxuser
tags: debugging, methodology
---

# Iterative Debugging

Use when a bug is not understood yet.

## Steps
1. Write the exact expected behavior and the exact observed behavior.
2. Reproduce it with the smallest command or input you can find.
3. Record the environment: version, platform, config, and recent changes.
4. Minimize the reproduction by removing irrelevant files, flags, and data.
5. Form one falsifiable hypothesis at a time.
6. Add targeted logging or a focused test to test that hypothesis.
7. Change one variable, then re-run the smallest reproduction.
8. Verify the fix against the original case and the full test suite.
9. Record the root cause as a lesson so the next session starts ahead.

## Rules
- Do not change several things at once and call it a fix.
- Do not claim a fix from a single passing run when the bug is intermittent.
- After three failed hypotheses, stop and report what is ruled out.
