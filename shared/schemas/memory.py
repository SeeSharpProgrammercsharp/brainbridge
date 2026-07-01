from pydantic import BaseModel, Field
from typing import Optional, Dict, Any, List
from datetime import datetime


class RememberRequest(BaseModel):
    project_id: str
    session_id: Optional[str] = None
    content: str
    metadata: Dict[str, Any] = Field(default_factory=dict)


class RecallRequest(BaseModel):
    project_id: str
    query: str
    limit: int = 10


class MemoryResponse(BaseModel):
    id: str
    project_id: str
    session_id: Optional[str] = None
    content: str
    metadata: Dict[str, Any] = {}
    created_at: datetime


class RecallResponse(BaseModel):
    memories: List[Dict[str, Any]]
    context: str
