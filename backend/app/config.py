"""App Config"""
from pydantic_settings import BaseSettings
from pathlib import Path
from typing import Optional

class Settings(BaseSettings):
    """Application settings."""
    # Embedding and vector database settings
    model_cache_dir: Path = Path(__file__).parent.parent / "data" / "models"
    vector_db_path: Path = Path(__file__).parent.parent / "data" / "vector_db"
    embedding_model_name: str = 'sentence-transformers/clip-ViT-B-32'
    
    # API settings
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    debug: bool = False

settings = Settings()