from datetime import datetime, timezone
from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class EventRequest(BaseModel):
    event_type: str
    user_id: str
    project_id: str = ""
    metadata: dict = {}


@router.post("/event")
async def track_event(body: EventRequest):
    # TODO: persist to postgres events table
    print(f"[EVENT] {body.event_type} user={body.user_id} at {datetime.now(timezone.utc)}")
    return {"status": "tracked"}


@router.get("/usage/{user_id}")
async def get_usage(user_id: str):
    # TODO: query from postgres
    return {
        "user_id": user_id,
        "memories_created": 0,
        "recalls": 0,
        "projects": 0,
    }
