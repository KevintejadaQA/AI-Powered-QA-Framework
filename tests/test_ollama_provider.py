
import pytest
import requests

from unittest.mock import Mock, patch

from ai.providers.ollama_provider import OllamaProvider


def test_ollama_provider_initialization():
    provider = OllamaProvider()

    assert provider.model == "qwen2.5-coder:3b"
    assert provider.base_url == "http://127.0.0.1:11434"
    assert provider.timeout == 180


@patch("ai.providers.ollama_provider.requests.post")
def test_generate_returns_ai_response(mock_post):
    mock_response = Mock()
    mock_response.json.return_value = {
        "response": "QA framework is working"
    }
    mock_post.return_value = mock_response

    provider = OllamaProvider()

    result = provider.generate("Test prompt")

    assert result == "QA framework is working"

    mock_post.assert_called_once_with(
        "http://127.0.0.1:11434/api/generate",
        json={
            "model": "qwen2.5-coder:3b",
            "prompt": "Test prompt",
            "stream": False,
        },
        timeout=180,
    )


@patch("ai.providers.ollama_provider.requests.post")
def test_generate_rejects_empty_prompt(mock_post):
    provider = OllamaProvider()

    with pytest.raises(ValueError):
        provider.generate("")

    mock_post.assert_not_called()


@patch("ai.providers.ollama_provider.requests.post")
def test_generate_handles_connection_error(mock_post):
    mock_post.side_effect = requests.exceptions.ConnectionError()

    provider = OllamaProvider()

    with pytest.raises(RuntimeError, match="Could not connect to Ollama"):
        provider.generate("Test prompt")


@patch("ai.providers.ollama_provider.requests.post")
def test_generate_handles_timeout(mock_post):
    mock_post.side_effect = requests.exceptions.Timeout()

    provider = OllamaProvider()

    with pytest.raises(RuntimeError, match="timed out"):
        provider.generate("Test prompt")


@patch("ai.providers.ollama_provider.requests.post")
def test_generate_handles_http_error(mock_post):
    mock_response = Mock()
    mock_response.raise_for_status.side_effect = (
        requests.exceptions.HTTPError("404 Client Error")
    )
    mock_post.return_value = mock_response

    provider = OllamaProvider()

    with pytest.raises(RuntimeError, match="HTTP error"):
        provider.generate("Test prompt")


@patch("ai.providers.ollama_provider.requests.post")
def test_generate_rejects_empty_response(mock_post):
    mock_response = Mock()
    mock_response.json.return_value = {"response": ""}
    mock_post.return_value = mock_response

    provider = OllamaProvider()

    with pytest.raises(RuntimeError, match="empty or invalid response"):
        provider.generate("Test prompt")
