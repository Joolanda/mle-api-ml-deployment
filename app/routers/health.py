from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
def health_check():
    """Health check endpoint to verify the API is running."""
    return {
        "status": "healthy",
        "message": "LLM Inference API is running"
    }
