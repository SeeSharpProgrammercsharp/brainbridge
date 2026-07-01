from fastapi import Request
from fastapi.responses import JSONResponse
import httpx

from config import settings

SKIP_AUTH = {"/health", "/auth/login", "/auth/register"}


async def auth_middleware(request: Request, call_next):
    if request.url.path in SKIP_AUTH:
        return await call_next(request)

    auth_header = request.headers.get("Authorization", "")
    if not auth_header.startswith("Bearer "):
        return JSONResponse({"detail": "Missing authorization header"}, status_code=401)

    token = auth_header.removeprefix("Bearer ").strip()
    try:
        async with httpx.AsyncClient(timeout=5) as client:
            resp = await client.post(
                f"{settings.AUTH_SERVICE_URL}/verify",
                json={"token": token},
            )
        if resp.status_code != 200:
            return JSONResponse({"detail": "Invalid token"}, status_code=401)
        request.state.user = resp.json()
    except Exception:
        return JSONResponse({"detail": "Authentication service unavailable"}, status_code=503)

    return await call_next(request)
