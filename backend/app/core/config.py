import os
from dotenv import load_dotenv
from app.core.exceptions import EduVisionError
# Load environment variables
load_dotenv()


class Settings:
    """
    Central configuration for EduVision V2.
    """

    # ==============================
    # Gemini Configuration
    # ==============================
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    GEMINI_MODEL: str = os.getenv("GEMINI_MODEL", "")

    # ==============================
    # Application Configuration
    # ==============================
    APP_NAME: str = "EduVision V2"
    DEBUG: bool = os.getenv("DEBUG", "True").lower() == "true"

    # ==============================
    # Database Configuration
    # ==============================
    CHROMA_DB_PATH: str = os.getenv("CHROMA_DB_PATH", "./database/chroma_db")
    MEMORY_DB_PATH: str = os.getenv("MEMORY_DB_PATH", "./database/memory_db")
    
    EMBEDDING_MODEL = "BAAI/bge-base-en-v1.5"
    VECTOR_DB_PATH="data/vector_db"
    VECTOR_COLLECTION_NAME="knowledge_records"

    KNOWLEDGE_COLLECTION_NAME = "knowledge"

    MEMORY_COLLECTION_NAME = "memory"
    
    RECENT_HISTORY_LIMIT = 5 # Number of recent messages to consider in context
    SERP_API_KEY: str = os.getenv("SERP_API_KEY", "")
    
    YOUTUBE_API_KEY: str = os.getenv("YOUTUBE_API_KEY", "")
    
    GOOGLE_CLIENT_ID: str = os.getenv("GOOGLE_CLIENT_ID", "")
    
    GOOGLE_CLIENT_SECRET: str = os.getenv("GOOGLE_CLIENT_SECRET", "")

    JWT_SECRET = os.getenv("JWT_SECRET")

    if not JWT_SECRET:
        raise ValueError(
            "JWT_SECRET environment variable is required."
        )

    if len(JWT_SECRET) < 32:
        raise ValueError(
            "JWT_SECRET must contain at least 32 characters."
        )
        
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRATION_MINUTES: int = 259200

    ADMIN_EMAILS: list[str] = [
        email.strip().lower()
        for email in os.getenv(
            "ADMIN_EMAILS",
            "",
        ).split(",")
        if email.strip()
    ]
    
    GEMINI_USER_LIMIT: int = int(
        os.getenv("GEMINI_USER_LIMIT")
    )

    YOUTUBE_USER_LIMIT: int = int(
        os.getenv("YOUTUBE_USER_LIMIT")
    )

    PDF_USER_LIMIT: int = int(
    os.getenv("PDF_USER_LIMIT")
)

settings = Settings()

# ==============================
# Configuration Validation
# ==============================
required_settings = {
    "GEMINI_API_KEY": settings.GEMINI_API_KEY,
    "GEMINI_MODEL": settings.GEMINI_MODEL,
    "SERP_API_KEY": settings.SERP_API_KEY,
    "YOUTUBE_API_KEY": settings.YOUTUBE_API_KEY,
    "GOOGLE_CLIENT_ID": settings.GOOGLE_CLIENT_ID,
    "GOOGLE_CLIENT_SECRET": settings.GOOGLE_CLIENT_SECRET,
    "ADMIN_EMAILS": settings.ADMIN_EMAILS
}

missing = [key for key, value in required_settings.items() if not value]

if missing:
    raise EduVisionError(
        f"Missing required environment variables: {', '.join(missing)}",
        status_code=100,
    )