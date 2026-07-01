from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
from datetime import datetime, timezone
import uuid

router = APIRouter()


class ProjectCreate(BaseModel):
    name: str
    description: Optional[str] = None
    user_id: str


class SessionCreate(BaseModel):
    title: Optional[str] = None
    connector_type: Optional[str] = None


@router.get("/")
async def list_projects(user_id: str):
    # TODO: db.query(Project).filter_by(user_id=user_id)
    return []


@router.post("/")
async def create_project(body: ProjectCreate):
    now = datetime.now(timezone.utc).isoformat()
    # TODO: persist to db
    return {
        "id": str(uuid.uuid4()),
        "name": body.name,
        "description": body.description,
        "user_id": body.user_id,
        "created_at": now,
        "updated_at": now,
    }


@router.get("/{project_id}")
async def get_project(project_id: str):
    # TODO: db.get(Project, project_id) or 404
    raise HTTPException(status_code=404, detail="Project not found")


@router.delete("/{project_id}")
async def delete_project(project_id: str):
    # TODO: db.delete(Project, project_id)
    return {"status": "deleted"}


@router.get("/{project_id}/sessions")
async def list_sessions(project_id: str):
    # TODO: db.query(Session).filter_by(project_id=project_id)
    return []


@router.post("/{project_id}/sessions")
async def create_session(project_id: str, body: SessionCreate):
    now = datetime.now(timezone.utc).isoformat()
    # TODO: persist to db
    return {
        "id": str(uuid.uuid4()),
        "project_id": project_id,
        "title": body.title,
        "connector_type": body.connector_type,
        "created_at": now,
    }
