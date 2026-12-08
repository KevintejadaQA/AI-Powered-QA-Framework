
import json
import requests

from ai.providers.base import AIProvider


class OllamaProvider(AIProvider):
    """
    AI provider implementation using a local Ollama instance.
    """

    def __init__(
        self,
        model: str = "qwen2.5-coder:3b",
        base_url: str = "http://127.0.0.1:11434",
        timeout: int = 180,
    ):
        self.model = model
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def _request(self, prompt: str, json_mode: bool = False) -> str:
        """Send a prompt to Ollama and return its response."""

        if not prompt or not prompt.strip():
            raise ValueError("Prompt cannot be empty.")

        url = f"{self.base_url}/api/generate"

        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
        }

        if json_mode:
            payload["format"] = "json"

        try:
            response = requests.post(
                url,
                json=payload,
                timeout=self.timeout,
            )

            response.raise_for_status()

            result = response.json()
            generated_text = result.get("response")

            if (
                not isinstance(generated_text, str)
                or not generated_text.strip()
            ):
                raise RuntimeError(
                    "Ollama returned an empty or invalid response."
                )

            return generated_text

        except requests.exceptions.Timeout as error:
            raise RuntimeError(
                f"Ollama request timed out after {self.timeout} seconds."
            ) from error

        except requests.exceptions.ConnectionError as error:
            raise RuntimeError(
                "Could not connect to Ollama. Check whether Ollama is running."
            ) from error

        except requests.exceptions.HTTPError as error:
            raise RuntimeError(
                f"Ollama returned an HTTP error: {error}"
            ) from error

    def generate(self, prompt: str) -> str:
        """Generate a regular text response."""

        return self._request(prompt)

    def generate_json(self, prompt: str) -> dict:
        """Generate and parse a JSON object using Ollama."""

        generated_text = self._request(prompt, json_mode=True)

        try:
            result = json.loads(generated_text)

        except json.JSONDecodeError as error:
            raise RuntimeError(
                "Ollama returned an invalid JSON response."
            ) from error

        if not isinstance(result, dict):
            raise RuntimeError(
                "Ollama JSON response must be an object."
            )

        return result
