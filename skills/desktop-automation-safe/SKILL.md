---
name: Desktop Automation Safety
description: Inspect the screen before acting, prefer reversible inputs, and verify desktop automation.
version: 1
author: xdevlinuxuser
tags: desktop, automation, safety
---

# Desktop Automation Safety

Use when clicking, typing, or controlling a graphical desktop.

## Steps
1. Confirm the active display and session type (X11 or Wayland).
2. Take a screenshot and inspect the actual current state before acting.
3. Identify the target window and focus it explicitly.
4. Prefer keyboard shortcuts and menus over blind coordinate clicks.
5. Move in small steps and verify the result with another screenshot.
6. Avoid actions that spend money, delete data, send messages, or change account settings without confirmation.
7. If the screen does not match expectations, stop instead of guessing.
8. Report what was clicked, typed, and observed.

## Rules
- Do not type passwords or tokens into an unverified window.
- Do not automate destructive dialogs.
- Keep the mouse and keyboard available to the user.
