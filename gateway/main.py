from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.base import BaseHTTPMiddleware

from config import settings
from middleware.auth import auth_middleware
from routers import auth, memory, projects


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield


app = FastAPI(
    title="BrainBridge Gateway",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.add_middleware(BaseHTTPMiddleware, dispatch=auth_middleware)

app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(memory.router, prefix="/memory", tags=["memory"])
app.include_router(projects.router, prefix="/projects", tags=["projects"])


@app.get("/health")
async def health():
    return {"status": "ok", "service": "gateway", "version": "0.1.0"}
