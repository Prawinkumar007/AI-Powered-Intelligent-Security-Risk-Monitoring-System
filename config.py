from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    # App
    APP_NAME: str = "AI Agent Security Firewall"
    DEBUG: bool = False

    # JWT
    JWT_SECRET_KEY: str = ""
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRE_MINUTES: int = 60

    # Database
    DATABASE_URL: str = ""

    # DB Pooling (SQLAlchemy)
    DB_POOL_SIZE: int = 5
    DB_MAX_OVERFLOW: int = 10
    DB_POOL_RECYCLE_SECONDS: int = 1800
    DB_POOL_TIMEOUT_SECONDS: int = 30

    # Query safety
    DB_STATEMENT_TIMEOUT_MS: int = 5000
    MAX_RESULT_ROWS: int = 500

    # AI
    GOOGLE_API_KEY: str = ""

    # Groq (harmfulness classifier)
    GROQ_API_KEY: str = ""
    GROQ_MODEL: str = "llama-3.1-8b-instant"
    GROQ_BASE_URL: str = "https://api.groq.com/openai/v1"

    # Enterprise Zero Trust toggles
    GROQ_ENFORCE_BLOCK_HIGH: bool = True
    GROQ_ENFORCE_ESCALATE_MEDIUM: bool = True
    UNKNOWN_ACTION_DEFAULT_DECISION: str = "BLOCKED"  # BLOCKED or REQUIRES_APPROVAL
    GROQ_CONFIDENCE_THRESHOLD: float = 0.85
    ALLOW_UNKNOWN_IF_GROQ_LOW: bool = True

    # Security Policies
    MAX_PAYMENT_AMOUNT: float = 20000.0
    APPROVAL_THRESHOLD: float = 10000.0
    ALLOWED_DB_TABLES: list = ["sales"]
    BLOCKED_SQL_KEYWORDS: list = ["DROP", "DELETE", "ALTER", "TRUNCATE", "INSERT", "UPDATE"]
    ALLOWED_EMAIL_DOMAINS: list = ["company.com", "partner.com"]
    MAX_REQUESTS_PER_MINUTE: int = 10

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        extra = "ignore"

@lru_cache
def get_settings():
    return Settings()

settings = get_settings()
