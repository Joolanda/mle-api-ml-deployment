# Tutorial: Building the LLM Inference API

This tutorial walks you through building the LLM Inference API step by step, following the same approach as the reference repository tutorials.

## Prerequisites

Before starting, ensure you have:
- Python 3.11 or higher installed
- Docker Desktop (optional, for containerization)
- Ollama installed locally
- A code editor (VS Code, PyCharm, etc.)

## Step 1: Project Setup

Create a new virtual environment and install dependencies:

**macOS / Linux:**
```bash
python -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements-llm.txt
```

**Windows (PowerShell):**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements-llm.txt
```

## Step 2: Install and Configure Ollama

### Install Ollama

Visit [ollama.ai](https://ollama.ai) and follow the installation instructions for your platform.

**macOS / Linux:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

### Start Ollama

```bash
ollama serve
```

### Pull a Model

In a new terminal:
```bash
ollama pull llama3
```

This downloads the Llama 3 model (~4.7GB). You can also use:
- `mistral` - Mistral 7B model
- `codellama` - Code generation model
- `llama2` - Llama 2 model

## Step 3: Create the Configuration

Create a `.env` file from the template:

```bash
cp .env.example .env
```

The `.env` file should contain:

```bash
OLLAMA_HOST=http://localhost:11434
OLLAMA_MODEL=llama3
API_HOST=0.0.0.0
API_PORT=8000
LOG_LEVEL=INFO
```

## Step 4: Understanding the Application Structure

The application follows a layered architecture:

```
app/
├── main.py              # FastAPI app definition
├── config/
│   └── settings.py      # Configuration management
├── routers/
│   ├── health.py        # Health check endpoint
│   └── llm.py           # LLM endpoints
├── schemas/
│   └── llm.py           # Request/response models
└── services/
    └── ollama_client.py # Ollama API client
```

### Configuration Layer (`config/settings.py`)

This module loads environment variables and provides them to the application:

```python
import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    OLLAMA_HOST: str = os.getenv("OLLAMA_HOST", "http://localhost:11434")
    OLLAMA_MODEL: str = os.getenv("OLLAMA_MODEL", "llama3")
    API_HOST: str = os.getenv("API_HOST", "0.0.0.0")
    API_PORT: int = int(os.getenv("API_PORT", "8000"))
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")

settings = Settings()
```

### Schema Layer (`schemas/llm.py`)

Pydantic models define the structure of API requests and responses:

```python
from pydantic import BaseModel, Field

class GenerateRequest(BaseModel):
    prompt: str = Field(..., description="The prompt to generate text from")
    model: Optional[str] = Field(None, description="Override default model")
    temperature: Optional[float] = Field(None, ge=0.0, le=2.0)

class GenerateResponse(BaseModel):
    prompt: str
    generated_text: str
    model: str
```

Key features:
- Automatic validation
- Type checking
- Interactive documentation
- JSON serialization

### Service Layer (`services/ollama_client.py`)

The Ollama client encapsulates all communication with the Ollama API:

```python
import httpx

class OllamaClient:
    def __init__(self, base_url: Optional[str] = None, model: Optional[str] = None):
        self.base_url = base_url or settings.OLLAMA_HOST
        self.default_model = model or settings.OLLAMA_MODEL
        self.client = httpx.AsyncClient(timeout=120.0)
    
    async def generate(self, prompt: str, model: Optional[str] = None):
        # Implementation
        pass
```

Key features:
- Async HTTP client for non-blocking I/O
- Configurable timeout
- Error handling and logging
- Easy to mock for testing

### Router Layer (`routers/llm.py`)

Routers define the API endpoints:

```python
from fastapi import APIRouter, HTTPException, Depends

router = APIRouter()

@router.post("/generate", response_model=GenerateResponse)
async def generate_text(
    request: GenerateRequest,
    client: OllamaClient = Depends(get_ollama_client)
):
    try:
        result = await client.generate(
            prompt=request.prompt,
            model=request.model,
            temperature=request.temperature
        )
        return GenerateResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        await client.close()
```

Key patterns:
- Dependency injection for the client
- Async/await for non-blocking operations
- Error handling with HTTP exceptions
- Resource cleanup

### Main Application (`main.py`)

The main file brings everything together:

```python
from fastapi import FastAPI
from app.routers import health, llm

app = FastAPI(
    title="LLM Inference API",
    description="FastAPI service for local LLM inference using Ollama",
    version="1.0.0"
)

app.include_router(health.router, tags=["Health"])
app.include_router(llm.router, prefix="/api/v1", tags=["LLM"])
```

## Step 5: Run the Application

Start the FastAPI application:

```bash
python app/main.py
```

Or use uvicorn directly:

```bash
uvicorn app.main:app --reload --port 8000
```

The API will be available at:
- API: http://localhost:8000
- Interactive docs: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Step 6: Test the Endpoints

### Health Check

```bash
curl http://localhost:8000/health
```

Expected response:
```json
{
  "status": "healthy",
  "message": "LLM Inference API is running"
}
```

### Text Generation

```bash
curl -X POST http://localhost:8000/api/v1/generate \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "What is machine learning?",
    "temperature": 0.7
  }'
```

Expected response:
```json
{
  "prompt": "What is machine learning?",
  "generated_text": "Machine learning is a subset of artificial intelligence...",
  "model": "llama3"
}
```

### Chat Completion

```bash
curl -X POST http://localhost:8000/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {"role": "user", "content": "Explain Docker in simple terms"}
    ]
  }'
```

### Generate Embeddings

```bash
curl -X POST http://localhost:8000/api/v1/embed \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Natural language processing"
  }'
```

## Step 7: Interactive Documentation

Visit http://localhost:8000/docs to access the Swagger UI.

From this interface, you can:
1. View all available endpoints
2. See request/response schemas
3. Try out endpoints interactively
4. View example requests and responses

## Step 8: Write Tests

Create tests to verify your endpoints work correctly.

### Basic Health Test (`tests/test_health.py`)

```python
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
```

### LLM Endpoint Tests with Mocks (`tests/test_llm.py`)

```python
from unittest.mock import AsyncMock, patch

@pytest.fixture
def mock_ollama_client():
    with patch("app.routers.llm.OllamaClient") as mock:
        client_instance = AsyncMock()
        mock.return_value = client_instance
        yield client_instance

def test_generate_endpoint(mock_ollama_client):
    mock_ollama_client.generate.return_value = {
        "text": "Generated response",
        "model": "llama3",
        "prompt": "Test"
    }
    
    response = client.post(
        "/api/v1/generate",
        json={"prompt": "Test"}
    )
    
    assert response.status_code == 200
```

Run the tests:

```bash
pytest tests/ -v
```

## Step 9: Containerize with Docker

### Create a Dockerfile

The `Dockerfile` defines how to build the application container:

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements-llm.txt .
RUN pip install --no-cache-dir -r requirements-llm.txt
COPY app/ ./app/
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Build the Docker Image

```bash
docker build -t llm-inference-api .
```

### Run the Container

```bash
docker run -p 8000:8000 \
  -e OLLAMA_HOST=http://host.docker.internal:11434 \
  llm-inference-api
```

Note: Use `host.docker.internal` to access Ollama running on the host machine.

## Step 10: Use Docker Compose

The `docker-compose.yml` file makes it easy to run both Ollama and the FastAPI service:

```yaml
version: '3.8'

services:
  ollama:
    image: ollama/ollama:latest
    ports:
      - "11434:11434"
    volumes:
      - ollama_data:/root/.ollama

  fastapi:
    build: .
    ports:
      - "8000:8000"
    environment:
      - OLLAMA_HOST=http://ollama:11434
      - OLLAMA_MODEL=llama3
    depends_on:
      - ollama

volumes:
  ollama_data:
```

### Start All Services

```bash
docker-compose up -d
```

### Pull a Model

```bash
docker exec -it ollama ollama pull llama3
```

### View Logs

```bash
docker-compose logs -f fastapi
```

### Stop Services

```bash
docker-compose down
```

## Exercises

### Exercise 1: Add Streaming Support

Implement streaming responses for the `/generate` endpoint. This allows the client to receive tokens as they're generated.

**Hints:**
- Use `StreamingResponse` from FastAPI
- Set `"stream": True` in the Ollama request
- Process the response line by line

### Exercise 2: Add Model Management

Create new endpoints to:
1. List available models from Ollama
2. Pull new models
3. Delete models

**API endpoints:**
- `GET /api/v1/models` - List models
- `POST /api/v1/models/pull` - Pull a model
- `DELETE /api/v1/models/{model_name}` - Delete a model

### Exercise 3: Implement Conversation History

Extend the chat endpoint to maintain conversation history in memory or a database.

**Requirements:**
- Create a session ID for each conversation
- Store messages in a session
- Retrieve conversation history
- Clear conversation history

### Exercise 4: Add Authentication

Implement API key authentication:
1. Define API keys in environment variables
2. Create a dependency to verify API keys
3. Protect endpoints with the dependency

**Hints:**
- Use FastAPI's `Header` dependency
- Create a custom exception for unauthorized access
- Add security documentation to OpenAPI schema

### Exercise 5: Performance Monitoring

Add Prometheus metrics:
- Request count by endpoint
- Request duration
- Error rates
- Model inference time

**Libraries to use:**
- `prometheus-fastapi-instrumentator`

## Troubleshooting

### Ollama Connection Errors

If you get connection errors:

1. Check Ollama is running:
   ```bash
   curl http://localhost:11434/api/tags
   ```

2. Verify the model is available:
   ```bash
   ollama list
   ```

3. Check environment variables:
   ```bash
   cat .env
   ```

### Docker Network Issues

If the FastAPI container can't reach Ollama:

1. Use the correct hostname:
   - Host machine: `http://host.docker.internal:11434`
   - Docker Compose: `http://ollama:11434`

2. Check Docker networks:
   ```bash
   docker network inspect bridge
   ```

### Model Not Found

If Ollama can't find the model:

1. Pull the model:
   ```bash
   ollama pull llama3
   ```

2. Verify it's available:
   ```bash
   ollama list
   ```

3. Update `.env` with the correct model name

## Next Steps

- Explore the [Ollama API documentation](https://github.com/ollama/ollama/blob/main/docs/api.md)
- Try different models (mistral, codellama, etc.)
- Implement the exercises above
- Deploy to a cloud platform (Cloud Run, AWS ECS, etc.)
- Add monitoring and logging
- Implement caching for common requests

## Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [Docker Documentation](https://docs.docker.com/)
- [Ollama Documentation](https://ollama.ai/docs)
- [httpx Documentation](https://www.python-httpx.org/)
