from fastapi import APIRouter, Request
import httpx

from config import settings

router = APIRouter()


@router.post("/remember")
async def remember(request: Request, body: dict):
    async with httpx.AsyncClient() as client:
        resp = await client.post(
            f"{settings.MEMORY_SERVICE_URL}/remember",
            json={**body, "user_id": request.state.user["id"]},
        )
    return resp.json()


@router.post("/recall")
async def recall(request: Request, body: dict):
    async with httpx.AsyncClient() as client:
        resp = await client.post(
            f"{settings.MEMORY_SERVICE_URL}/recall",
            json={**body, "user_id": request.state.user["id"]},
        )
    return resp.json()


@router.delete("/{memory_id}")
async def forget(memory_id: str, request: Request):
    async with httpx.AsyncClient() as client:
        resp = await client.delete(
            f"{settings.MEMORY_SERVICE_URL}/{memory_id}",
            params={"user_id": request.state.user["id"]},
        )
    return resp.json()
