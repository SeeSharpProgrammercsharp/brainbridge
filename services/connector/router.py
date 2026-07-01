from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from connectors.chatgpt import ChatGPTConnector
from connectors.claude import ClaudeConnector
from connectors.cursor import CursorConnector

router = APIRouter()

CONNECTORS = {
    "chatgpt": ChatGPTConnector(),
    "claude": ClaudeConnector(),
    "cursor": CursorConnector(),
}


class SaveRequest(BaseModel):
    connector_type: str
    project_id: str
    content: str
    metadata: dict = {}


class LoadRequest(BaseModel):
    connector_type: str
    project_id: str
    query: str


@router.post("/save")
async def save(body: SaveRequest):
    connector = CONNECTORS.get(body.connector_type)
    if not connector:
        raise HTTPException(status_code=400, detail=f"Unknown connector: {body.connector_type}")
    return await connector.save(body.content, body.project_id, body.metadata)


@router.post("/load")
async def load(body: LoadRequest):
    connector = CONNECTORS.get(body.connector_type)
    if not connector:
        raise HTTPException(status_code=400, detail=f"Unknown connector: {body.connector_type}")
    context = await connector.load(body.project_id, body.query)
    return {"context": context}


@router.get("/list")
async def list_connectors():
    return [c.metadata() for c in CONNECTORS.values()]
