---
name: Custom Tool Authoring
description: Create a persistent MiniAGI custom tool with a JSON Schema and a safe shell command.
version: 1
author: xdevlinuxuser
tags: tools, meta, automation
---

# Custom Tool Authoring

Use when a repeated action deserves a real tool instead of another shell invocation.

## Steps
1. Check existing tools with `miniagi tools`; do not duplicate one.
2. Define the smallest useful input schema with types and required fields.
3. Choose a lowercase tool name that does not collide with a built-in.
4. Write a non-interactive command with a timeout and clear output.
5. Use `{{arg}}` placeholders or `MINIAGI_ARG_*` environment variables.
6. Set `mutating: false` only when the command truly cannot change state.
7. Create it with the `tool` tool, then run it with representative and invalid inputs.
8. Confirm the failure case returns a useful error, not a fake success.
9. Document it in the tool description so future sessions know when to use it.

## Rules
- Do not put secrets in the tool spec.
- Do not use `rm`, `sudo`, or network writes without a clear need and permission.
- Keep the command idempotent when possible.
