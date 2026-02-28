"""Pydantic models for the app."""
from pydantic import BaseModel
from typing import Optional, List

class SearchRequest(BaseModel):
    """Model for search request."""
    query: str
    limit: int = 15
    start_date: Optional[str] = None
    end_date: Optional[str] = None

class ImageSearchRequest(BaseModel):
    """Model for image search request."""
    limit: int = 10

class SearchResult(BaseModel):
    """Model for search result."""
    file_id: str
    file_name: str
    file_path: str
    similary_score: float
    file_hash: Optional[str] = None
    last_modified: Optional[str] = None
    file_type: Optional[str] = "image"
    page_number: Optional[int] = None
    image_index: Optional[int] = None
    thumbnail: Optional[str] = None
    preview: Optional[str] = None

class SearchResponse(BaseModel):
    """Model for search response."""
    results: List[SearchResult]
    total_results: int
    query_time_ms: float



