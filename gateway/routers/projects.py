from fastapi import APIRouter, Request
import httpx

from config import settings

router = APIRouter()


@router.get("/")
async def list_projects(request: Request):
    async with httpx.AsyncClient() as client:
        resp = await client.get(
            f"{settings.PROJECT_SERVICE_URL}/projects",
            params={"user_id": request.state.user["id"]},
        )
    return resp.json()


@router.post("/")
async def create_project(request: Request, body: dict):
    async with httpx.AsyncClient() as client:
        resp = await client.post(
            f"{settings.PROJECT_SERVICE_URL}/projects",
            json={**body, "user_id": request.state.user["id"]},
        )
    return resp.json()


@router.get("/{project_id}")
async def get_project(project_id: str, request: Request):
    async with httpx.AsyncClient() as client:
        resp = await client.get(f"{settings.PROJECT_SERVICE_URL}/projects/{project_id}")
    return resp.json()


@router.delete("/{project_id}")
async def delete_project(project_id: str, request: Request):
    async with httpx.AsyncClient() as client:
        resp = await client.delete(f"{settings.PROJECT_SERVICE_URL}/projects/{project_id}")
    return resp.json()


@router.post("/{project_id}/sessions")
async def create_session(project_id: str, request: Request, body: dict):
    async with httpx.AsyncClient() as client:
        resp = await client.post(
            f"{settings.PROJECT_SERVICE_URL}/projects/{project_id}/sessions",
            json=body,
        )
    return resp.json()


@router.get("/{project_id}/sessions")
async def list_sessions(project_id: str, request: Request):
    async with httpx.AsyncClient() as client:
        resp = await client.get(
            f"{settings.PROJECT_SERVICE_URL}/projects/{project_id}/sessions",
        )
    return resp.json()
