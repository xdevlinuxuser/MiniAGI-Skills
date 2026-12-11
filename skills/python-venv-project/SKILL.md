---
name: Python Virtualenv Project
description: Create an isolated Python project with pinned dependencies and real tests.
version: 1
author: xdevlinuxuser
tags: python, virtualenv, testing
---

# Python Virtualenv Project

Use when starting or repairing a Python project.

## Steps
1. Detect the available Python versions with `python3 --version`.
2. Create an isolated environment: `python3 -m venv .venv`.
3. Use `.venv/bin/python` and `.venv/bin/pip` explicitly, or activate the environment for the shell.
4. Add only the dependencies the project actually uses. Pin versions in `requirements.txt` or the project's chosen lockfile.
5. Create a small package layout with `src/` when the project will be imported.
6. Add tests with `pytest` and one test that exercises real behavior.
7. Run `python -m pytest`, a formatter such as `ruff format --check`, and a linter such as `ruff check` if available.
8. Report the interpreter version, dependency set, and test result.

## Rules
- Do not install into the system Python.
- Do not use `pip install --break-system-packages` without explicit approval.
- Do not leave an unpinned dependency set for a production project.
