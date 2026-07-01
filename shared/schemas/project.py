from pydantic import BaseModel
from typing import Optional, Literal
from datetime import datetime

ConnectorType = Literal[
    "chatgpt", "claude", "gemini", "cursor", "vscode", "cli", "mcp", "rest"
]


class ProjectCreate(BaseModel):
    name: str
    description: Optional[str] = None
    user_id: str


class ProjectResponse(BaseModel):
    id: str
    name: str
    description: Optional[str] = None
    user_id: str
    created_at: datetime
    updated_at: datetime


class SessionCreate(BaseModel):
    project_id: str
    title: Optional[str] = None
    connector_type: Optional[ConnectorType] = None


class SessionResponse(BaseModel):
    id: str
    project_id: str
    title: Optional[str] = None
    connector_type: Optional[str] = None
    created_at: datetime
