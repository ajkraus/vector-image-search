"""Download model and cache the CLIP model locally"""
import os
import sys
from pathlib import Path
import requests
from huggingface_hub import configure_http_backend
import logging

logger = logging.getLogger(__name__)

def backend_factory() -> requests.Session:
    session = requests.Session()
    session.verify = False
    return session

configure_http_backend(backend_factory)

model_cache_dir = Path(__file__).parent.parent / "data" / "models"
model_cache_dir.mkdir(parents=True, exist_ok=True)
os.environ['HF_HOME'] = str(model_cache_dir)

try:
    from sentence_transformers import SentenceTransformer
    model = SentenceTransformer(
        'sentence-transformers/clip-ViT-B-32',
        cache_folder=str(model_cache_dir)
    )

    model_files = list(model_cache_dir.rglob('*.bin')) + list(model_cache_dir.rglob('*.safetensors'))

    if model_files:
        logger.info(f"Model files cached at: {[str(f) for f in model_files]}")
    
    else:
        logger.warning("No model files found in cache directory.")

except Exception as e:
    logger.error(f"Error downloading or caching the model: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
