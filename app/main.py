from fastapi import FastAPI
import logging
from app.routers import health, llm
from app.config.settings import settings

# Configure logging
logging.basicConfig(
    level=settings.LOG_LEVEL,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

# Create FastAPI application
app = FastAPI(
    title="LLM Inference API",
    description="FastAPI service for local LLM inference using Ollama",
    version="1.0.0"
)

# Include routers
app.include_router(health.router, tags=["Health"])
app.include_router(llm.router, prefix="/api/v1", tags=["LLM"])


@app.get("/")
def root():
    """Root endpoint with API information."""
    return {
        "message": "LLM Inference API",
        "description": "FastAPI service for local LLM inference using Ollama",
        "docs": "/docs",
        "health": "/health"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.API_HOST,
        port=settings.API_PORT,
        reload=True
    )
