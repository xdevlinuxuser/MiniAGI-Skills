---
name: HTTP Endpoint Check
description: Check an HTTP endpoint's status, TLS, redirects, and latency without leaking credentials.
version: 1
author: xdevlinuxuser
tags: http, monitoring, tls
---

# HTTP Endpoint Check

Use when verifying that a website or API endpoint is healthy.

## Steps
1. Confirm the exact URL, method, expected status, and whether authentication is needed.
2. Check DNS first: `getent hosts <host>`.
3. Make a read-only request with redirects disabled, then with redirects followed.
4. Record status code, TLS certificate validity, response headers, and total time.
5. Check both `HEAD` and `GET` when the server supports them.
6. Verify the body contains the expected marker, not just a 200 status.
7. Test from a second network path if the failure may be local.
8. Report status, latency, TLS result, redirect chain, and body check separately.

## Rules
- Do not send credentials to an untrusted host.
- Do not use a mutating request for a health check.
- Do not disable certificate verification as a diagnostic shortcut.
