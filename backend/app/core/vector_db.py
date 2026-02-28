"""Vector database management."""
# Use pysqlite3-binary for SQLite >= 3.35.0 support (required by ChromaDB)
import sys
from pysqlite3 import dbapi2 as sqlite3
sys.modules['sqlite3'] = sqlite3

import chromadb
from chromadb.config import Settings
from pathlib import Path
from typing import Dict, List, Optional, Tuple
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

class VectorDB:
    """Class to manage the vector database."""
    def __init__(self, db_path: str = 'vector_db'):
       self.db_path = db_path
       self.db_path.mkdir(parents=True, exist_ok=True)
       self.client = chromadb.PersistentClient(
            path=str(self.db_path),
            settings=Settings(
                anonymized_telemetry=False,
                allow_reset=True,
            )
       )

       self.collection = self.client.get_or_create_collection(name='file_embeddings', metadata={"hnsw:space": "cosine"})
    
    def add_image(self, file_id: str, file_name: str, embedding: List[float], metadata: Optional[Dict] = None):
        """Add an image embedding to the database."""
        try:
            self.collection.add(
                ids=[file_id],
                embeddings=[embedding],
                metadatas=[metadata or {}],
                documents=[file_name]
            )
            logger.info(f"Added embedding for file_id: {file_id}")
        except Exception as e:
            logger.error(f"Error adding embedding for file_id {file_id}: {e}")
    
    def add_images(self, ids: List[str], documents: List[str], embeddings: List[List[float]], metadatas: List[Dict]):
        """Add multiple image embeddings to the database."""
        try:
            self.collection.add(
                ids=ids,
                embeddings=embeddings,
                metadatas=metadatas,
                documents=documents
            )
            logger.info(f"Added {len(ids)} embeddings to the database")
        except Exception as e:
            logger.error(f"Error adding embeddings: {e}")
    
    def delete_image(self, file_id: str) -> bool:
        """Delete an image embedding from the database."""
        try:
            self.collection.delete(ids=[file_id])
            logger.info(f"Deleted embedding for file_id: {file_id}")
            return True
        except Exception as e:
            logger.error(f"Error deleting embedding for file_id {file_id}: {e}")
            return False
    
    def get_image(self, file_id: str) -> Optional[Dict]:
        """Get metadata for a specific image."""
        try:
            result = self.collection.get(ids=[file_id])
            if result and result['ids']:
                return {
                    'id': result['ids'][0],
                    'document': result['documents'][0] if result['documents'] else None,
                    'metadata': result['metadatas'][0] if result['metadatas'] else {}
                }
            return None
        except Exception as e:
            logger.error(f"Error retrieving image metadata for file_id {file_id}: {e}")
            return None
    
    def get_images_by_ids(self, file_ids: List[str]) -> List[Dict]:
        """Get metadata for multiple images."""
        try:
            result = self.collection.get(ids=file_ids)
            images = []
            for i, file_id in enumerate(result['ids']):
                images.append({
                    'id': file_id,
                    'document': result['documents'][i] if result['documents'] else None,
                    'metadata': result['metadatas'][i] if result['metadatas'] else {}
                })
            return images
        except Exception as e:
            logger.error(f"Error retrieving image metadata: {e}")
            return []
    
    def search(self, embedding: List[float], limit: int = 10, 
               start_date: Optional[str] = None, end_date: Optional[str] = None) -> List[Dict]:
        """
        Search the vector database for similar images.
        
        Args:
            embedding: Query embedding vector
            limit: Maximum number of results to return
            start_date: Filter results by minimum creation date (ISO format)
            end_date: Filter results by maximum creation date (ISO format)
            
        Returns:
            List of search results with metadata
        """
        try:
            # Parse dates if provided
            start_timestamp = None
            end_timestamp = None
            
            if start_date:
                try:
                    start_timestamp = datetime.fromisoformat(start_date).timestamp()
                except ValueError:
                    logger.warning(f"Invalid start_date format: {start_date}")
            
            if end_date:
                try:
                    end_timestamp = datetime.fromisoformat(end_date).timestamp()
                except ValueError:
                    logger.warning(f"Invalid end_date format: {end_date}")
            
            # Query the collection
            results = self.collection.query(
                query_embeddings=[embedding],
                n_results=limit,
                include=['embeddings', 'documents', 'metadatas', 'distances']
            )
            
            if not results or not results['ids'] or not results['ids'][0]:
                return []
            
            # Process results
            search_results = []
            for i, file_id in enumerate(results['ids'][0]):
                metadata = results['metadatas'][0][i] if results['metadatas'][0] else {}
                
                # Check date filters if provided
                if start_date or end_date:
                    created_at = metadata.get('created_at')
                    if created_at:
                        try:
                            created_timestamp = datetime.fromisoformat(created_at).timestamp()
                            
                            if start_timestamp and created_timestamp < start_timestamp:
                                continue
                            if end_timestamp and created_timestamp > end_timestamp:
                                continue
                        except ValueError:
                            logger.warning(f"Invalid created_at format in metadata: {created_at}")
                
                # Calculate similarity score (1 - distance for cosine similarity)
                distance = results['distances'][0][i] if results['distances'][0] else None
                similarity = 1 - distance if distance is not None else None
                
                search_results.append({
                    'id': file_id,
                    'document': results['documents'][0][i] if results['documents'][0] else None,
                    'metadata': metadata,
                    'similarity': similarity,
                    'distance': distance
                })
            
            logger.info(f"Search returned {len(search_results)} results")
            return search_results
        except Exception as e:
            logger.error(f"Error searching database: {e}")
            return []
    