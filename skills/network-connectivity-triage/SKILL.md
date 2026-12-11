---
name: Network Connectivity Triage
description: Separate DNS, routing, firewall, and application failures instead of guessing.
version: 1
author: xdevlinuxuser
tags: network, dns, linux
---

# Network Connectivity Triage

Use when a host or service cannot reach the network or another host.

## Steps
1. Establish scope: one host, one port, one DNS name, or all traffic?
2. Check interfaces and addresses: `ip -brief addr`.
3. Check routes: `ip route`.
4. Test name resolution separately: `getent hosts <name>` and `resolvectl query <name>` when available.
5. Test raw reachability by IP and by name. Do not treat a failed ping as proof that TCP is blocked.
6. Test the actual port with `curl -v --connect-timeout 5` or `nc -vz`.
7. Check listeners locally: `ss -lntup`.
8. Check firewall rules only when the earlier layers are healthy.
9. Compare with a known-good target to distinguish local failure from remote outage.
10. Report which layer failed and what evidence supports it.

## Rules
- Do not disable the firewall as a diagnostic shortcut.
- Do not expose credentials in curl commands or logs.
