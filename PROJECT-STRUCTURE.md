# 📁 Project Structure Explanation

This document explains the structure and organization of the LLM Inference API project.

## Directory Layout

```
mle-api-ml-deployment/
│
├── app/                           # Main application package
│   ├── __init__.py               # Makes app a Python package
│   ├── main.py                   # FastAPI application entry point
│   │
│   ├── config/                   # Configuration management
│   │   ├── __init__.py
│   │   └── settings.py           # Environment variables and settings
│   │
│   ├── routers/                  # API route handlers
│   │   ├── __init__.py
│   │   ├── health.py             # Health check endpoint
│   │   └── llm.py                # LLM inference endpoints
│   │
│   ├── schemas/                  # Pydantic models
│   │   ├── __init__.py
│   │   └── llm.py                # Request/response models
│   │
│   └── services/                 # Business logic layer
│       ├── __init__.py
│       └── ollama_client.py      # Ollama API client
│
├── tests/                        # Test suite
│   ├── __init__.py
│   ├── test_health.py            # Health endpoint tests
│   └── test_llm.py               # LLM endpoint tests with mocks
│
├── .env.example                  # Environment variable template
├── .gitignore                    # Git ignore rules
├── docker-compose.yml            # Multi-container Docker setup
├── Dockerfile                    # FastAPI service container
├── pyproject.toml                # Pytest configuration
├── requirements-llm.txt          # Python dependencies
├── QUICKSTART.md                 # Quick start guide
└── README-LLM-Workshop.md        # Complete workshop documentation
```

## Component Breakdown

### 1. Application Core (`app/`)

#### `main.py` - Application Entry Point
- Creates the FastAPI application instance
- Configures logging
- Includes routers
- Defines the root endpoint
- Can be run directly with `python app/main.py`

**Key Features:**
- Automatic interactive documentation at `/docs`
- OpenAPI schema generation
- CORS middleware ready (if needed)

#### `config/settings.py` - Configuration Management
- Loads environment variables using `python-dotenv`
- Provides a `Settings` class with typed configuration
- Defines defaults for all configuration values

**Environment Variables:**
- `OLLAMA_HOST`: URL of the Ollama server
- `OLLAMA_MODEL`: Default LLM model to use
- `API_HOST`: Host for the FastAPI server
- `API_PORT`: Port for the FastAPI server
- `LOG_LEVEL`: Logging verbosity

### 2. Routers (`app/routers/`)

Routers organize endpoints by functionality, following FastAPI best practices.

#### `health.py` - Health Check
- Simple endpoint to verify API availability
- Used by Docker health checks and monitoring

#### `llm.py` - LLM Endpoints
- `/api/v1/generate`: Text generation from prompts
- `/api/v1/chat`: Multi-turn conversations
- `/api/v1/embed`: Text embeddings

**Patterns Used:**
- Dependency injection for the Ollama client
- Async/await for non-blocking I/O
- Proper error handling with HTTP exceptions
- Resource cleanup (closing HTTP clients)

### 3. Schemas (`app/schemas/`)

#### `llm.py` - Pydantic Models
Defines request and response models with:
- Field validation (type checking, constraints)
- Automatic JSON serialization
- Interactive documentation generation
- IDE autocompletion support

**Model Types:**
- `GenerateRequest/Response`: Text generation
- `ChatRequest/Response`: Chat completion
- `EmbedRequest/Response`: Embeddings
- `ChatMessage`: Individual messages

### 4. Services (`app/services/`)

#### `ollama_client.py` - Ollama Integration
Encapsulates all Ollama API communication:
- Uses `httpx` for async HTTP requests
- Provides methods for generate, chat, and embed
- Handles API request/response transformation
- Implements error handling and logging

**Design Benefits:**
- Separation of concerns
- Easy to mock for testing
- Reusable across multiple endpoints
- Can be extended for other LLM providers

### 5. Tests (`tests/`)

#### `test_health.py`
- Tests basic API functionality
- Verifies health check endpoint
- No external dependencies

#### `test_llm.py`
- Mocks the Ollama client
- Tests all LLM endpoints
- Validates request/response models
- Tests error cases

**Testing Strategy:**
- Uses `TestClient` from FastAPI
- Mocks external services (Ollama)
- Fast execution (no real API calls)
- Comprehensive coverage

### 6. Docker Files

#### `Dockerfile`
- Multi-stage build (optimized)
- Python 3.11 slim base image
- Installs dependencies first (layer caching)
- Copies application code
- Runs with uvicorn

#### `docker-compose.yml`
- Defines two services: ollama and fastapi
- Sets up networking between containers
- Manages volumes for Ollama data
- Configures environment variables

**Benefits:**
- Easy local development
- Consistent environments
- One-command startup
- Isolated from host system

### 7. Configuration Files

#### `.env.example`
Template for environment variables. Copy to `.env` and customize.

#### `pyproject.toml`
- Pytest configuration
- Test discovery settings
- Async test support

#### `requirements-llm.txt`
- Pin exact versions for reproducibility
- Includes all runtime and test dependencies
- Separated from original requirements.txt

## Design Patterns

### 1. Layered Architecture
```
Routes (API) → Services (Business Logic) → External APIs (Ollama)
```

### 2. Dependency Injection
FastAPI's dependency system provides clean, testable code:
```python
def get_ollama_client():
    return OllamaClient()

@router.post("/generate")
async def generate(client: OllamaClient = Depends(get_ollama_client)):
    ...
```

### 3. Async/Await
All I/O operations are asynchronous for better performance:
```python
async def generate(self, prompt: str):
    response = await self.client.post(...)
```

### 4. Configuration Management
Centralized settings with environment variable support:
```python
settings = Settings()  # Loads from .env
```

### 5. Error Handling
Consistent error responses using HTTP exceptions:
```python
except Exception as e:
    raise HTTPException(status_code=500, detail=str(e))
```

## Why This Structure?

### Scalability
- Easy to add new endpoints
- Services can be extracted to microservices
- Clear boundaries between components

### Maintainability
- Small, focused modules
- Clear responsibilities
- Easy to understand and modify

### Testability
- Mockable dependencies
- Isolated components
- Fast test execution

### Docker-Ready
- Container-first design
- Environment-based configuration
- Production-ready deployment

## Extending the Project

### Add a New Endpoint
1. Define request/response models in `schemas/`
2. Add endpoint logic to appropriate router
3. Create tests in `tests/`

### Add a New Service
1. Create service class in `services/`
2. Implement business logic
3. Use dependency injection in routes

### Add New Configuration
1. Add variable to `.env.example`
2. Add property to `Settings` class
3. Use via `settings.VARIABLE_NAME`

## Common Workflows

### Development
```bash
# Setup
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-llm.txt
cp .env.example .env

# Run
python app/main.py

# Test
pytest tests/ -v
```

### Docker
```bash
# Build
docker build -t llm-api .

# Run with compose
docker-compose up

# Logs
docker-compose logs -f fastapi
```

### Debugging
```bash
# Enable debug logging
echo "LOG_LEVEL=DEBUG" >> .env

# Run with auto-reload
uvicorn app.main:app --reload --log-level debug
```

## Best Practices Demonstrated

1. **Type Hints**: All functions have type annotations
2. **Docstrings**: Comprehensive documentation for classes and functions
3. **Logging**: Structured logging throughout
4. **Error Handling**: Try/except blocks with meaningful messages
5. **Validation**: Pydantic models validate all input
6. **Testing**: Comprehensive test coverage with mocks
7. **Environment Config**: No hardcoded values
8. **Async I/O**: Non-blocking operations for better performance
9. **Resource Cleanup**: Proper client lifecycle management
10. **Documentation**: Automatic OpenAPI/Swagger docs

## Next Steps

- Review the [README-LLM-Workshop.md](README-LLM-Workshop.md) for detailed usage
- Try the [QUICKSTART.md](QUICKSTART.md) for fast setup
- Experiment with the code
- Complete the workshop exercises
- Build your own features!
