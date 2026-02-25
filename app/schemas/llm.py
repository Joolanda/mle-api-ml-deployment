from pydantic import BaseModel, Field
from typing import List, Optional


class GenerateRequest(BaseModel):
    """Request model for text generation endpoint."""
    
    prompt: str = Field(..., description="The prompt to generate text from")
    model: Optional[str] = Field(None, description="Override default model for this request")
    max_tokens: Optional[int] = Field(None, description="Maximum number of tokens to generate")
    temperature: Optional[float] = Field(None, ge=0.0, le=2.0, description="Sampling temperature")


class GenerateResponse(BaseModel):
    """Response model for text generation endpoint."""
    
    prompt: str
    generated_text: str
    model: str


class ChatMessage(BaseModel):
    """Single chat message."""
    
    role: str = Field(..., description="Message role: 'system', 'user', or 'assistant'")
    content: str = Field(..., description="Message content")


class ChatRequest(BaseModel):
    """Request model for chat completion endpoint."""
    
    messages: List[ChatMessage] = Field(..., description="List of chat messages")
    model: Optional[str] = Field(None, description="Override default model for this request")
    temperature: Optional[float] = Field(None, ge=0.0, le=2.0, description="Sampling temperature")


class ChatResponse(BaseModel):
    """Response model for chat completion endpoint."""
    
    messages: List[ChatMessage]
    response: str
    model: str


class EmbedRequest(BaseModel):
    """Request model for embeddings endpoint."""
    
    text: str = Field(..., description="Text to generate embeddings for")
    model: Optional[str] = Field(None, description="Override default model for this request")


class EmbedResponse(BaseModel):
    """Response model for embeddings endpoint."""
    
    text: str
    embedding: List[float]
    model: str
