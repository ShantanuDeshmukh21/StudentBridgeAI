"""Business logic for the Task Prioritizer feature. No API calls or UI code here."""
from __future__ import annotations

from dataclasses import dataclass

from studentbridge.claude_client import ClaudeClientProtocol
from studentbridge.prompts.task_prioritizer import build_user_prompt
from studentbridge.responsible_ai import BASE_SYSTEM_PROMPT, find_sensitive_data_warnings, with_disclaimer


class TaskPrioritizerValidationError(ValueError):
    """Raised when the task prioritizer request is missing required information."""


@dataclass
class TaskPrioritizerRequest:
    task_list: str
    available_time: str = ""
    additional_context: str = ""


@dataclass
class TaskPrioritizerResult:
    plan: str
    warnings: list[str]


def validate_request(request: TaskPrioritizerRequest) -> None:
    """Raise TaskPrioritizerValidationError if required fields are missing. Callers (e.g.
    the Streamlit page) should call this before constructing a ClaudeClient, so invalid
    input is rejected without requiring API access."""
    if not request.task_list.strip():
        raise TaskPrioritizerValidationError("Please list the tasks you'd like help prioritizing.")


def generate_task_priorities(request: TaskPrioritizerRequest, client: ClaudeClientProtocol) -> TaskPrioritizerResult:
    """Produce a prioritized action plan via Claude. `client` needs only a `.generate(system_prompt,
    user_prompt)` method, so tests can inject a fake without touching the real API."""
    validate_request(request)

    warnings = find_sensitive_data_warnings(f"{request.task_list} {request.additional_context}")

    user_prompt = build_user_prompt(
        task_list=request.task_list,
        available_time=request.available_time,
        additional_context=request.additional_context,
    )
    raw_plan = client.generate(system_prompt=BASE_SYSTEM_PROMPT, user_prompt=user_prompt)
    return TaskPrioritizerResult(plan=with_disclaimer(raw_plan), warnings=warnings)
