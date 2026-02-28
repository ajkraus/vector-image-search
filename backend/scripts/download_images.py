"""Download stock images from Unsplash API for testing the vector database."""
import requests
import os
from pathlib import Path
from typing import List
import logging
import sys
from dotenv import load_dotenv
from concurrent.futures import ThreadPoolExecutor, as_completed

load_dotenv()  
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Configuration
UNSPLASH_API_BASE = "https://api.unsplash.com"

# Note: For production, set this as an environment variable. This public key has limited rate limits.
UNSPLASH_ACCESS_KEY = os.getenv("UNSPLASH_ACCESS_KEY")

SEARCH_QUERIES = [
    "nature landscape",
    "urban architecture",
    "food cooking",
    "animals wildlife",
    "technology gadgets",
    "people portrait",
    "sports action",
    "travel destination",
    "ocean beach",
    "forest trees",
    "mountain peak",
    "sunset sky",
    "flowers garden",
    "car vehicle",
    "abstract art",
]

NUM_IMAGES_PER_QUERY = 5


def download_image(image_data: dict, images_dir: Path) -> bool:
    """Download a single image from Unsplash."""
    try:
        url = image_data['urls']['regular']
        filename = image_data['id'] + ".jpg"
        filepath = images_dir / filename
        
        # Skip if already exists
        if filepath.exists():
            logger.info(f"Image already exists: {filename}")
            return True
        
        # Download the image
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        
        # Save the image
        with open(filepath, 'wb') as f:
            f.write(response.content)
        
        logger.info(f"Downloaded: {filename} ({len(response.content) / 1024:.1f} KB)")
        return True
    
    except Exception as e:
        logger.error(f"Failed to download image: {e}")
        return False


def search_and_download_images(query: str, images_dir: Path, num_images: int = 5) -> int:
    """Search for images on Unsplash and download them."""
    try:
        # Search for images
        search_url = f"{UNSPLASH_API_BASE}/search/photos"
        params = {
            "client_id": UNSPLASH_ACCESS_KEY,
            "query": query,
            "per_page": num_images
        }
        headers = {
            "Authorization": f"Client-ID {UNSPLASH_ACCESS_KEY}"
        }
        
        response = requests.get(search_url, params=params, headers=headers, timeout=30)
        response.raise_for_status()
        
        data = response.json()
        results = data.get('results', [])
        
        if not results:
            logger.warning(f"No results found for query: {query}")
            return 0
        
        logger.info(f"Found {len(results)} images for query: '{query}'")
        
        # Download images concurrently
        downloaded_count = 0
        with ThreadPoolExecutor(max_workers=3) as executor:
            futures = [executor.submit(download_image, img, images_dir) for img in results]
            for future in as_completed(futures):
                if future.result():
                    downloaded_count += 1
        
        return downloaded_count
    
    except Exception as e:
        logger.error(f"Error searching for images with query '{query}': {e}")
        return 0


def download_all_images(num_queries: int = None) -> None:
    """Download images for all search queries."""
    images_dir = Path(__file__).parent.parent.parent / "images"
    images_dir.mkdir(parents=True, exist_ok=True)
    
    logger.info(f"Downloading images to: {images_dir}")
    
    queries = SEARCH_QUERIES[:num_queries] if num_queries else SEARCH_QUERIES
    total_downloaded = 0
    
    for query in queries:
        logger.info(f"\nSearching for: '{query}'")
        downloaded = search_and_download_images(query, images_dir, NUM_IMAGES_PER_QUERY)
        total_downloaded += downloaded
    
    logger.info(f"\n✓ Download complete! Total images downloaded: {total_downloaded}")
    logger.info(f"Images saved to: {images_dir}")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Download stock images from Unsplash for testing")
    parser.add_argument(
        "--num-queries",
        type=int,
        default=None,
        help="Number of search queries to process (default: all)"
    )
    parser.add_argument(
        "--api-key",
        type=str,
        default=None,
        help="Unsplash API access key (or set UNSPLASH_ACCESS_KEY env var)"
    )
    
    args = parser.parse_args()
    
    if args.api_key:
        os.environ["UNSPLASH_ACCESS_KEY"] = args.api_key
    
    try:
        download_all_images(num_queries=args.num_queries)
    except KeyboardInterrupt:
        logger.info("Download cancelled by user")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        sys.exit(1)
