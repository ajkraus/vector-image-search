"""Search endpoints for vector image search."""
from fastapi import APIRouter, UploadFile, File, HTTPException, Query
from PIL import Image
from io import BytesIO
import time
import logging
from datetime import datetime

from app.config import settings
from app.core.embeddings import EmbeddingModel
from app.core.vector_db import VectorDB
from app.schemas.models import SearchRequest, SearchResponse, SearchResult

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api", tags=["search"])

# Global instances (will be set by main.py)
embedding_model: EmbeddingModel = None
vector_db: VectorDB = None


def set_dependencies(model: EmbeddingModel, db: VectorDB):
    """Set the embedding model and vector database instances."""
    global embedding_model, vector_db
    embedding_model = model
    vector_db = db


def convert_search_results(search_results) -> list[SearchResult]:
    """Convert search results from database to SearchResult objects."""
    results = []
    for result in search_results:
        metadata = result.get('metadata', {})
        
        # Convert modified_at timestamp to ISO format string if it exists
        last_modified = None
        if metadata.get('modified_at'):
            try:
                timestamp = float(metadata.get('modified_at'))
                last_modified = datetime.fromtimestamp(timestamp).isoformat()
            except (ValueError, TypeError):
                last_modified = str(metadata.get('modified_at'))
        
        search_result = SearchResult(
            file_id=result['id'],
            file_name=metadata.get('file_name', 'Unknown'),
            file_path=metadata.get('file_path', ''),
            similary_score=result.get('similarity', 0.0),
            file_hash=metadata.get('file_hash'),
            last_modified=last_modified,
            file_type=metadata.get('format', 'image'),
            page_number=metadata.get('page_number'),
            image_index=metadata.get('image_index'),
            thumbnail=metadata.get('thumbnail'),
            preview=metadata.get('preview')
        )
        results.append(search_result)
    return results


@router.post("/search", response_model=SearchResponse)
async def search_text(request: SearchRequest):
    """
    Search for images using a text query.
    
    Args:
        request: SearchRequest containing the query text and optional limit
    
    Returns:
        SearchResponse with results containing filename, thumbnail, and similarity score
    """
    try:
        if not request.query or not request.query.strip():
            raise HTTPException(status_code=400, detail="Query cannot be empty")
        
        if embedding_model is None or vector_db is None:
            raise HTTPException(status_code=503, detail="Service not initialized")
        
        # Validate and constrain limit
        limit = max(1, min(request.limit, 100)) if request.limit else 15
        
        start_time = time.time()
        
        # Encode the query text
        logger.info(f"Encoding text query: {request.query}")
        query_embedding = embedding_model.encode_text(request.query)
        
        # Search the vector database
        logger.info(f"Searching vector DB with query: {request.query}")
        search_results = vector_db.search(
            embedding=query_embedding.tolist(),
            limit=limit,
            start_date=request.start_date,
            end_date=request.end_date
        )
        
        # Convert results to SearchResult objects
        results = convert_search_results(search_results)
        
        query_time_ms = (time.time() - start_time) * 1000
        
        logger.info(f"Search completed in {query_time_ms:.2f}ms, found {len(results)} results")
        
        return SearchResponse(
            results=results,
            total_results=len(results),
            query_time_ms=query_time_ms
        )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error during text search: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/search/image", response_model=SearchResponse)
async def search_image(file: UploadFile = File(...), limit: int = Query(15, ge=1, le=100)):
    """
    Search for similar images using an image file.
    
    Args:
        file: Image file to search with (JPG, PNG, etc.)
        limit: Maximum number of results to return (default: 15, max: 100)
    
    Returns:
        SearchResponse with similar images containing filename, thumbnail, and similarity score
    """
    try:
        # Validate file type
        if not file.content_type or not file.content_type.startswith('image/'):
            raise HTTPException(status_code=400, detail="File must be an image")
        
        if embedding_model is None or vector_db is None:
            raise HTTPException(status_code=503, detail="Service not initialized")
        
        start_time = time.time()
        
        # Read and process the image
        logger.info(f"Processing uploaded image: {file.filename}")
        image_data = await file.read()
        image = Image.open(BytesIO(image_data)).convert('RGB')
        
        # Encode the image
        logger.info("Encoding uploaded image")
        query_embedding = embedding_model.encode_image(image)
        
        # Search the vector database
        logger.info("Searching vector DB with image")
        search_results = vector_db.search(
            embedding=query_embedding.tolist(),
            limit=limit
        )
        
        # Convert results to SearchResult objects
        results = convert_search_results(search_results)
        
        query_time_ms = (time.time() - start_time) * 1000
        
        logger.info(f"Image search completed in {query_time_ms:.2f}ms, found {len(results)} results")
        
        return SearchResponse(
            results=results,
            total_results=len(results),
            query_time_ms=query_time_ms
        )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error during image search: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))
