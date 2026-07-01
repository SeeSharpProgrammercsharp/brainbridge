# Architecture

## Request flow

```
Client (browser ext / vscode / cli / mcp)
  │
  ▼  POST /memory/remember  |  POST /memory/recall
Gateway API  :8000
  │   auth_middleware → verifies JWT via Auth Service
  │
  ├── Auth Service     :8001   (login, register, JWT, API keys)
  ├── Memory Service   :8002   (wraps Cognee — only place Cognee is referenced)
  ├── Project Service  :8003   (projects, sessions)
  ├── Retrieval Service:8004   (search, prompt builder)
  ├── Context Service  :8005   (entity/relationship extraction from raw content)
  ├── Connector Service:8006   (per-platform connector implementations)
  └── Analytics Service:8007  (event tracking, usage)
```

## Key design rules

1. **Nothing talks to Cognee except `services/memory/orchestrator.py`.**
   Swap that file to replace the memory engine.

2. **Nothing talks to services except the Gateway.**
   Services are internal — no direct client access.

3. **Clients only POST JSON.**
   They collect data and send it. All logic lives in services.

4. **Adding a new AI platform = one new Connector class.**
   Implement `BaseConnector` in `services/connector/connectors/`.
   Register it in `services/connector/router.py`. Done.

## Databases

| Store      | What lives there                           |
|------------|--------------------------------------------|
| PostgreSQL | users, projects, sessions, memories, events|
| Cognee     | knowledge graph, embeddings, relationships |
| Redis      | caching, rate-limit counters (Phase 3)     |
| Blob store | attachments, large files (future)          |
