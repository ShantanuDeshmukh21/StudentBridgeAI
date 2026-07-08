"""Business logic for the Study Planner feature. No API calls or UI code here."""
from __future__ import annotations

from dataclasses import dataclass

from studentbridge.claude_client import ClaudeClientProtocol
from studentbridge.prompts.study_planner import build_user_prompt
from studentbridge.responsible_ai import BASE_SYSTEM_PROMPT, find_sensitive_data_warnings, with_disclaimer


class StudyPlanValidationError(ValueError):
    """Raised when the study plan request is missing required information."""


@dataclass
class StudyPlanRequest:
    subjects: str
    deadlines: str
    hours_per_week: int
    notes: str = ""


@dataclass
class StudyPlanResult:
    plan: str
    warnings: list[str]


def validate_request(request: StudyPlanRequest) -> None:
    """Raise StudyPlanValidationError if required fields are missing. Callers (e.g. the
    Streamlit page) should call this before constructing a ClaudeClient, so invalid input
    is rejected without requiring API access."""
    if not request.subjects.strip():
        raise StudyPlanValidationError("Please list at least one subject or course.")
    if not request.deadlines.strip():
        raise StudyPlanValidationError("Please provide at least one deadline or exam date.")
    if request.hours_per_week <= 0:
        raise StudyPlanValidationError("Available study hours per week must be greater than zero.")


def generate_study_plan(request: StudyPlanRequest, client: ClaudeClientProtocol) -> StudyPlanResult:
    """Build a study plan via Claude. `client` needs only a `.generate(system_prompt,
    user_prompt)` method, so tests can inject a fake without touching the real API."""
    validate_request(request)

    warnings = find_sensitive_data_warnings(f"{request.subjects} {request.deadlines} {request.notes}")

    user_prompt = build_user_prompt(
        subjects=request.subjects,
        deadlines=request.deadlines,
        hours_per_week=request.hours_per_week,
        notes=request.notes,
    )
    raw_plan = client.generate(system_prompt=BASE_SYSTEM_PROMPT, user_prompt=user_prompt)
    return StudyPlanResult(plan=with_disclaimer(raw_plan), warnings=warnings)
