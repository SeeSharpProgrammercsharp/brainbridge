from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Optional, Dict, Any

from orchestrator import orchestrator

router = APIRouter()


class RememberRequest(BaseModel):
    project_id: str
    session_id: Optional[str] = None
    content: str
    metadata: Dict[str, Any] = Field(default_factory=dict)
    user_id: str


class RecallRequest(BaseModel):
    project_id: str
    query: str
    limit: int = 10
    user_id: str


@router.post("/remember")
async def remember(body: RememberRequest):
    memory_id = await orchestrator.remember(
        content=body.content,
        project_id=body.project_id,
        session_id=body.session_id,
        metadata=body.metadata,
    )
    return {"id": memory_id, "status": "stored"}


@router.post("/recall")
async def recall(body: RecallRequest):
    memories = await orchestrator.recall(
        query=body.query,
        project_id=body.project_id,
        limit=body.limit,
    )
    context = await orchestrator.summarize(memories)
    return {"memories": memories, "context": context}


@router.delete("/{memory_id}")
async def forget(memory_id: str, user_id: str):
    deleted = await orchestrator.forget(memory_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Memory not found")
    return {"status": "deleted", "id": memory_id}
