# Contributing

## Prerequisites

- Python 3.11+
- Node 20+
- Docker + Docker Compose

## Running locally

```bash
# 1. Copy env
cp .env.example .env

# 2. Start infrastructure (postgres + redis)
docker compose up postgres redis -d

# 3. Start a service (example: gateway)
cd gateway
pip install -r requirements.txt
uvicorn main:app --reload --port 8000

# 4. Start all services at once
docker compose up
```

## Project layout

```
apps/              Client applications (browser ext, vscode, cli, mcp, desktop, mobile)
gateway/           Single entry point — all clients talk here
services/
  auth/            JWT, API keys, user management
  memory/          Cognee wrapper — the ONLY place Cognee is referenced
  project/         Projects and sessions
  retrieval/       Semantic search + prompt builder
  context/         Entity extraction from raw content
  connector/       Per-platform connectors (ChatGPT, Claude, Cursor, …)
  analytics/       Event tracking
sdk/
  javascript/      @brainbridge/sdk — TypeScript client
  python/          brainbridge — Python client
shared/
  types/           TypeScript types shared by all JS packages
  schemas/         Pydantic models shared by all Python services
infrastructure/    Docker, Terraform, Kubernetes
docs/              Architecture notes
```

## Adding a new connector

1. Create `services/connector/connectors/<platform>.py`
2. Subclass `BaseConnector` and implement all 5 methods
3. Register it in `services/connector/router.py` `CONNECTORS` dict
4. Done — no other files change

## Adding a new client app

1. Create `apps/<name>/`
2. Install `@brainbridge/sdk` (JS) or `brainbridge` (Python)
3. Call `remember()` and `recall()` against the Gateway
4. Nothing else changes
