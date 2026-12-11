---
name: CSV Data Cleanup
description: Profile, normalize, and validate a CSV without destroying the original.
version: 1
author: xdevlinuxuser
tags: data, csv, cleaning
---

# CSV Data Cleanup

Use when cleaning or analyzing a CSV file.

## Steps
1. Inspect the first rows, row count, delimiter, encoding, and header names.
2. Profile columns: types, null counts, duplicates, min/max, and suspicious outliers.
3. Copy the source to a new output path. Never edit the original in place.
4. Normalize dates, numbers, whitespace, and category spellings with an explicit mapping.
5. Decide and document how duplicates are keyed and which record wins.
6. Validate the result: expected row count, required columns, and no broken quoting.
7. Write a short data-quality report with counts of changed, dropped, and rejected rows.
8. Keep the transformation script or command so the result is reproducible.

## Rules
- Do not silently drop rows that fail validation; report them.
- Do not guess ambiguous dates without stating the assumption.
- Do not include personal or secret data in logs.
