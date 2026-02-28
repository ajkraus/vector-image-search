"""API routes."""
from app.api.health import router as health_router
from app.api.search import router as search_router, set_dependencies

__all__ = ["health_router", "search_router", "set_dependencies"]
