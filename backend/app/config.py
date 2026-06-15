# ============================================
# AEGIS LAUNCH INTELLIGENCE
# Configuration System
# ============================================
# Centralized settings loaded from environment
# variables and .env file. Uses pydantic-settings
# for type-safe configuration with validation.
# ============================================

from pathlib import Path
from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field


# Project root directory (aegis/backend/)
BASE_DIR = Path(__file__).resolve().parent.parent

# Data directories
DATA_DIR = BASE_DIR.parent / "data"
FAISS_DIR = DATA_DIR / "faiss"
LOGS_DIR = DATA_DIR / "logs"
MODELS_DIR = DATA_DIR / "models"


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.
    
    Priority order:
    1. Environment variables
    2. .env file
    3. Default values defined here
    """
    
    model_config = SettingsConfigDict(
        env_file=str(BASE_DIR / ".env"),
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )
    
    # ── Application ──────────────────────────────
    app_name: str = Field(default="aegis-launch-intelligence")
    app_env: str = Field(default="development")
    app_debug: bool = Field(default=True)
    app_host: str = Field(default="0.0.0.0")
    app_port: int = Field(default=8000)
    app_log_level: str = Field(default="DEBUG")
    
    # ── PostgreSQL ───────────────────────────────
    postgres_host: str = Field(default="localhost")
    postgres_port: int = Field(default=5432)
    postgres_user: str = Field(default="aegis")
    postgres_password: str = Field(default="aegis_secure_password")
    postgres_db: str = Field(default="aegis_db")
    
    @property
    def database_url(self) -> str:
        """Async PostgreSQL connection string."""
        return (
            f"postgresql+asyncpg://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )
    
    @property
    def database_url_sync(self) -> str:
        """Sync PostgreSQL connection string (for Alembic migrations)."""
        return (
            f"postgresql://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )
    
    # ── Redis ────────────────────────────────────
    redis_host: str = Field(default="localhost")
    redis_port: int = Field(default=6379)
    redis_db: int = Field(default=0)
    redis_password: str = Field(default="")
    
    @property
    def redis_url(self) -> str:
        """Redis connection string."""
        if self.redis_password:
            return f"redis://:{self.redis_password}@{self.redis_host}:{self.redis_port}/{self.redis_db}"
        return f"redis://{self.redis_host}:{self.redis_port}/{self.redis_db}"
    
    # ── Ollama (AI) ──────────────────────────────
    ollama_base_url: str = Field(default="http://localhost:11434")
    ollama_model: str = Field(default="qwen3:4b")
    
    # ── Scheduler ────────────────────────────────
    scheduler_enabled: bool = Field(default=True)
    
    # ── API Rate Limits ──────────────────────────
    rate_limit_default: int = Field(default=60)
    rate_limit_window: int = Field(default=60)
    
    @property
    def is_development(self) -> bool:
        return self.app_env == "development"
    
    @property
    def is_production(self) -> bool:
        return self.app_env == "production"


@lru_cache()
def get_settings() -> Settings:
    """
    Get cached application settings.
    Settings are loaded once and reused across the application.
    """
    return Settings()
