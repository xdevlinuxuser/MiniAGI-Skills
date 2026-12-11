---
name: Skill Authoring
description: Write a reusable MiniAGI skill with clear triggers, steps, verification, and failure modes.
version: 1
author: xdevlinuxuser
tags: skills, writing, meta
---

# Skill Authoring

Use when capturing a procedure as a permanent MiniAGI skill.

## Steps
1. Confirm the skill is reusable, not a one-off task.
2. Choose a lowercase slug with hyphens, such as `postgres-backup-restore`.
3. Add frontmatter with `name`, `description`, `version`, `author`, and `tags`.
4. Make the description say when to use the skill, not just what it does.
5. Write prerequisites, ordered steps, verification, and known failure modes.
6. Prefer real commands and tool names over vague advice.
7. Keep it focused; split unrelated procedures into separate skills.
8. Test the procedure on a real or disposable target.
9. Save it with `miniagi skills new` or the `learn` tool, then run `miniagi skills list`.
10. For the public catalog, add it under `skills/<slug>/SKILL.md`, run the index builder, and open a pull request.

## Rules
- Do not include secrets, tokens, or machine-specific private paths.
- Do not claim a step was verified if it was not.
- Keep the body readable without the original conversation.
