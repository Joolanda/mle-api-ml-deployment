from fastapi import APIRouter, HTTPException, Depends
import logging
from app.schemas.llm import (
    GenerateRequest, GenerateResponse,
    ChatRequest, ChatResponse,
    EmbedRequest, EmbedResponse
)
from app.services.ollama_client import OllamaClient

logger = logging.getLogger(__name__)

router = APIRouter()


def get_ollama_client():
    """Dependency to get an Ollama client instance."""
    return OllamaClient()


@router.post("/generate", response_model=GenerateResponse)
async def generate_text(
    request: GenerateRequest,
    client: OllamaClient = Depends(get_ollama_client)
):
    """Generate text from a prompt using Ollama.
    
    This endpoint accepts a prompt and generates text completion using
    the configured Ollama model running locally.
    """
    try:
        result = await client.generate(
            prompt=request.prompt,
            model=request.model,
            max_tokens=request.max_tokens,
            temperature=request.temperature
        )
        
        return GenerateResponse(
            prompt=result["prompt"],
            generated_text=result["text"],
            model=result["model"]
        )
    except Exception as e:
        logger.error(f"Error generating text: {e}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to generate text: {str(e)}"
        )
    finally:
        await client.close()


@router.post("/chat", response_model=ChatResponse)
async def chat_completion(
    request: ChatRequest,
    client: OllamaClient = Depends(get_ollama_client)
):
    """Chat completion endpoint using Ollama.
    
    This endpoint accepts a list of chat messages and generates a response
    using the configured Ollama model running locally.
    """
    try:
        # Convert Pydantic models to dicts for the client
        messages = [{"role": msg.role, "content": msg.content} for msg in request.messages]
        
        result = await client.chat(
            messages=messages,
            model=request.model,
            temperature=request.temperature
        )
        
        return ChatResponse(
            messages=request.messages,
            response=result["response"],
            model=result["model"]
        )
    except Exception as e:
        logger.error(f"Error in chat completion: {e}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to complete chat: {str(e)}"
        )
    finally:
        await client.close()


@router.post("/embed", response_model=EmbedResponse)
async def generate_embeddings(
    request: EmbedRequest,
    client: OllamaClient = Depends(get_ollama_client)
):
    """Generate embeddings for text using Ollama.
    
    This endpoint accepts text and returns an embedding vector
    using the configured Ollama model running locally.
    """
    try:
        result = await client.embed(
            text=request.text,
            model=request.model
        )
        
        return EmbedResponse(
            text=result["text"],
            embedding=result["embedding"],
            model=result["model"]
        )
    except Exception as e:
        logger.error(f"Error generating embeddings: {e}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to generate embeddings: {str(e)}"
        )
    finally:
        await client.close()
