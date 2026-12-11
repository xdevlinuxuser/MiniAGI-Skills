---
name: Incident Postmortem
description: Write a blameless timeline, impact statement, root cause, and owned follow-ups.
version: 1
author: xdevlinuxuser
tags: incident, writing, operations
---

# Incident Postmortem

Use after an outage or serious failure has been mitigated.

## Steps
1. State the impact: who was affected, for how long, and what degraded.
2. Build a timestamped timeline from logs, alerts, chat, and deploy records.
3. Separate trigger, root cause, contributing factors, detection, and response.
4. Mark facts, inferences, and unknowns distinctly.
5. List what worked and what made the response harder.
6. Define follow-up actions with an owner, priority, and due date.
7. Link to the relevant dashboards, commits, and runbooks.
8. Keep the tone blameless and specific.

## Rules
- Do not invent a root cause to make the document tidy.
- Do not stop at "human error"; explain the system conditions that allowed it.
- Do not publish customer names or secrets without approval.
