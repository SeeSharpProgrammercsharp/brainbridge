from fastapi import APIRouter
import httpx

from config import settings

router = APIRouter()


@router.post("/register")
async def register(body: dict):
    async with httpx.AsyncClient() as client:
        resp = await client.post(f"{settings.AUTH_SERVICE_URL}/register", json=body)
    return resp.json()


@router.post("/login")
async def login(body: dict):
    async with httpx.AsyncClient() as client:
        resp = await client.post(f"{settings.AUTH_SERVICE_URL}/login", json=body)
    return resp.json()


@router.post("/api-key")
async def create_api_key(body: dict):
    async with httpx.AsyncClient() as client:
        resp = await client.post(f"{settings.AUTH_SERVICE_URL}/api-key", json=body)
    return resp.json()
