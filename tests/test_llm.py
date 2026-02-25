import pytest
from unittest.mock import AsyncMock, patch
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


@pytest.fixture
def mock_ollama_client():
    """Mock Ollama client for testing."""
    with patch("app.routers.llm.OllamaClient") as mock:
        client_instance = AsyncMock()
        mock.return_value = client_instance
        yield client_instance


def test_generate_endpoint(mock_ollama_client):
    """Test the text generation endpoint with mocked Ollama."""
    # Setup mock response
    mock_ollama_client.generate.return_value = {
        "text": "This is a generated response.",
        "model": "llama3",
        "prompt": "Hello, how are you?"
    }
    mock_ollama_client.close.return_value = None
    
    # Make request
    response = client.post(
        "/api/v1/generate",
        json={
            "prompt": "Hello, how are you?",
            "temperature": 0.7
        }
    )
    
    # Assertions
    assert response.status_code == 200
    data = response.json()
    assert "generated_text" in data
    assert "model" in data
    assert data["prompt"] == "Hello, how are you?"


def test_chat_endpoint(mock_ollama_client):
    """Test the chat completion endpoint with mocked Ollama."""
    # Setup mock response
    mock_ollama_client.chat.return_value = {
        "response": "I'm doing well, thank you!",
        "model": "llama3",
        "messages": [{"role": "user", "content": "How are you?"}]
    }
    mock_ollama_client.close.return_value = None
    
    # Make request
    response = client.post(
        "/api/v1/chat",
        json={
            "messages": [
                {"role": "user", "content": "How are you?"}
            ]
        }
    )
    
    # Assertions
    assert response.status_code == 200
    data = response.json()
    assert "response" in data
    assert "model" in data
    assert len(data["messages"]) == 1


def test_embed_endpoint(mock_ollama_client):
    """Test the embeddings endpoint with mocked Ollama."""
    # Setup mock response
    mock_ollama_client.embed.return_value = {
        "embedding": [0.1, 0.2, 0.3, 0.4, 0.5],
        "model": "llama3",
        "text": "Sample text for embedding"
    }
    mock_ollama_client.close.return_value = None
    
    # Make request
    response = client.post(
        "/api/v1/embed",
        json={
            "text": "Sample text for embedding"
        }
    )
    
    # Assertions
    assert response.status_code == 200
    data = response.json()
    assert "embedding" in data
    assert "model" in data
    assert isinstance(data["embedding"], list)
    assert len(data["embedding"]) == 5


def test_generate_with_invalid_temperature(mock_ollama_client):
    """Test that invalid temperature values are rejected."""
    response = client.post(
        "/api/v1/generate",
        json={
            "prompt": "Test prompt",
            "temperature": 3.0  # Invalid: too high
        }
    )
    
    assert response.status_code == 422  # Validation error
