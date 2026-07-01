import httpx
from base import BaseConnector
from config import settings


class ChatGPTConnector(BaseConnector):
    connector_type = "chatgpt"

    async def save(self, content: str, project_id: str, metadata: dict) -> dict:
        async with httpx.AsyncClient() as client:
            resp = await client.post(
                f"{settings.MEMORY_SERVICE_URL}/remember",
                json={
                    "project_id": project_id,
                    "content": content,
                    "metadata": {**metadata, "source": self.connector_type},
                    "user_id": metadata.get("user_id", ""),
                },
            )
        return resp.json()

    async def load(self, project_id: str, query: str) -> str:
        async with httpx.AsyncClient() as client:
            resp = await client.post(
                f"{settings.MEMORY_SERVICE_URL}/recall",
                json={"project_id": project_id, "query": query, "user_id": "internal"},
            )
        return resp.json().get("context", "")

    async def sync(self, project_id: str) -> bool:
        return True

    async def detect(self) -> bool:
        return True

    def metadata(self) -> dict:
        return {"type": self.connector_type, "version": "1.0", "available": True}
