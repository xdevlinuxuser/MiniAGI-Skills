---
name: Node Project Bootstrap
description: Create a Node project with a lockfile, scripts, tests, and a reproducible install.
version: 1
author: xdevlinuxuser
tags: node, javascript, testing
---

# Node Project Bootstrap

Use when starting or repairing a Node.js project.

## Steps
1. Detect the package manager from the lockfile: `pnpm-lock.yaml`, `yarn.lock`, or `package-lock.json`.
2. Confirm the Node version from `.nvmrc`, `engines`, or the user's requirement.
3. Initialize only if there is no `package.json`; otherwise read it first.
4. Add `start`, `test`, `lint`, and `build` scripts that actually run.
5. Install with the detected package manager and keep exactly one lockfile.
6. Write one test that checks real behavior.
7. Run the test, lint, and build commands.
8. Report the Node version, package manager, scripts, and results.

## Rules
- Do not commit `node_modules`.
- Do not switch package managers and leave two lockfiles behind.
- Do not install a dependency with a known critical vulnerability without mentioning it.
