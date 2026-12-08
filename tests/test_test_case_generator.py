
import pytest
from unittest.mock import Mock

from core.test_case_generator import TestCaseGenerator


def create_valid_test_case():
    return {
        "id": "TC001",
        "title": "Login exitoso",
        "steps": ["Ingresar credenciales válidas"],
        "expected_result": "Se muestra la pantalla principal"
    }


def create_generator(response):
    ai_provider = Mock()
    ai_provider.generate_json.return_value = response
    return TestCaseGenerator(ai_provider), ai_provider


def test_generate_returns_valid_test_cases():
    generator, ai_provider = create_generator({
        "test_cases": [create_valid_test_case()]
    })

    result = generator.generate("El usuario puede iniciar sesión")

    assert result["test_cases"][0]["id"] == "TC001"
    ai_provider.generate_json.assert_called_once()


def test_generate_rejects_empty_requirement():
    generator, ai_provider = create_generator({})

    with pytest.raises(ValueError, match="Requirement cannot be empty"):
        generator.generate("")

    ai_provider.generate_json.assert_not_called()


def test_generate_rejects_missing_test_cases():
    generator, _ = create_generator({"other": []})

    with pytest.raises(ValueError, match="does not contain test_cases"):
        generator.generate("El usuario puede iniciar sesión")


def test_generate_rejects_test_cases_with_wrong_type():
    generator, _ = create_generator({
        "test_cases": "not a list"
    })

    with pytest.raises(ValueError, match="must be a list"):
        generator.generate("El usuario puede iniciar sesión")


def test_generate_rejects_invalid_response_type():
    generator, _ = create_generator(["invalid response"])

    with pytest.raises(ValueError, match="must be a dictionary"):
        generator.generate("El usuario puede iniciar sesión")


def test_generate_rejects_test_case_with_wrong_type():
    generator, _ = create_generator({
        "test_cases": ["invalid test case"]
    })

    with pytest.raises(ValueError, match="must be a dictionary"):
        generator.generate("El usuario puede iniciar sesión")


def test_generate_rejects_missing_required_field():
    test_case = create_valid_test_case()
    del test_case["title"]

    generator, _ = create_generator({
        "test_cases": [test_case]
    })

    with pytest.raises(ValueError, match="missing field: title"):
        generator.generate("El usuario puede iniciar sesión")


@pytest.mark.parametrize("field", [
    "id",
    "title",
    "expected_result"
])
def test_generate_rejects_empty_required_fields(field):
    test_case = create_valid_test_case()
    test_case[field] = ""

    generator, _ = create_generator({
        "test_cases": [test_case]
    })

    with pytest.raises(ValueError, match=f"invalid field: {field}"):
        generator.generate("El usuario puede iniciar sesión")


def test_generate_rejects_steps_with_wrong_type():
    test_case = create_valid_test_case()
    test_case["steps"] = "not a list"

    generator, _ = create_generator({
        "test_cases": [test_case]
    })

    with pytest.raises(ValueError, match="non-empty steps list"):
        generator.generate("El usuario puede iniciar sesión")


def test_generate_rejects_empty_steps():
    test_case = create_valid_test_case()
    test_case["steps"] = []

    generator, _ = create_generator({
        "test_cases": [test_case]
    })

    with pytest.raises(ValueError, match="non-empty steps list"):
        generator.generate("El usuario puede iniciar sesión")


def test_generate_rejects_invalid_step():
    test_case = create_valid_test_case()
    test_case["steps"] = [""]

    generator, _ = create_generator({
        "test_cases": [test_case]
    })

    with pytest.raises(ValueError, match="contains invalid steps"):
        generator.generate("El usuario puede iniciar sesión")
def test_generate_rejects_empty_test_cases():
    generator, _ = create_generator({
        "test_cases": []
    })

    with pytest.raises(ValueError, match="test_cases cannot be empty"):
        generator.generate("El usuario puede iniciar sesión")