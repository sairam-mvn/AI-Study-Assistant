# app/core.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    openai_api_key: str
    openai_model: str = "gpt-4o-mini"
    embedding_model: str = "text-embedding-3-small"
    port: int = 8000

    model_config = {
        "env_file": ".env",   # points to your .env file
        "env_file_encoding": "utf-8",
    }

settings = Settings()
