# BrainBridge

Universal AI Memory Platform — save context from any AI tool, recall it in any other.

## What it is

BrainBridge sits between your AI tools (ChatGPT, Claude, Cursor, VS Code, etc.)
and a persistent memory engine (Cognee). Every conversation, decision, and code
snippet you save becomes searchable context you can inject into any future session.

## Architecture

```
Browser Extension  VSCode  Cursor  CLI  MCP Server  REST API
                          │
                   Gateway API :8000
                          │
         ┌────────────────┼────────────────┐
         │                │                │
     Auth :8001   Memory :8002   Project :8003
                          │
                   Cognee (Knowledge Graph + Embeddings)
```

See [docs/architecture.md](docs/architecture.md) for the full picture.

## Quick start

```bash
cp .env.example .env
# fill in your OPENAI_API_KEY or ANTHROPIC_API_KEY

docker compose up
```

Gateway is now at `http://localhost:8000`.

## First API call

```bash
# Register
curl -X POST http://localhost:8000/auth/register \
  -H 'Content-Type: application/json' \
  -d '{"email":"you@example.com","password":"secret"}'

# Login
curl -X POST http://localhost:8000/auth/login \
  -H 'Content-Type: application/json' \
  -d '{"email":"you@example.com","password":"secret"}'
# → {"access_token": "eyJ..."}

TOKEN=eyJ...

# Create a project
curl -X POST http://localhost:8000/projects/ \
  -H "Authorization: Bearer $TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"name":"My AI Project"}'

# Save a memory
curl -X POST http://localhost:8000/memory/remember \
  -H "Authorization: Bearer $TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"project_id":"<id>","content":"We decided to use FastAPI for all services."}'

# Recall
curl -X POST http://localhost:8000/memory/recall \
  -H "Authorization: Bearer $TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"project_id":"<id>","query":"what framework are we using?"}'
```

## Python SDK

```python
from brainbridge import BrainBridgeClient
import asyncio

client = BrainBridgeClient(api_key="bb_...")

async def main():
    await client.remember("my-project-id", "We chose PostgreSQL for user data.")
    result = await client.recall("my-project-id", "database choice")
    print(result["context"])

asyncio.run(main())
```

## MCP Server (Claude Code / Cursor / Windsurf)

```bash
cd apps/mcp-server
pip install -e .
export BRAINBRIDGE_API_KEY=bb_...
brainbridge-mcp
```

Add to your MCP client config and you get `remember` + `recall` tools in any MCP session.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).
