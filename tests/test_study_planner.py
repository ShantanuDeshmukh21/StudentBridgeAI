import pytest

from studentbridge.features.study_planner import (
    StudyPlanRequest,
    StudyPlanValidationError,
    generate_study_plan,
)
from studentbridge.responsible_ai import AI_DISCLAIMER


class _FakeClient:
    def __init__(self, response_text="Week 1: focus on Calculus fundamentals..."):
        self.response_text = response_text
        self.last_call = None

    def generate(self, system_prompt, user_prompt):
        self.last_call = (system_prompt, user_prompt)
        return self.response_text


def _request(**overrides):
    defaults = dict(subjects="Calculus II", deadlines="Midterm on March 12", hours_per_week=10, notes="")
    defaults.update(overrides)
    return StudyPlanRequest(**defaults)


def test_generate_study_plan_returns_plan_with_disclaimer():
    client = _FakeClient()

    result = generate_study_plan(_request(), client)

    assert "Week 1: focus on Calculus fundamentals..." in result.plan
    assert AI_DISCLAIMER in result.plan
    assert result.warnings == []
    assert "Calculus II" in client.last_call[1]
    assert "Midterm on March 12" in client.last_call[1]


def test_generate_study_plan_flags_sensitive_data():
    client = _FakeClient()
    request = _request(notes="my SSN is 123-45-6789")

    result = generate_study_plan(request, client)

    assert any("Social Security" in w for w in result.warnings)


@pytest.mark.parametrize(
    "overrides,expected_message",
    [
        ({"subjects": "  "}, "subject or course"),
        ({"deadlines": ""}, "deadline or exam date"),
        ({"hours_per_week": 0}, "greater than zero"),
    ],
)
def test_generate_study_plan_validates_input(overrides, expected_message):
    client = _FakeClient()
    request = _request(**overrides)

    with pytest.raises(StudyPlanValidationError, match=expected_message):
        generate_study_plan(request, client)
