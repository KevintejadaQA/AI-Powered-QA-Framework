
import json

from ai.providers.ollama_provider import OllamaProvider
from core.test_case_generator import TestCaseGenerator


def main():
    print("Inicializando proveedor Ollama...")

    provider = OllamaProvider(timeout=180)

    print("Inicializando TestCaseGenerator...")

    generator = TestCaseGenerator(provider)

    requirement = """
    El sistema debe permitir que un usuario inicie sesión
    utilizando su correo electrónico y contraseña.

    Si las credenciales son correctas, debe permitir el acceso.
    Si las credenciales son incorrectas, debe mostrar un mensaje
    de error sin permitir el ingreso.
    """

    print("\nEnviando requerimiento a Qwen...\n")

    result = generator.generate(requirement)

    print("GENERACIÓN EXITOSA")
    print("=" * 50)

    print(json.dumps(
        result,
        indent=4,
        ensure_ascii=False
    ))

    print("=" * 50)

    print(
        f"\nTotal de casos generados: "
        f"{len(result['test_cases'])}"
    )


if __name__ == "__main__":
    main()
