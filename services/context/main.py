from fastapi import FastAPI
from processor import router

app = FastAPI(title="BrainBridge Context Service", version="0.1.0")
app.include_router(router)


@app.get("/health")
async def health():
    return {"status": "ok", "service": "context"}
