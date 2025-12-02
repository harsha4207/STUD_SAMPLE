from functools import lru_cache
import os
from pydantic import BaseModel


class Settings(BaseModel):
    database_url: str = os.getenv(
        "DATABASE_URL", "sqlite+aiosqlite:///./studx.db"
    )
    jwt_secret: str = os.getenv("JWT_SECRET", "change-me")
    jwt_refresh_secret: str = os.getenv("JWT_REFRESH_SECRET", "change-me-refresh")
    access_token_expire_minutes: int = int(
        os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30")
    )
    refresh_token_expire_minutes: int = int(
        os.getenv("REFRESH_TOKEN_EXPIRE_MINUTES", "4320")
    )
    seating_secret: str = os.getenv("SEATING_SECRET", "super-secret")
    n8n_base_url: str = os.getenv("N8N_BASE_URL", "http://localhost:5678")
    pdf_storage_path: str = os.getenv("PDF_STORAGE_PATH", "/tmp/studx_pdfs")
    learn_agent_fallback: str = os.getenv(
        "LEARN_AGENT_FALLBACK", "Refer to STUDX_FULL_DOC."
    )


@lru_cache
def get_settings() -> Settings:
    settings = Settings()
    os.makedirs(settings.pdf_storage_path, exist_ok=True)
    return settings
