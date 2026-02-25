import httpx
import logging
from typing import List, Dict, Any, Optional
from app.config.settings import settings

logger = logging.getLogger(__name__)


class OllamaClient:
    """Client for interacting with the Ollama local LLM server."""
    
    def __init__(self, base_url: Optional[str] = None, model: Optional[str] = None):
        """Initialize the Ollama client.
        
        Args:
            base_url: Base URL for the Ollama API (default: from settings)
            model: Default model to use (default: from settings)
        """
        self.base_url = base_url or settings.OLLAMA_HOST
        self.default_model = model or settings.OLLAMA_MODEL
        self.client = httpx.AsyncClient(timeout=120.0)
    
    async def generate(
        self, 
        prompt: str, 
        model: Optional[str] = None,
        max_tokens: Optional[int] = None,
        temperature: Optional[float] = None
    ) -> Dict[str, Any]:
        """Generate text from a prompt using Ollama.
        
        Args:
            prompt: The prompt to generate from
            model: Model to use (overrides default)
            max_tokens: Maximum tokens to generate
            temperature: Sampling temperature
            
        Returns:
            Dictionary with generated text and metadata
            
        Raises:
            httpx.HTTPError: If the API request fails
        """
        model_name = model or self.default_model
        
        payload = {
            "model": model_name,
            "prompt": prompt,
            "stream": False
        }
        
        # Add optional parameters
        options = {}
        if max_tokens is not None:
            options["num_predict"] = max_tokens
        if temperature is not None:
            options["temperature"] = temperature
        if options:
            payload["options"] = options
        
        logger.info(f"Generating text with model: {model_name}")
        
        try:
            response = await self.client.post(
                f"{self.base_url}/api/generate",
                json=payload
            )
            response.raise_for_status()
            result = response.json()
            
            return {
                "text": result.get("response", ""),
                "model": model_name,
                "prompt": prompt
            }
        except httpx.HTTPError as e:
            logger.error(f"Error calling Ollama API: {e}")
            raise
    
    async def chat(
        self,
        messages: List[Dict[str, str]],
        model: Optional[str] = None,
        temperature: Optional[float] = None
    ) -> Dict[str, Any]:
        """Chat completion using Ollama.
        
        Args:
            messages: List of message dictionaries with 'role' and 'content'
            model: Model to use (overrides default)
            temperature: Sampling temperature
            
        Returns:
            Dictionary with response message and metadata
            
        Raises:
            httpx.HTTPError: If the API request fails
        """
        model_name = model or self.default_model
        
        payload = {
            "model": model_name,
            "messages": messages,
            "stream": False
        }
        
        # Add optional parameters
        if temperature is not None:
            payload["options"] = {"temperature": temperature}
        
        logger.info(f"Chatting with model: {model_name}")
        
        try:
            response = await self.client.post(
                f"{self.base_url}/api/chat",
                json=payload
            )
            response.raise_for_status()
            result = response.json()
            
            return {
                "response": result.get("message", {}).get("content", ""),
                "model": model_name,
                "messages": messages
            }
        except httpx.HTTPError as e:
            logger.error(f"Error calling Ollama API: {e}")
            raise
    
    async def embed(
        self,
        text: str,
        model: Optional[str] = None
    ) -> Dict[str, Any]:
        """Generate embeddings for text using Ollama.
        
        Args:
            text: Text to embed
            model: Model to use (overrides default)
            
        Returns:
            Dictionary with embedding vector and metadata
            
        Raises:
            httpx.HTTPError: If the API request fails
        """
        model_name = model or self.default_model
        
        payload = {
            "model": model_name,
            "prompt": text
        }
        
        logger.info(f"Generating embeddings with model: {model_name}")
        
        try:
            response = await self.client.post(
                f"{self.base_url}/api/embeddings",
                json=payload
            )
            response.raise_for_status()
            result = response.json()
            
            return {
                "embedding": result.get("embedding", []),
                "model": model_name,
                "text": text
            }
        except httpx.HTTPError as e:
            logger.error(f"Error calling Ollama API: {e}")
            raise
    
    async def close(self):
        """Close the HTTP client."""
        await self.client.aclose()
