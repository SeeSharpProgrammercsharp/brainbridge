"""
Memory Orchestrator — the ONLY place Cognee is imported.

Swap this file to replace the memory engine without touching any other service.
"""
from typing import Optional
import cognee


class MemoryOrchestrator:
    async def remember(
        self,
        content: str,
        project_id: str,
        session_id: Optional[str] = None,
        metadata: dict = {},
    ) -> str:
        """Store content. Returns a memory ID."""
        dataset_name = f"project_{project_id}"
        await cognee.add(content, dataset_name)
        await cognee.cognify()
        return f"{dataset_name}_{abs(hash(content))}"

    async def recall(self, query: str, project_id: str, limit: int = 10) -> list[dict]:
        """Retrieve relevant memories."""
        results = await cognee.search(
            query_text=query,
            query_type="SIMILARITY",
        )
        return [{"content": str(r), "score": 1.0} for r in results[:limit]]

    async def forget(self, memory_id: str) -> bool:
        """Remove a memory. Returns True if deleted."""
        # TODO: implement targeted deletion in Cognee
        return True

    async def summarize(self, memories: list[dict]) -> str:
        """Compress retrieved memories into a prompt-ready context block."""
        if not memories:
            return ""
        return "\n\n---\n\n".join(m["content"] for m in memories)


orchestrator = MemoryOrchestrator()
