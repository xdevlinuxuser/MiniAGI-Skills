---
name: Log Forensics
description: Narrow a large log to a time window and correlate errors before drawing conclusions.
version: 1
author: xdevlinuxuser
tags: logs, debugging, incident
---

# Log Forensics

Use when investigating an incident from logs.

## Steps
1. Establish the incident window and timezone.
2. Identify the relevant log sources and their rotation boundaries.
3. Narrow by time first, then by level, unit, request ID, or user ID.
4. Count patterns before reading everything: `sort | uniq -c | sort -nr`.
5. Correlate the first error with upstream and downstream events.
6. Preserve the original logs; write filtered extracts to a separate file.
7. Distinguish root-cause errors from retries and cascading failures.
8. Report a timeline with timestamps, evidence, and remaining uncertainty.

## Rules
- Do not dump huge logs into the model context; filter and summarize.
- Do not delete or truncate evidence during the investigation.
- Redact credentials and personal data.
