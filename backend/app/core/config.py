from pathlib import Path
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application configuration using environment variables."""
    
    # OpenAI Configuration
    openai_api_key: str = "<api_key>"
    openai_model: str = "gpt-4.1-mini"
    
    # Server Configuration
    server_host: str = "0.0.0.0"
    server_port: int = 8000
    debug: bool = True
    
    # RAG Configuration
    rag_enabled: bool = True
    top_k_documents: int = 3
    similarity_threshold: float = 0.3
    
    # Frontend Configuration
    frontend_url: str = "http://localhost:8001"
    
    class Config:
        env_file = str(Path(__file__).resolve().parents[2] / ".env")
        env_file_encoding = "utf-8"
        case_sensitive = False


settings = Settings()
