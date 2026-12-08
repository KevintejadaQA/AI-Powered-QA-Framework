import pytest

from ai.providers.base import AIProvider


def test_ai_provider_cannot_be_instantiated():
    with pytest.raises(TypeError):
        AIProvider()


def test_ai_provider_requires_generate_implementation():

    class IncompleteProvider(AIProvider):
        pass

    with pytest.raises(TypeError):
        IncompleteProvider()