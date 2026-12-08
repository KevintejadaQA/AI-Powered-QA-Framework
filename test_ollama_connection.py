
from ai.providers.ollama_provider import OllamaProvider

provider = OllamaProvider()

print("Probando conexión con Ollama...")

response = provider.generate(
    "Respondé solamente: Ollama funciona correctamente."
)

print("\nRespuesta del modelo:")
print(response)
