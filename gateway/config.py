from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    APP_NAME: str = "BrainBridge Gateway"
    SECRET_KEY: str = "change-me-in-production"
    ALLOWED_ORIGINS: List[str] = ["*"]

    AUTH_SERVICE_URL: str = "http://localhost:8001"
    MEMORY_SERVICE_URL: str = "http://localhost:8002"
    PROJECT_SERVICE_URL: str = "http://localhost:8003"
    RETRIEVAL_SERVICE_URL: str = "http://localhost:8004"
    CONTEXT_SERVICE_URL: str = "http://localhost:8005"
    CONNECTOR_SERVICE_URL: str = "http://localhost:8006"
    ANALYTICS_SERVICE_URL: str = "http://localhost:8007"

    class Config:
        env_file = ".env"


settings = Settings()
