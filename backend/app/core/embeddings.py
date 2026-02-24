"""Embedding model management"""
import torch
import os
from pathlib import Path
from sentence_transformers import SentenceTransformer
from typing import List
import numpy as np
from app.config import Settings

settings = Settings()

if 'HF_HOME' not in os.environ:
    os.environ['HF_HOME'] = str(settings.model_cache_dir)

class EmbeddingModel:
    """Class to manage embedding models."""
    def __init__(self, model_name: str = 'all-MiniLM-L6-v2'):
        self.model_name = model_name
        self.device = 'cuda' if torch.cuda.is_available() else 'cpu'
        self.model = SentenceTransformer(model_name, device=self.device)

    def encode_text(self, text: str) -> np.ndarray:
        """Encode a list of texts into embeddings."""
        embedding = self.model.encode(text, convert_to_numpy=True)
        norm = np.linalg.norm(embedding)
        if norm > 0:
            embedding = embedding / norm
        return embedding
    
    def encode_image(self, image) -> np.ndarray:
        """Encode an image into an embedding."""
        from PIL import Image
        # Handle both file paths and PIL image objects
        if isinstance(image, str):
            image = Image.open(image).convert('RGB')
        else:
            image = image if image.mode == 'RGB' else image.convert('RGB')
        
        embedding = self.model.encode(image, convert_to_numpy=True)
        norm = np.linalg.norm(embedding)
        if norm > 0:
            embedding = embedding / norm
        return embedding
    