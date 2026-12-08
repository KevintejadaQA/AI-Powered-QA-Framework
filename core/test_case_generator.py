
class TestCaseGenerator:
    __test__ = False

    """
    Generate functional test cases using an AI provider.
    """

    def __init__(self, ai_provider):
        self.ai_provider = ai_provider

    def generate(self, requirement: str) -> dict:
        """
        Generate structured test cases from a functional requirement.
        """

        if not requirement or not requirement.strip():
            raise ValueError("Requirement cannot be empty.")

        prompt = f"""
You are an experienced QA Engineer.

Analyze the following functional requirement:

{requirement}

Generate functional test cases.

Return ONLY a valid JSON object using this structure:

{{
    "test_cases": [
        {{
            "id": "TC001",
            "title": "Test case title",
            "steps": [
                "Step 1",
                "Step 2"
            ],
            "expected_result": "Expected result"
        }}
    ]
}}

Requirements:
- Generate positive and negative scenarios when applicable.
- Use clear and executable steps.
- Include expected results.
- Do not invent application features that are not described.
- Answer in Spanish.
"""

        result = self.ai_provider.generate_json(prompt)

        if not isinstance(result, dict):
            raise ValueError("AI response must be a dictionary.")

        if "test_cases" not in result:
            raise ValueError(
                "AI response does not contain test_cases."
            )

        test_cases = result["test_cases"]

        if not isinstance(test_cases, list):
            raise ValueError("test_cases must be a list.")

        if not test_cases:
             raise ValueError("test_cases cannot be empty.")

        for index, test_case in enumerate(test_cases):

            if not isinstance(test_case, dict):
                raise ValueError(
                    f"Test case at index {index} must be a dictionary."
                )

            required_fields = [
                "id",
                "title",
                "steps",
                "expected_result"
            ]

            for field in required_fields:
                if field not in test_case:
                    raise ValueError(
                        f"Test case at index {index} is missing field: {field}."
                    )

            for field in ["id", "title", "expected_result"]:
                value = test_case[field]

                if not isinstance(value, str) or not value.strip():
                    raise ValueError(
                        f"Test case at index {index} has invalid field: {field}."
                    )

            steps = test_case["steps"]

            if not isinstance(steps, list) or not steps:
                raise ValueError(
                    f"Test case at index {index} must have a non-empty steps list."
                )

            if any(
                not isinstance(step, str) or not step.strip()
                for step in steps
            ):
                raise ValueError(
                    f"Test case at index {index} contains invalid steps."
                )

        return result
