# Quick Start Guide - LLM Inference API

Get the LLM Inference API running in 5 minutes!

## Option 1: Docker Compose (Fastest)

```bash
# Clone and navigate to the project
cd /path/to/project

# Start all services
docker-compose up -d

# Pull a model into Ollama
docker exec -it ollama ollama pull llama3

# Test the API
curl http://localhost:8000/health

# Generate text
curl -X POST http://localhost:8000/api/v1/generate \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Hello, how are you?"}'

# View interactive docs
open http://localhost:8000/docs
```

## Option 2: Local Development

```bash
# Install Ollama (macOS/Linux)
curl -fsSL https://ollama.ai/install.sh | sh

# Start Ollama
ollama serve &

# Pull a model
ollama pull llama3

# Setup Python environment
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-llm.txt

# Copy environment template
cp .env.example .env

# Start the API
python app/main.py

# Visit http://localhost:8000/docs
```

## Testing

```bash
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=app
```

## What's Next?

1. Try the interactive docs at http://localhost:8000/docs
2. Complete the workshop exercises in README-LLM-Workshop.md
3. Experiment with different models (mistral, codellama, etc.)
4. Build your own custom endpoints

## Troubleshooting

**Ollama not connecting?**
```bash
# Check Ollama is running
curl http://localhost:11434/api/tags

# Check available models
ollama list
```

**Port conflict?**
```bash
# Change port in .env or run with:
uvicorn app.main:app --port 8080
```

For more details, see [README-LLM-Workshop.md](README-LLM-Workshop.md)
