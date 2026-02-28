"""Health check endpoints."""
from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy"
    }


@router.get("/")
async def root():
    """Root endpoint with API information."""
    return {
        "message": "Vector Image Search API",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": {
            "health": "/health",
            "text_search": "POST /api/search",
            "image_search": "POST /api/search/image"
        }
    }
