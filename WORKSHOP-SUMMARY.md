# LLM Inference API Workshop - Complete Summary

## 🎯 Project Overview

This repository contains a complete workshop project for building LLM inference APIs using FastAPI, Docker, and local Ollama. It demonstrates production-ready patterns for deploying machine learning models as REST APIs.

## 📚 Documentation Guide

We've created comprehensive documentation to help you get started:

### Quick References
- **[QUICKSTART.md](QUICKSTART.md)** - Get running in 5 minutes
- **[README-LLM-Workshop.md](README-LLM-Workshop.md)** - Complete workshop guide with architecture diagram

### In-Depth Guides
- **[TUTORIAL.md](TUTORIAL.md)** - Step-by-step tutorial building the entire application
- **[PROJECT-STRUCTURE.md](PROJECT-STRUCTURE.md)** - Detailed explanation of the codebase organization

### Original Repository
- **[README.md](README.md)** - Original repository documentation for ML model deployment
- **[01-create-fast-api.md](01-create-fast-api.md)** - Original FastAPI tutorial
- **[02-deploy-the-api.md](02-deploy-the-api.md)** - Original deployment guide

## 🏗️ Architecture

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

## 🚀 Quick Start

### Option 1: Docker Compose (Recommended)

```bash
# Start all services
docker-compose up -d

# Pull a model
docker exec -it ollama ollama pull llama3

# Test the API
curl http://localhost:8000/health

# View docs
open http://localhost:8000/docs
```

### Option 2: Local Development

```bash
# Install Ollama
curl -fsSL https://ollama.ai/install.sh | sh

# Start Ollama and pull a model
ollama serve &
ollama pull llama3

# Setup Python environment
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-llm.txt

# Start the API
python app/main.py
```

## 📂 Project Structure

```
.
├── app/                       # Main application
│   ├── main.py               # FastAPI entry point
│   ├── config/               # Configuration
│   ├── routers/              # API endpoints
│   ├── schemas/              # Pydantic models
│   └── services/             # Business logic
│
├── tests/                    # Test suite
│   ├── test_health.py
│   └── test_llm.py
│
├── Dockerfile                # Container definition
├── docker-compose.yml        # Multi-container setup
├── requirements-llm.txt      # Dependencies
└── .env.example             # Environment template
```

## 🛠️ Technology Stack

- **FastAPI** - Modern Python web framework
- **Ollama** - Local LLM runtime
- **Docker** - Containerization
- **Pydantic** - Data validation
- **httpx** - Async HTTP client
- **pytest** - Testing framework

## 🎓 Workshop Learning Objectives

By completing this workshop, you'll learn:

1. **FastAPI Development**
   - Building REST APIs with FastAPI
   - Request/response validation with Pydantic
   - Dependency injection
   - Async/await patterns

2. **LLM Integration**
   - Communicating with Ollama's REST API
   - Handling text generation
   - Managing chat conversations
   - Generating embeddings

3. **Docker & Deployment**
   - Writing Dockerfiles for Python apps
   - Using Docker Compose for multi-container setups
   - Environment-based configuration
   - Container networking

4. **Testing & Quality**
   - Writing tests with pytest
   - Mocking external services
   - Test coverage
   - API testing strategies

5. **Best Practices**
   - Layered architecture
   - Separation of concerns
   - Error handling
   - Logging
   - Type hints and documentation

## 🔌 API Endpoints

### Health Check
```bash
GET /health
```

### Text Generation
```bash
POST /api/v1/generate
{
  "prompt": "Explain quantum computing",
  "temperature": 0.7
}
```

### Chat Completion
```bash
POST /api/v1/chat
{
  "messages": [
    {"role": "user", "content": "What is Docker?"}
  ]
}
```

### Embeddings
```bash
POST /api/v1/embed
{
  "text": "Natural language processing"
}
```

## 🧪 Testing

```bash
# Run all tests
pytest tests/ -v

# With coverage
pytest tests/ --cov=app

# Run specific test
pytest tests/test_health.py -v
```

All tests pass with mocked Ollama responses - no need for a running Ollama instance!

## 🏋️ Workshop Exercises

The workshop includes 5 hands-on exercises:

1. **Add Streaming Support** - Implement real-time token streaming
2. **Implement Model Selection** - Dynamic model management
3. **Add Batch Processing** - Process multiple requests concurrently
4. **Implement Rate Limiting** - Prevent API abuse
5. **Add Prometheus Metrics** - Monitor API performance

See [README-LLM-Workshop.md](README-LLM-Workshop.md) for details.

## 🎨 Design Patterns

This project demonstrates several important patterns:

### 1. Layered Architecture
```
API Layer (Routers) → Service Layer (Business Logic) → External APIs (Ollama)
```

### 2. Dependency Injection
```python
def get_ollama_client():
    return OllamaClient()

@router.post("/generate")
async def generate(client: OllamaClient = Depends(get_ollama_client)):
    ...
```

### 3. Configuration Management
```python
settings = Settings()  # Loads from environment
```

### 4. Async/Await
```python
async def generate(self, prompt: str):
    response = await self.client.post(...)
```

## 📖 How to Use This Repository

### For Learners
1. Start with [QUICKSTART.md](QUICKSTART.md)
2. Follow [TUTORIAL.md](TUTORIAL.md) step by step
3. Complete the exercises in [README-LLM-Workshop.md](README-LLM-Workshop.md)
4. Explore [PROJECT-STRUCTURE.md](PROJECT-STRUCTURE.md) to understand the codebase

### For Instructors
1. Use this as a template for teaching
2. Customize the exercises for your audience
3. Add or remove endpoints based on skill level
4. Use the mocked tests for offline demonstrations

### For Developers
1. Clone and run the project
2. Study the patterns and architecture
3. Adapt for your own LLM projects
4. Extend with additional features

## 🚧 Troubleshooting

### Ollama Connection Issues
```bash
# Check Ollama status
curl http://localhost:11434/api/tags

# Verify model
ollama list

# Restart Ollama
ollama serve
```

### Docker Issues
```bash
# Check containers
docker ps

# View logs
docker-compose logs -f

# Restart services
docker-compose restart
```

### Python Environment
```bash
# Reinstall dependencies
pip install -r requirements-llm.txt --force-reinstall

# Check Python version
python --version  # Should be 3.11+
```

## 🌟 Key Features

✅ **Production-Ready Code**
- Type hints throughout
- Comprehensive error handling
- Structured logging
- Clean architecture

✅ **Docker-First**
- Multi-container setup
- Volume management
- Environment configuration
- Easy deployment

✅ **Well-Tested**
- Unit tests with mocks
- Integration tests
- 100% test pass rate
- Fast test execution

✅ **Developer-Friendly**
- Auto-reloading in dev mode
- Interactive API docs
- Clear error messages
- Extensive documentation

✅ **Workshop-Optimized**
- Step-by-step tutorials
- Hands-on exercises
- Real-world patterns
- Best practices

## 🔗 Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Ollama Documentation](https://ollama.ai/docs)
- [Docker Documentation](https://docs.docker.com/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [pytest Documentation](https://docs.pytest.org/)

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

This workshop project was created based on the structure and style of the original [mle-api-ml-deployment](https://github.com/neuefische/mle-api-ml-deployment) repository, which demonstrates deploying ML models with MLflow, FastAPI, and Docker.

---

**Ready to get started?** Head to [QUICKSTART.md](QUICKSTART.md) to run your first LLM inference API in 5 minutes! 🚀
