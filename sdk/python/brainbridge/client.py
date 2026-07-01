from typing import Optional
import httpx


class BrainBridgeClient:
    def __init__(self, api_key: str, base_url: str = "http://localhost:8000"):
        self._base = base_url.rstrip("/")
        self._headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        }

    # ── Async API ──────────────────────────────────────────────────────

    async def remember(
        self,
        project_id: str,
        content: str,
        session_id: Optional[str] = None,
        metadata: dict = {},
    ) -> dict:
        async with httpx.AsyncClient() as c:
            resp = await c.post(
                f"{self._base}/memory/remember",
                headers=self._headers,
                json={"project_id": project_id, "session_id": session_id,
                      "content": content, "metadata": metadata},
            )
        return resp.json()

    async def recall(self, project_id: str, query: str, limit: int = 10) -> dict:
        async with httpx.AsyncClient() as c:
            resp = await c.post(
                f"{self._base}/memory/recall",
                headers=self._headers,
                json={"project_id": project_id, "query": query, "limit": limit},
            )
        return resp.json()

    async def forget(self, memory_id: str) -> dict:
        async with httpx.AsyncClient() as c:
            resp = await c.delete(
                f"{self._base}/memory/{memory_id}",
                headers=self._headers,
            )
        return resp.json()

    async def create_project(self, name: str, description: Optional[str] = None) -> dict:
        async with httpx.AsyncClient() as c:
            resp = await c.post(
                f"{self._base}/projects/",
                headers=self._headers,
                json={"name": name, "description": description},
            )
        return resp.json()

    async def list_projects(self) -> list:
        async with httpx.AsyncClient() as c:
            resp = await c.get(f"{self._base}/projects/", headers=self._headers)
        return resp.json()

    # ── Sync convenience wrappers ──────────────────────────────────────

    def remember_sync(self, project_id: str, content: str, **kwargs) -> dict:
        import asyncio
        return asyncio.run(self.remember(project_id, content, **kwargs))

    def recall_sync(self, project_id: str, query: str, **kwargs) -> dict:
        import asyncio
        return asyncio.run(self.recall(project_id, query, **kwargs))
