import pytest

from studentbridge.features.task_prioritizer import (
    TaskPrioritizerRequest,
    TaskPrioritizerValidationError,
    generate_task_priorities,
)
from studentbridge.responsible_ai import AI_DISCLAIMER


class _FakeClient:
    def __init__(self, response_text="Here is your prioritized plan..."):
        self.response_text = response_text
        self.last_call = None

    def generate(self, system_prompt, user_prompt):
        self.last_call = (system_prompt, user_prompt)
        return self.response_text


def _request(**overrides):
    defaults = dict(
        task_list="finish problem set 3, email professor, apply to internships, clean apartment",
        available_time="5 hours today",
        additional_context="",
    )
    defaults.update(overrides)
    return TaskPrioritizerRequest(**defaults)


def test_generate_task_priorities_returns_plan_with_disclaimer():
    client = _FakeClient()

    result = generate_task_priorities(_request(), client)

    assert "Here is your prioritized plan..." in result.plan
    assert AI_DISCLAIMER in result.plan
    assert result.warnings == []
    assert "finish problem set 3" in client.last_call[1]
    assert "5 hours today" in client.last_call[1]


def test_generate_task_priorities_flags_sensitive_data():
    client = _FakeClient()
    request = _request(additional_context="my SSN is 123-45-6789")

    result = generate_task_priorities(request, client)

    assert any("Social Security" in w for w in result.warnings)


def test_generate_task_priorities_validates_input():
    client = _FakeClient()
    request = _request(task_list="   ")

    with pytest.raises(TaskPrioritizerValidationError, match="tasks you'd like help prioritizing"):
        generate_task_priorities(request, client)
