"""Business logic for the Internship Prep feature. No API calls or UI code here."""
from __future__ import annotations

from dataclasses import dataclass

from studentbridge.claude_client import ClaudeClientProtocol
from studentbridge.prompts.internship_prep import build_user_prompt
from studentbridge.responsible_ai import BASE_SYSTEM_PROMPT, find_sensitive_data_warnings, with_disclaimer


class InternshipPrepValidationError(ValueError):
    """Raised when the internship prep request is missing required information."""


@dataclass
class InternshipPrepRequest:
    target_role: str
    prep_focus: str
    background: str
    specific_questions: str = ""


@dataclass
class InternshipPrepResult:
    guidance: str
    warnings: list[str]


def validate_request(request: InternshipPrepRequest) -> None:
    """Raise InternshipPrepValidationError if required fields are missing. Callers (e.g.
    the Streamlit page) should call this before constructing a ClaudeClient, so invalid
    input is rejected without requiring API access."""
    if not request.target_role.strip():
        raise InternshipPrepValidationError("Please describe the internship role or field you're targeting.")
    if not request.prep_focus.strip():
        raise InternshipPrepValidationError("Please select a focus area for this prep session.")
    if not request.background.strip():
        raise InternshipPrepValidationError(
            "Please share some relevant background (experience, coursework, or skills)."
        )


def generate_internship_prep(request: InternshipPrepRequest, client: ClaudeClientProtocol) -> InternshipPrepResult:
    """Produce prep guidance via Claude. `client` needs only a `.generate(system_prompt,
    user_prompt)` method, so tests can inject a fake without touching the real API."""
    validate_request(request)

    warnings = find_sensitive_data_warnings(f"{request.background} {request.specific_questions}")

    user_prompt = build_user_prompt(
        target_role=request.target_role,
        prep_focus=request.prep_focus,
        background=request.background,
        specific_questions=request.specific_questions,
    )
    raw_guidance = client.generate(system_prompt=BASE_SYSTEM_PROMPT, user_prompt=user_prompt)
    return InternshipPrepResult(guidance=with_disclaimer(raw_guidance), warnings=warnings)
