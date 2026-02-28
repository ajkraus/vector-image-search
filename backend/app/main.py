"""FastAPI application for vector image search."""
import os
# Set offline mode to prevent HTTP requests to HuggingFace Hub
os.environ['HF_HUB_OFFLINE'] = '1'
os.environ['TRANSFORMERS_OFFLINE'] = '1'

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging

from app.config import settings
from app.core.embeddings import EmbeddingModel
from app.core.vector_db import VectorDB
from app.api import health_router, search_router, set_dependencies

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage application startup and shutdown."""
    # Startup
    try:
        logger.info("Initializing embedding model...")
        embedding_model = EmbeddingModel(model_name=settings.embedding_model_name)
        
        logger.info("Initializing vector database...")
        vector_db = VectorDB(db_path=settings.vector_db_path)
        
        # Set dependencies for route handlers
        set_dependencies(embedding_model, vector_db)
        
        logger.info("✓ Application initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize application: {e}")
        raise
    
    yield
    
    # Shutdown
    logger.info("Application shutting down...")


# Initialize FastAPI app
app = FastAPI(
    title="Vector Image Search API",
    description="Search images using vector embeddings",
    version="1.0.0",
    lifespan=lifespan
)

# Add CORS middleware for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify allowed origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Include routers
app.include_router(health_router)
app.include_router(search_router)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app,
        host=settings.api_host,
        port=settings.api_port,
        reload=settings.debug
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app,
        host=settings.api_host,
        port=settings.api_port,
        reload=settings.debug
    )
