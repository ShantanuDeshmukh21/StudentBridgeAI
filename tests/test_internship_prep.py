import pytest

from studentbridge.features.internship_prep import (
    InternshipPrepRequest,
    InternshipPrepValidationError,
    generate_internship_prep,
)
from studentbridge.responsible_ai import AI_DISCLAIMER


class _FakeClient:
    def __init__(self, response_text="Here is feedback on your resume..."):
        self.response_text = response_text
        self.last_call = None

    def generate(self, system_prompt, user_prompt):
        self.last_call = (system_prompt, user_prompt)
        return self.response_text


def _request(**overrides):
    defaults = dict(
        target_role="Software Engineering Intern at a mid-size fintech",
        prep_focus="Resume feedback",
        background="Sophomore CS major, one class project in Python",
        specific_questions="",
    )
    defaults.update(overrides)
    return InternshipPrepRequest(**defaults)


def test_generate_internship_prep_returns_guidance_with_disclaimer():
    client = _FakeClient()

    result = generate_internship_prep(_request(), client)

    assert "Here is feedback on your resume..." in result.guidance
    assert AI_DISCLAIMER in result.guidance
    assert result.warnings == []
    assert "Software Engineering Intern at a mid-size fintech" in client.last_call[1]
    assert "Resume feedback" in client.last_call[1]


def test_generate_internship_prep_flags_sensitive_data():
    client = _FakeClient()
    request = _request(specific_questions="my SSN is 123-45-6789")

    result = generate_internship_prep(request, client)

    assert any("Social Security" in w for w in result.warnings)


@pytest.mark.parametrize(
    "overrides,expected_message",
    [
        ({"target_role": "  "}, "internship role or field"),
        ({"prep_focus": ""}, "focus area"),
        ({"background": ""}, "relevant background"),
    ],
)
def test_generate_internship_prep_validates_input(overrides, expected_message):
    client = _FakeClient()
    request = _request(**overrides)

    with pytest.raises(InternshipPrepValidationError, match=expected_message):
        generate_internship_prep(request, client)
