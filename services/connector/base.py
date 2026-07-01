from abc import ABC, abstractmethod


class BaseConnector(ABC):
    """
    All AI-platform connectors implement this interface.
    Adding a new platform = create a subclass, register in router.py. Nothing else changes.
    """

    connector_type: str = "base"

    @abstractmethod
    async def save(self, content: str, project_id: str, metadata: dict) -> dict:
        """Push content to the memory service."""
        ...

    @abstractmethod
    async def load(self, project_id: str, query: str) -> str:
        """Pull relevant context from the memory service."""
        ...

    @abstractmethod
    async def sync(self, project_id: str) -> bool:
        """Sync local state with the memory service."""
        ...

    @abstractmethod
    async def detect(self) -> bool:
        """Return True if this connector's platform is available."""
        ...

    @abstractmethod
    def metadata(self) -> dict:
        """Return connector metadata dict."""
        ...
