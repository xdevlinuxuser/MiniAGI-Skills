---
name: Local AI Model Setup
description: Run a local model with Ollama and connect MiniAGI to it.
version: 1
author: xdevlinuxuser
tags: ai, ollama, local, setup
---

# Local AI Model Setup

Use when the user wants a local model instead of a cloud API.

## Steps
1. Check hardware: RAM, free disk, and GPU acceleration if available.
2. Check whether `ollama` is installed and whether the daemon is reachable at `127.0.0.1:11434`.
3. If missing, install Ollama with the official installer only after confirming the user wants it.
4. Pull a model that fits the hardware, for example `ollama pull llama3.2` or a smaller quantized model.
5. Test the model with a tiny prompt before wiring it into MiniAGI.
6. Configure MiniAGI with `miniagi setup --provider ollama --model <model> --no-sync` or the equivalent config.
7. Run `miniagi doctor --ping` and a one-shot `miniagi run "reply with ok"`.
8. Report the model, memory footprint, and observed latency.

## Rules
- Do not claim a model fits when the machine lacks the memory.
- Do not download multi-gigabyte models without confirmation.
- Keep the Ollama service bound to localhost unless the user explicitly wants remote access.
