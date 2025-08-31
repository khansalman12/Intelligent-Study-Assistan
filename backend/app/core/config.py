"""
Configuration settings for Intelligent Study Assistant
Environment variables and application settings
"""

import os
from typing import Optional, List

class Settings:
    """Application settings and configuration"""
    
    # Application Settings
    APP_NAME: str = "Intelligent Study Assistant"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"
    
    # API Settings
    API_HOST: str = os.getenv("API_HOST", "0.0.0.0")
    API_PORT: int = int(os.getenv("API_PORT", "8000"))
    
    # AI Model Settings
    OPENAI_API_KEY: Optional[str] = os.getenv("OPENAI_API_KEY")
    USE_LOCAL_LLM: bool = os.getenv("USE_LOCAL_LLM", "true").lower() == "true"
    
    # File Upload Settings
    MAX_FILE_SIZE: int = int(os.getenv("MAX_FILE_SIZE", str(50 * 1024 * 1024)))  # 50MB
    ALLOWED_EXTENSIONS: List[str] = ["pdf", "png", "jpg", "jpeg", "gif", "bmp", "tiff", "doc", "docx", "txt"]
    UPLOAD_PATH: str = os.getenv("UPLOAD_PATH", "./data/uploads")
    
    # Vector Database Settings
    VECTOR_DB_PATH: str = os.getenv("VECTOR_DB_PATH", "./data/vector_store")
    
    # Processing Settings
    CHUNK_SIZE: int = int(os.getenv("CHUNK_SIZE", "1000"))
    CHUNK_OVERLAP: int = int(os.getenv("CHUNK_OVERLAP", "200"))
    MAX_RETRIEVAL_RESULTS: int = int(os.getenv("MAX_RETRIEVAL_RESULTS", "5"))
    MIN_SIMILARITY_THRESHOLD: float = float(os.getenv("MIN_SIMILARITY_THRESHOLD", "0.6"))

# Create global settings instance
settings = Settings()

# Ensure required directories exist
def create_required_directories():
    """Create necessary directories if they don't exist"""
    directories = [
        settings.VECTOR_DB_PATH,
        settings.UPLOAD_PATH,
        "./data/temp",
        "./data/processed",
        "./logs"
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)

# Initialize directories on import
create_required_directories()