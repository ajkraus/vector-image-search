# SearchVec - Vector Image Search Engine

A full-stack AI-powered image search application built with React, FastAPI, and vector embeddings.

## Features

- **Text-based Image Search** - Describe what you're looking for in natural language
- **Image-based Search** - Upload a reference image to find visually similar results
- **Comprehensive Documentation** - Built-in user guides and tips
- **Customizable Settings** - Control results per search and create query expansions
- **Modern UI** - Professional, responsive design with smooth interactions
- **Production-Ready** - Fully containerized with Docker

# Preview
![Animation example](./animation-vs.gif)

## Quick Start

### Option 1: Docker

```bash
# Clone and run
git clone <repository-url>
cd vector-image-search
docker-compose up
```

Then open `http://localhost` in your browser.


### Option 2: Local Development

#### Prerequisites
- Python 3.10+
- Node.js 18+
- npm or yarn

#### Backend Setup
```bash
cd backend
python -m venv env
source env/bin/activate  # On Windows: env\Scripts\activate
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

Backend runs at `http://localhost:8000`

#### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

Frontend runs at `http://localhost:5173`

## Project Structure

```
vector-image-search/
├── backend/                    # FastAPI backend
│   ├── app/
│   │   ├── main.py            # Entry point
│   │   ├── config.py          # Configuration
│   │   ├── api/               # API endpoints
│   │   ├── core/              # Core logic (embeddings, vector DB)
│   │   └── schemas/           # Pydantic models
│   ├── scripts/               # Utility scripts
│   ├── data/                  # Data & models storage
│   ├── requirements.txt       # Python dependencies
│   └── Dockerfile             # Backend container image
│
├── frontend/                   # React/Vite frontend
│   ├── src/
│   │   ├── components/        # Reusable React components
│   │   ├── pages/             # Page components
│   │   ├── App.jsx            # Main app with routing
│   │   └── main.jsx           # Entry point
│   ├── package.json           # Node dependencies
│   ├── vite.config.js         # Vite config
│   └── Dockerfile             # Frontend container image
│
├── docker-compose.yml         # Service orchestration
└── README.md        # Design, implementation guides
```

## Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **Uvicorn** - ASGI server
- **Sentence Transformers** - AI embeddings
- **ChromaDB** - Vector database
- **Pillow & CV2** - Image processing
- **PyTorch** - Deep learning

### Frontend
- **React 18** - UI library
- **React Router** - Client-side routing
- **Vite** - Build tool
- **Axios** - HTTP client
- **CSS3** - Modern styling

### DevOps
- **Docker** - Containerization
- **Docker Compose** - Service orchestration

## Architecture

### Search Pipeline

#### Text Search
1. User enters natural language query
2. Query expansion applied (custom term mappings)
3. Text converted to embedding vector
4. Vector similarity search in ChromaDB
5. Results ranked by similarity score
6. Thumbnails and metadata returned

#### Image Search
1. User uploads image
2. Image converted to embedding vector
3. Vector similarity search in ChromaDB
4. Results ranked by similarity score
5. Thumbnails returned

### Vector Database
- **ChromaDB** for persistent vector storage
- SQLite backend for metadata
- Automatic embeddings with Sentence Transformers

## Usage

### Home Page (`/`)
- **Text Search Tab** - Describe images in natural language
- **Image Search Tab** - Upload reference images
- Real-time results displayed in responsive grid
- Results show thumbnail, filename, and similarity score

### Docs Page (`/docs`)
- Complete user documentation
- Search guides and tips
- Explanation of results and features
- FAQ section

### Settings Page (`/settings`)
- **Results Per Search** - Adjust limit (5-50)
- **Query Expansion** - Create custom term mappings
  - Example: "doggo" → "dog, puppy, canine"
  - Automatically applied to text searches
  - Export/import capabilities

## API Endpoints

### Search
- `POST /api/search` - Text-based search
  ```json
  {
    "query": "sunset over mountains",
    "limit": 20
  }
  ```

- `POST /api/search/image` - Image-based search
  ```
  Form data: file (image), limit (number)
  ```

### Health
- `GET /api/health` - Service health check

## Performance

- **Frontend**: Optimized React with lazy loading
- **Backend**: Vector caching and indexing
- **Docker**: Multi-stage builds for minimal image size
- **Database**: ChromaDB provides fast similarity search

## Customization

### Query Expansion
Users can define custom term mappings in Settings to:
- Handle informal language ("doggo" → "dog")
- Add domain-specific terms
- Improve search for misspellings
- Guide the embedding model

### Result Limit
Adjustable from 5 to 50 results per search

## Deployment

### Docker Compose (Recommended)
```bash
docker-compose up -d
```
Perfect for:
- Local development
- Demo presentations
- Small-scale deployments

## Development

### Adding Features
1. Backend: Add endpoints in `app/api/`
2. Frontend: Create components in `src/components/` or pages in `src/pages/`
3. Update routing in `src/App.jsx`
4. Test locally with `npm run dev` and `python -m uvicorn ...`

### Running Tests
```bash
# Backend
cd backend
pytest

# Frontend
cd frontend
npm test
```

### Code Quality
- Follow PEP 8 for Python
- Use ESLint for JavaScript
- Format with Black/Prettier


## Troubleshooting

### Backend Won't Start
```bash
# Check logs
docker-compose logs backend

# Rebuild
docker-compose up --build backend
```

### Frontend Not Loading
```bash
# Check logs
docker-compose logs frontend

# Ensure backend is accessible
docker-compose exec frontend curl http://backend:8000/api/health
```

## Performance Tips

### Local Development
```bash
# Use BuildKit for faster builds
DOCKER_BUILDKIT=1 docker-compose build

# Run in detached mode
docker-compose up -d

# View logs as needed
docker-compose logs -f
```


## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test locally with `docker-compose up`
5. Submit a pull request

## License

This project is open source and available under the MIT License.