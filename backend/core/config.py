from __future__ import annotations

import os
from dataclasses import dataclass
from functools import lru_cache
from dotenv import load_dotenv


load_dotenv()


@dataclass(frozen=True)
class Settings:
    app_name: str
    database_url: str
    direct_url: str | None
    supabase_url: str | None
    supabase_anon_key: str | None
    supabase_service_role_key: str | None
    ai_provider: str
    ollama_base_url: str
    ollama_model: str
    google_ai_api_key: str | None
    google_ai_model: str
    rate_limit_per_minute: int


@lru_cache
def get_settings() -> Settings:
    return Settings(
        app_name=os.getenv("APP_NAME", "Echoes of History API"),
        database_url=os.getenv("DATABASE_URL", "postgresql://localhost/echoes_history"),
        direct_url=os.getenv("DIRECT_URL"),
        supabase_url=(os.getenv("SUPABASE_URL") or "").removesuffix("/rest/v1/").rstrip("/") or None,
        supabase_anon_key=os.getenv("SUPABASE_ANON_KEY"),
        supabase_service_role_key=os.getenv("SUPABASE_SERVICE_ROLE_KEY"),
        ai_provider=os.getenv("AI_PROVIDER", "ollama"),
        ollama_base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
        ollama_model=os.getenv("OLLAMA_MODEL", "gemma4:e2b"),
        google_ai_api_key=os.getenv("GOOGLE_AI_API_KEY") or os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY"),
        google_ai_model=os.getenv("GOOGLE_AI_MODEL", "gemma-4-26b-a4b-it"),
        rate_limit_per_minute=int(os.getenv("RATE_LIMIT_PER_MINUTE", "120")),
    )
