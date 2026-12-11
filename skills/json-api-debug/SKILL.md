---
name: JSON API Debug
description: Call a JSON API, capture status and headers, inspect the body, and report the failure layer.
version: 1
author: xdevlinuxuser
tags: api, json, http, debugging
---

# JSON API Debug

Use when an HTTP JSON API behaves unexpectedly.

## Steps
1. Capture the request method, URL, headers, and body without exposing secrets.
2. Use `curl -sS -D headers.txt -o body.json -w '%{http_code} %{time_total}'` or the `http` tool.
3. Read the status code and important headers first: content type, auth challenges, rate limits, retries.
4. Parse the body with `jq` or the `json` tool. Do not rely on visual inspection alone.
5. Check the documented schema and required fields against the actual response.
6. For errors, distinguish authentication, authorization, validation, rate limit, server error, and network failure.
7. Retry only idempotent requests, with bounded backoff.
8. Report the failing layer and a minimal reproduction.

## Rules
- Never log bearer tokens, cookies, or API keys.
- Do not retry a mutating request blindly.
