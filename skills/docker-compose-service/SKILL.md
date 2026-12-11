---
name: Docker Compose Service
description: Bring up a Compose stack with health checks, logs, and safe volume handling.
version: 1
author: xdevlinuxuser
tags: docker, compose, services
---

# Docker Compose Service

Use when operating a Docker Compose stack.

## Steps
1. Read `compose.yaml` or `docker-compose.yml` and any `.env` references. Do not print secret values.
2. Validate the merged configuration with `docker compose config`.
3. Check that required host paths exist and have the right ownership.
4. Pull or build images, then start with `docker compose up -d`.
5. Watch logs with `docker compose logs --tail=100 -f <service>` until healthy.
6. Check health with `docker compose ps` and the service's own health endpoint.
7. Verify ports, volumes, and restart policy.
8. Report the service URLs, container names, and any degraded component.

## Rules
- Do not run `docker compose down -v` or `docker system prune` without explicit approval; both can delete data.
- Do not expose a database port publicly just to test it.
