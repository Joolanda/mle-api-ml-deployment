# 🧠 LLM Inference API Workshop

Build inference APIs for Large Language Models (LLMs) using FastAPI, Docker, and local Ollama.

This workshop teaches you how to:
- Build production-ready LLM inference APIs with FastAPI
- Interact with local LLM models using Ollama
- Containerize LLM services with Docker
- Test LLM endpoints with mocked responses

## Architecture

The following diagram shows the architecture of the LLM Inference API:

```mermaid
flowchart TD
    Client[User / Client] -->|HTTP Request| API[FastAPI Server]
    API -->|Generate / Chat / Embed| Service[Ollama Client Service]
    Service -->|Local API Call| Ollama[Ollama - Local LLM Runtime]
    Ollama -->|Model Output| Service
    Service --> API
    API -->|JSON Response| Client

    subgraph Container[Docker Container: FastAPI]
        API
        Service
    end
```

## Prerequisites

- Python 3.11 or higher
- Docker Desktop installed
- Ollama installed locally (for running without Docker)

### Install Ollama

Visit [ollama.ai](https://ollama.ai) and download Ollama for your operating system.

**macOS / Linux:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

**Windows:**
Download the installer from [ollama.ai/download](https://ollama.ai/download)

After installation, pull a model:
```bash
ollama pull llama3
```

## Project Structure

```
.
├── app/
│   ├── __init__.py
│   ├── main.py                    # FastAPI application entry point
│   ├── config/
│   │   ├── __init__.py
│   │   └── settings.py            # Configuration and environment variables
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── health.py              # Health check endpoint
│   │   └── llm.py                 # LLM inference endpoints
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── llm.py                 # Pydantic request/response models
│   └── services/
│       ├── __init__.py
│       └── ollama_client.py       # Ollama API client
├── tests/
│   ├── __init__.py
│   ├── test_health.py             # Health check tests
│   └── test_llm.py                # LLM endpoint tests with mocks
├── .env.example                   # Environment variable template
├── .gitignore
├── docker-compose.yml             # Docker Compose configuration
├── Dockerfile                     # FastAPI service Dockerfile
└── requirements-llm.txt           # Python dependencies
```

## Environment Setup

### Option 1: Local Development (without Docker)

**Step 1: Set up a Python virtual environment**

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

**Windows (Git Bash):**
```bash
python -m venv .venv
source .venv/Scripts/activate
python -m pip install --upgrade pip
pip install -r requirements-llm.txt
```

**Step 2: Configure environment variables**

Copy the example environment file and customize it:
```bash
cp .env.example .env
```

The `.env` file contains:
```bash
OLLAMA_HOST=http://localhost:11434
OLLAMA_MODEL=llama3
API_HOST=0.0.0.0
API_PORT=8000
LOG_LEVEL=INFO
```

**Step 3: Start Ollama locally**

In a separate terminal, start the Ollama service:
```bash
ollama serve
```

**Step 4: Run the FastAPI application**

```bash
python -m uvicorn app.main:app --reload --port 8000
```

Or simply:
```bash
python app/main.py
```

The API will be available at:
- API: http://localhost:8000
- Interactive docs: http://localhost:8000/docs
- Health check: http://localhost:8000/health

### Option 2: Docker Compose (Recommended for Workshop)

This option runs both the FastAPI service and Ollama in containers.

**Step 1: Build and start the services**

```bash
docker-compose up --build
```

This will:
1. Start the Ollama container
2. Build the FastAPI service container
3. Connect them via Docker network

**Step 2: Pull a model into the Ollama container**

In a separate terminal:
```bash
docker exec -it ollama ollama pull llama3
```

**Step 3: Access the API**

- API: http://localhost:8000
- Interactive docs: http://localhost:8000/docs
- Health check: http://localhost:8000/health

**To stop the services:**
```bash
docker-compose down
```

**To stop and remove volumes:**
```bash
docker-compose down -v
```

## API Endpoints

### Health Check

**GET /health**

Check if the API is running.

```bash
curl http://localhost:8000/health
```

Response:
```json
{
  "status": "healthy",
  "message": "LLM Inference API is running"
}
```

### Text Generation

**POST /api/v1/generate**

Generate text from a prompt.

```bash
curl -X POST http://localhost:8000/api/v1/generate \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Explain quantum computing in simple terms",
    "temperature": 0.7
  }'
```

Response:
```json
{
  "prompt": "Explain quantum computing in simple terms",
  "generated_text": "Quantum computing uses quantum bits...",
  "model": "llama3"
}
```

### Chat Completion

**POST /api/v1/chat**

Multi-turn conversation with the LLM.

```bash
curl -X POST http://localhost:8000/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {"role": "user", "content": "What is machine learning?"}
    ],
    "temperature": 0.7
  }'
```

Response:
```json
{
  "messages": [
    {"role": "user", "content": "What is machine learning?"}
  ],
  "response": "Machine learning is a subset of artificial intelligence...",
  "model": "llama3"
}
```

### Embeddings

**POST /api/v1/embed**

Generate vector embeddings for text.

```bash
curl -X POST http://localhost:8000/api/v1/embed \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Natural language processing"
  }'
```

Response:
```json
{
  "text": "Natural language processing",
  "embedding": [0.123, -0.456, 0.789, ...],
  "model": "llama3"
}
```

## Testing

Run the test suite:

```bash
pytest tests/ -v
```

Run tests with coverage:

```bash
pytest tests/ --cov=app --cov-report=term-missing
```

The tests include:
- Health check endpoint tests
- Mocked LLM endpoint tests (no actual Ollama calls)
- Request validation tests

## Interactive API Documentation

FastAPI provides automatic interactive documentation:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

You can test all endpoints directly from the browser using these interfaces.

## Workshop Exercises

### Exercise 1: Add Streaming Support

Modify the `/api/v1/generate` endpoint to support streaming responses using Server-Sent Events (SSE).

**Hints:**
- Use `StreamingResponse` from FastAPI
- Set `"stream": True` in the Ollama API request
- Process the response line by line

### Exercise 2: Implement Model Selection

Add a new endpoint `/api/v1/models` that:
1. Lists available models from Ollama
2. Allows switching the default model dynamically

### Exercise 3: Add Batch Processing

Create a new endpoint `/api/v1/batch-generate` that:
1. Accepts multiple prompts
2. Processes them concurrently
3. Returns all results in a single response

### Exercise 4: Implement Rate Limiting

Add rate limiting to prevent API abuse:
- Limit requests per user/IP address
- Return appropriate HTTP status codes (429)
- Use middleware or dependencies

### Exercise 5: Add Prometheus Metrics

Instrument the API with Prometheus metrics:
- Request count by endpoint
- Request duration
- Model inference time
- Error rates

## Troubleshooting

### Ollama Connection Error

If you get connection errors to Ollama:

1. **Check if Ollama is running:**
   ```bash
   curl http://localhost:11434/api/tags
   ```

2. **Check Docker network (Docker Compose):**
   ```bash
   docker network inspect mle-api-ml-deployment_default
   ```

3. **Verify environment variables:**
   Make sure `OLLAMA_HOST` points to the correct address.

### Model Not Found

If you get "model not found" errors:

1. **List available models:**
   ```bash
   ollama list
   ```

2. **Pull the required model:**
   ```bash
   ollama pull llama3
   ```

### Port Already in Use

If port 8000 is already in use:

1. **Change the port in `.env`:**
   ```bash
   API_PORT=8080
   ```

2. **Or specify when running:**
   ```bash
   uvicorn app.main:app --port 8080
   ```

## Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Ollama Documentation](https://github.com/ollama/ollama/blob/main/docs/api.md)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [Docker Documentation](https://docs.docker.com/)

## License

This project is licensed under the MIT License - see the LICENSE file for details.
