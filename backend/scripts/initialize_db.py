""""Initialize the database from local directory."""
import sys
# Use pysqlite3-binary for SQLite >= 3.35.0 support (required by ChromaDB)
from pysqlite3 import dbapi2 as sqlite3
sys.modules['sqlite3'] = sqlite3

import os
# Set offline mode to prevent HTTP requests to HuggingFace Hub
os.environ['HF_HUB_OFFLINE'] = '1'
os.environ['TRANSFORMERS_OFFLINE'] = '1'

from pathlib import Path
from datetime import datetime
import hashlib
from PIL import Image
import argparse
import base64
from io import BytesIO
import pypdf
import fitz
import tempfile
import numpy as np
import cv2
import time
import logging

logger = logging.getLogger(__name__)

model_cache_dir = Path(__file__).parent.parent / "data" / "models"
os.environ['HF_HOME'] = str(model_cache_dir)

sys.path.insert(0, str(Path(__file__).parent.parent))

from app.core.embeddings import EmbeddingModel
from app.core.vector_db import VectorDB
from app.config import settings

def generate_file_hash(file_path: Path) -> str:
    """Generate a unique hash for a file based on its content."""
    hasher = hashlib.sha256()
    with file_path.open('rb') as f:
        while chunk := f.read(8192):
            hasher.update(chunk)
    return hasher.hexdigest()

def generate_thumbnail(image_path: Path, size=(224, 224)) -> str:
    """Generate a thumbnail for an image and return it as a base64 string."""
    with Image.open(image_path) as img:
        img.thumbnail(size)

        # Convert to RGB if necessary
        if img.mode in ('RGBA', 'LA'):
            background = Image.new('RGB', img.size, (255, 255, 255))
            background.paste(img, mask=img.split()[3])  # 3 is the alpha channel
            img = background
        
        buffer = BytesIO()
        img.save(buffer, format='JPEG')
        buffer.seek(0)

        thumbnail_b64 = base64.b64encode(buffer.getvalue()).decode('utf-8')
    return f"data:image/jpeg;base64,{thumbnail_b64}"

def get_image_metadata(file_path: Path) -> dict:
    """Extract metadata from a file."""
    try:
        stat = file_path.stat()

        with Image.open(file_path) as img:
            width, height = img.size
            img_format = img.format or "Unknown"
        
        thumbnail = generate_thumbnail(file_path)

        metadata = {
            "file_path": str(file_path),
            "file_name": file_path.name,
            "file_size": stat.st_size,
            "file_hash": generate_file_hash(file_path),
            "image_width": width,
            "image_height": height,
            "format": img_format,
            "thumbnail": thumbnail,
            "created_at": datetime.fromtimestamp(stat.st_ctime).isoformat(),
            "modified_at": stat.st_mtime # Store as timestamp for easier sorting and filtering
        }
        return metadata
    except Exception as e:
        logger.error(f"Error extracting metadata from {file_path}: {e}")
        return None
    
def is_image(file_path: Path) -> bool:
    """Check if a file is an image based on its extension."""
    return file_path.suffix.lower() in ['.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff']

def is_pdf(file_path: Path) -> bool:
    """Check if a file is a PDF based on its extension."""
    return file_path.suffix.lower() == '.pdf'

def extract_text_from_pdf(file_path: Path) -> str:
    """Extract text from a PDF file."""
    try:
        all_content = []
        with open(file_path, 'rb') as f:
            reader = pypdf.PdfReader(f)
            num_pages = len(reader.pages)

            for page_num in range(num_pages):
                page = reader.pages[page_num]
                text = page.extract_text()
                if text:
                    all_content.append(text)
        return " ".join(all_content)
    except Exception as e:
        raise Exception(f"Error extracting text from PDF: {e}")

def is_text_page(image: Image.Image, threshold: float = 0.9, edge_threshold: float = 0.1) -> bool:
    """Detect if a rendered PDF page is mostly text or an image."""
    try:
        # Convert to rgb
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # Convert to grayscale
        img_array = np.array(image)
        gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)

        # Calculate white percentage
        white_pixels = np.sum(gray > 240)
        total_pixels = gray.shape[0] * gray.shape[1]
        white_percentage = white_pixels / total_pixels

        # Calculate black pixels percentage
        black_pixels = np.sum(gray < 50)
        black_percentage = black_pixels / total_pixels

        # Edge detection for structured lines
        edges = cv2.Canny(gray, 100, 200)
        edge_pixels = np.sum(edges > 0)
        edge_ratio = edge_pixels / total_pixels

        # Heuristic: if the page is mostly white with some black pixels and few edges, it's likely text
        if white_percentage > threshold and black_percentage > edge_threshold and edge_ratio < edge_threshold:
            return True
        
        return False
    
    except Exception as e:
        logger.error(f"Error detecting text page: {e}")
        return False

def render_pdf_page_as_image(file_path: Path) -> Image.Image:
    """Render a PDF page as an image using fitz."""
    try:
        document = fitz.open(str(file_path))
        pages_with_image_content = []

        for page_num in range(len(document)):
            page = document[page_num]
            pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))  # Render at higher resolution

            # Convert to image
            img_data = pix.tobytes("ppm")
            image = Image.open(BytesIO(img_data))
            image = image.convert('RGB')

            if is_text_page(image):
                continue # Skip text pages

            pages_with_image_content.append((image, page_num))
        
        document.close()
        return pages_with_image_content
    except Exception as e:
        logger.error(f"Error rendering PDF page as image: {e}")
        return []

def get_pdf_metadata(file_path: Path, page_num: int, img_index: int, pdf_image: Image.Image) -> tuple:
    """Extract metadata from a PDF file."""
    try:
        stat = file_path.stat()
        
        file_hash = generate_file_hash(file_path)
        unique_id = f"{file_hash}_{page_num}_{img_index}"

        thumbnail = generate_thumbnail(pdf_image)

        width, height = pdf_image.size

        metadata = {
            "file_path": str(file_path),
            "file_name": file_path.name,
            "file_size": stat.st_size,
            "file_hash": file_hash,
            "page_number": page_num,
            "image_index": img_index,
            "image_width": width,
            "image_height": height,
            "format": "PDF",
            "thumbnail": thumbnail,
            "created_at": datetime.fromtimestamp(stat.st_ctime).isoformat(),
            "modified_at": stat.st_mtime # Store as timestamp for easier sorting and filtering
        }

        return metadata, unique_id
    except Exception as e:
        logger.error(f"Error extracting PDF metadata: {e}")
        return None, None

def initialize_db(images_dir: str, batch_size: int = 16, limit: int = None):
    """Initialize the vector database with image embeddings."""
    images_path = Path(images_dir)

    if not images_path.exists() or not images_path.is_dir():
        logger.error(f"Invalid images directory: {images_dir}")
        return
    
    if not images_path.exists():
        logger.error(f"Images directory does not exist: {images_dir}")
        return
    
    all_files = []
    try:
        for file in images_path.rglob('*'):
            try:
                if file.is_file() and (is_image(file) or is_pdf(file)):
                    all_files.append(file)
            except (OSError, PermissionError) as e:
                continue # Skip files that can't be accessed
    except (OSError, PermissionError) as e:
        logger.error(f"Error accessing files in directory: {e}")
        return

    if not all_files:
        logger.warning(f"No valid image or PDF files found in directory: {images_dir}")
        return

    # Initialize embedding model and vector database
    embedding_model = EmbeddingModel(model_name=settings.embedding_model_name)
    vector_db = VectorDB(db_path=Path(settings.vector_db_path))

    # Process files in batches
    processed_count = 0
    failed_count = 0
    skipped_count = 0

    for i in range(0, len(all_files), batch_size):
        if limit and processed_count >= limit:
            logger.info(f"Reached processing limit of {limit} files. Stopping.")
            break

        batch_files = all_files[i:i+batch_size]

        file_ids = []
        file_names = []
        embeddings = []
        metadatas = []

        logger.info(f"Processing batch {i//batch_size + 1} with {len(batch_files)} files...")

        for file in batch_files:
            try:
                logger.info(f"Processing file: {file}")
                file_hash = generate_file_hash(file)
                file_id = file_hash[:20] # Use first 20 characters of hash as ID

                if is_image(file):
                    exists = vector_db.get_image(file_id)
                    if exists:
                        logger.info(f"File already exists in database, skipping: {file}")
                        skipped_count += 1
                        continue

                    metadata = get_image_metadata(file)
                    if not metadata:
                        logger.warning(f"Failed to extract metadata for image: {file}")
                        failed_count += 1
                        continue

                    embedding = embedding_model.encode_image(file)

                    file_ids.append(file_id)
                    file_names.append(metadata['file_name'])
                    embeddings.append(embedding)
                    metadatas.append(metadata)
                    processed_count += 1

                elif is_pdf(file):
                    pdf_images = render_pdf_page_as_image(file)
                    if not pdf_images:
                        logger.warning(f"No image content found in PDF, skipping: {file}")
                        skipped_count += 1
                        continue

                    pdf_processed = 0
                    for page_image, page_num in pdf_images:
                        unique_id = file_hash[:20] + f"_{page_num}"
                        
                        exists = vector_db.get_image(unique_id)
                        if exists:
                            logger.info(f"PDF page already exists in database, skipping: {file} (page {page_num})")
                            skipped_count += 1
                            continue

                        metadata, unique_id = get_pdf_metadata(file, page_num, pdf_processed + 1, page_image)
                        if not metadata:
                            logger.warning(f"Failed to extract metadata for PDF page: {file} (page {page_num})")
                            failed_count += 1
                            continue

                        embedding = embedding_model.encode_image(page_image)

                        file_ids.append(unique_id)
                        file_names.append(metadata['file_name'])
                        embeddings.append(embedding)
                        metadatas.append(metadata)
                        processed_count += 1
                        pdf_processed += 1

                else:
                    logger.warning(f"Unsupported file type: {file}")
                    failed_count += 1
                    continue

            except Exception as e:
                logger.error(f"Error processing file {file}: {e}")
                failed_count += 1
                continue

        # Add embeddings to vector database
        if embeddings:
            try:
                vector_db.add_images(
                    ids=file_ids,
                    documents=file_names,
                    embeddings=embeddings,
                    metadatas=metadatas
                )
                logger.info(f"Successfully added {len(embeddings)} images to the database")
            except Exception as e:
                logger.error(f"Error adding images to database: {e}")
                failed_count += len(embeddings)

    logger.info(f"Database initialization complete. Processed: {processed_count}, Failed: {failed_count}, Skipped: {skipped_count}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Initialize vector database from a directory of images and PDFs")
    parser.add_argument("images_dir", type=str, help="Path to the directory containing images and PDFs")
    parser.add_argument("--batch-size", type=int, default=16, help="Batch size for processing (default: 16)")
    parser.add_argument("--limit", type=int, default=None, help="Maximum number of files to process (default: None)")

    args = parser.parse_args()

    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )

    initialize_db(args.images_dir, batch_size=args.batch_size, limit=args.limit)
