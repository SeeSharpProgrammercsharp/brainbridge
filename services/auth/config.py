from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    PORT: int = 8001
    SECRET_KEY: str = "change-me-in-production"
    DATABASE_URL: str = "postgresql+asyncpg://brainbridge:brainbridge@localhost:5432/brainbridge"

    class Config:
        env_file = ".env"


settings = Settings()
