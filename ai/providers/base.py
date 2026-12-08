from abc import ABC, abstractmethod


class AIProvider(ABC):
    """
    Base contract for AI providers.

    Every AI provider integrated into the framework
    must implement the generate method.
    """

    @abstractmethod
    def generate(self, prompt: str) -> str:
        """
        Generate a response using the configured AI provider.

        Args:
            prompt: Input instructions sent to the AI model.

        Returns:
            Generated text response.
        """
        raise NotImplementedError