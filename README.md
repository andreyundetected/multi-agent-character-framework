# Multi-Agent Character Framework

A modular framework for building and orchestrating autonomous AI characters with shared memory, dynamic routing, agent commands, and multiple LLM providers.

## How it works

The runtime:

* discovers characters from `prompt.txt` definitions;
* detects characters by name or alias and routes messages to them;
* gives all characters access to shared persistent memory;
* supports three castes: **personality**, **assistant**, and **module**;
* allows privileged agents to start, create, inspect, and delete other characters;
* keeps the system extensible through interchangeable LLM providers.

Characters are independent prompt-based agents, so new personalities can be added without changing the core runtime.

## Providers & Interfaces

Supported LLM backends:

* OpenAI
* Local HTTP LLM server
* llama.cpp

The framework also includes:

* FastAPI web interface
* voice input/output
* translation
* image input for supported multimodal models

## Run locally

```bash
pip install -r requirements.txt
```

Create `.env` from `.env.example` and configure the desired provider.

Start the web interface:

```bash
uvicorn app.web.api:app --reload
```

Then open:

```text
http://127.0.0.1:8000
```

## Tech Stack

**Python · FastAPI · OpenAI API · llama.cpp · REST · WebSockets · Persistent Memory · Multi-Agent Orchestration**
