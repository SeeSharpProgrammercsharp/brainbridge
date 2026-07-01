from fastapi import APIRouter
from pydantic import BaseModel
import httpx

from config import settings

router = APIRouter()


class SearchRequest(BaseModel):
    project_id: str
    query: str
    limit: int = 10


class PromptBuildRequest(BaseModel):
    project_id: str
    query: str
    max_tokens: int = 2000


@router.post("/search")
async def search(body: SearchRequest):
    """Semantic search across memories for a project."""
    async with httpx.AsyncClient() as client:
        resp = await client.post(
            f"{settings.MEMORY_SERVICE_URL}/recall",
            json={
                "project_id": body.project_id,
                "query": body.query,
                "limit": body.limit,
                "user_id": "internal",
            },
        )
    return resp.json()


@router.post("/build-prompt")
async def build_prompt(body: PromptBuildRequest):
    """Retrieve and compress memories into an LLM-ready context block."""
    async with httpx.AsyncClient() as client:
        resp = await client.post(
            f"{settings.MEMORY_SERVICE_URL}/recall",
            json={
                "project_id": body.project_id,
                "query": body.query,
                "limit": 20,
                "user_id": "internal",
            },
        )
    data = resp.json()
    memories = sorted(data.get("memories", []), key=lambda m: m.get("score", 0), reverse=True)

    parts: list[str] = []
    budget = body.max_tokens * 4  # rough: 4 chars ≈ 1 token
    for m in memories:
        chunk = m["content"]
        if len(chunk) > budget:
            break
        parts.append(chunk)
        budget -= len(chunk)

    return {"context": "\n\n---\n\n".join(parts), "memory_count": len(parts)}
