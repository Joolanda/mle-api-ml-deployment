# Repository Overview

This repository now contains **two complete workshop projects**:

## 1️⃣ Original Workshop: ML Model Deployment with MLflow

Located in `webservice_locally/` and documented in the original README and tutorials.

**Focus:** Deploy trained ML models with FastAPI, MLflow, and GCP
- Model registry with MLflow
- Google Cloud integration
- Prediction endpoints
- Production deployment patterns

**Key Files:**
- `README.md` - Main documentation
- `01-create-fast-api.md` - FastAPI basics
- `02-deploy-the-api.md` - Deployment guide
- `03-deployment-with-cloud-run.md` - Cloud deployment
- `webservice_locally/` - Example FastAPI application
- `requirements.txt` - Original dependencies

## 2️⃣ New Workshop: LLM Inference API with Ollama

Located in `app/` and documented in the new workshop files.

**Focus:** Build LLM inference APIs with FastAPI, Ollama, and Docker
- Local LLM inference
- No external API dependencies
- Container-first approach
- Production-ready patterns

**Key Files:**
- `WORKSHOP-SUMMARY.md` - Complete overview
- `README-LLM-Workshop.md` - Main workshop guide
- `QUICKSTART.md` - Fast setup (5 minutes)
- `TUTORIAL.md` - Step-by-step guide
- `PROJECT-STRUCTURE.md` - Code organization
- `app/` - Complete FastAPI application
- `tests/` - Test suite with mocks
- `Dockerfile` - Container definition
- `docker-compose.yml` - Multi-container setup
- `requirements-llm.txt` - LLM workshop dependencies

## How They Relate

Both workshops teach similar concepts but with different technologies:

| Aspect | Original Workshop | LLM Workshop |
|--------|------------------|--------------|
| **Framework** | FastAPI | FastAPI |
| **ML Backend** | MLflow + GCP | Ollama (local) |
| **Model Type** | Traditional ML | Large Language Models |
| **Deployment** | Cloud Run | Docker / Local |
| **External Deps** | Yes (GCP, MLflow server) | No (fully local) |
| **Use Case** | Structured predictions | Text generation/chat |

## Architecture Comparison

### Original Workshop
```
Client → FastAPI → MLflow Model Registry → GCP Storage → Trained Model
```

### LLM Workshop
```
Client → FastAPI → Ollama Client Service → Local Ollama Runtime → LLM Model
```

## Learning Path

### For Complete Beginners
1. Start with the **LLM Workshop** (simpler, fully local)
2. Follow `QUICKSTART.md` to get running quickly
3. Work through `TUTORIAL.md` step by step
4. Complete the exercises in `README-LLM-Workshop.md`

### For ML Engineers
1. Start with the **Original Workshop** (ML deployment patterns)
2. Follow `README.md` and `01-create-fast-api.md`
3. Learn MLflow integration
4. Deploy to Cloud Run

### For Production Teams
1. Study both workshops
2. Compare deployment strategies
3. Choose based on your requirements:
   - **Traditional ML models** → Original workshop
   - **LLM inference** → LLM workshop

## Technology Stack Comparison

### Original Workshop
- FastAPI
- MLflow
- Google Cloud Platform (GCS, Cloud Run)
- PostgreSQL (for MLflow backend)
- Pydantic
- python-dotenv

### LLM Workshop
- FastAPI
- Ollama
- Docker & Docker Compose
- httpx (async HTTP)
- Pydantic
- pytest with mocking

## When to Use Each

### Use the Original Workshop When:
- You have trained ML models in MLflow
- You need to deploy to Google Cloud
- You're working with traditional ML (sklearn, xgboost, etc.)
- You need model versioning and registry
- You have structured input/output data

### Use the LLM Workshop When:
- You want to serve LLMs locally
- You need text generation or chat capabilities
- You want to avoid external API dependencies
- You're learning LLM deployment
- You need embeddings for semantic search

## Shared Patterns

Both workshops demonstrate:

✅ **FastAPI Best Practices**
- Pydantic models for validation
- Router organization
- Dependency injection
- Error handling
- Interactive documentation

✅ **Service Layer Architecture**
- Separation of concerns
- Testable code
- Clean interfaces

✅ **Configuration Management**
- Environment variables
- Settings classes
- .env files

✅ **Testing**
- Unit tests
- Mocked external services
- pytest framework

✅ **Docker & Deployment**
- Containerization
- Production-ready setup
- Environment-based config

## Repository Structure

```
mle-api-ml-deployment/
│
├── Original Workshop Files
│   ├── README.md
│   ├── 01-create-fast-api.md
│   ├── 02-deploy-the-api.md
│   ├── 03-deployment-with-cloud-run.md
│   ├── webservice_locally/
│   └── requirements.txt
│
├── LLM Workshop Files
│   ├── WORKSHOP-SUMMARY.md
│   ├── README-LLM-Workshop.md
│   ├── QUICKSTART.md
│   ├── TUTORIAL.md
│   ├── PROJECT-STRUCTURE.md
│   ├── app/
│   ├── tests/
│   ├── Dockerfile
│   ├── docker-compose.yml
│   └── requirements-llm.txt
│
└── Shared Files
    ├── .gitignore
    ├── LICENSE
    ├── pyproject.toml
    └── images/
```

## Getting Started

### Quick Start - LLM Workshop
```bash
# 1. Run with Docker Compose
docker-compose up -d

# 2. Pull a model
docker exec -it ollama ollama pull llama3

# 3. Test it
curl http://localhost:8000/health
```

### Quick Start - Original Workshop
```bash
# 1. Setup environment
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 2. Configure .env with your MLflow and GCP credentials

# 3. Run the API
cd webservice_locally
uvicorn app:app --reload --port 9696
```

## Which Workshop Should You Choose?

### Choose LLM Workshop if you want to:
- Learn LLM deployment patterns
- Build chatbots or text generation APIs
- Work entirely locally without cloud dependencies
- Get started quickly with Docker

### Choose Original Workshop if you want to:
- Deploy traditional ML models
- Learn MLflow and model registry patterns
- Deploy to Google Cloud Platform
- Work with structured prediction tasks

### Do Both if you want to:
- Master FastAPI for ML deployment
- Understand different deployment patterns
- Compare local vs cloud deployment
- Build a complete ML engineering skillset

## Support & Resources

### For LLM Workshop
- Start with: `QUICKSTART.md`
- Full guide: `README-LLM-Workshop.md`
- Tutorial: `TUTORIAL.md`
- Code details: `PROJECT-STRUCTURE.md`

### For Original Workshop
- Start with: `README.md`
- Tutorial 1: `01-create-fast-api.md`
- Tutorial 2: `02-deploy-the-api.md`
- Tutorial 3: `03-deployment-with-cloud-run.md`

## Contributing

Both workshops are designed as teaching materials. Contributions that improve:
- Documentation clarity
- Code examples
- Exercise ideas
- Deployment patterns

are welcome!

## License

Both workshops are licensed under the MIT License. See [LICENSE](LICENSE) for details.

---

**Ready to start?**
- **LLM Workshop**: Jump to [QUICKSTART.md](QUICKSTART.md)
- **Original Workshop**: Jump to [README.md](README.md)
