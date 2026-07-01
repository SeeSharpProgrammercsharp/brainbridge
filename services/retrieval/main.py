from fastapi import FastAPI
from router import router

app = FastAPI(title="BrainBridge Retrieval Service", version="0.1.0")
app.include_router(router)


@app.get("/health")
async def health():
    return {"status": "ok", "service": "retrieval"}
