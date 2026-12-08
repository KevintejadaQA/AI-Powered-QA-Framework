
import pytest
from unittest.mock import Mock, patch

from ai.providers.ollama_provider import OllamaProvider


@patch("ai.providers.ollama_provider.requests.post")
def test_generate_json_returns_dictionary(mock_post):
    mock_response = Mock()
    mock_response.json.return_value = {
        "response": '{"test_cases": []}'
    }
    mock_post.return_value = mock_response

    provider = OllamaProvider()

    result = provider.generate_json("Generate test cases")

    assert result == {"test_cases": []}

    payload = mock_post.call_args.kwargs["json"]

    assert payload["format"] == "json"
    assert payload["stream"] is False


@patch("ai.providers.ollama_provider.requests.post")
def test_generate_json_rejects_invalid_json(mock_post):
    mock_response = Mock()
    mock_response.json.return_value = {
        "response": "This is not JSON"
    }
    mock_post.return_value = mock_response

    provider = OllamaProvider()

    with pytest.raises(RuntimeError, match="invalid JSON"):
        provider.generate_json("Generate test cases")


@patch("ai.providers.ollama_provider.requests.post")
def test_generate_json_rejects_json_array(mock_post):
    mock_response = Mock()
    mock_response.json.return_value = {
        "response": '[{"id": "TC001"}]'
    }
    mock_post.return_value = mock_response

    provider = OllamaProvider()

    with pytest.raises(RuntimeError, match="must be an object"):
        provider.generate_json("Generate test cases")


@patch("ai.providers.ollama_provider.requests.post")
def test_generate_json_rejects_empty_prompt(mock_post):
    provider = OllamaProvider()

    with pytest.raises(ValueError):
        provider.generate_json("")

    mock_post.assert_not_called()
