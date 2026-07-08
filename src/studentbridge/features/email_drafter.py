"""Business logic for the Email Drafter feature. No API calls or UI code here."""
from __future__ import annotations

from dataclasses import dataclass

from studentbridge.claude_client import ClaudeClientProtocol
from studentbridge.prompts.email_drafter import build_user_prompt
from studentbridge.responsible_ai import BASE_SYSTEM_PROMPT, find_sensitive_data_warnings, with_disclaimer


class EmailDraftValidationError(ValueError):
    """Raised when the email draft request is missing required information."""


@dataclass
class EmailDraftRequest:
    recipient_type: str
    purpose: str
    key_points: str
    tone: str = "Professional and polite"
    sender_name: str = ""


@dataclass
class EmailDraftResult:
    email: str
    warnings: list[str]


def validate_request(request: EmailDraftRequest) -> None:
    """Raise EmailDraftValidationError if required fields are missing. Callers (e.g. the
    Streamlit page) should call this before constructing a ClaudeClient, so invalid input
    is rejected without requiring API access."""
    if not request.recipient_type.strip():
        raise EmailDraftValidationError("Please specify who this email is for (e.g. a professor, a recruiter).")
    if not request.purpose.strip():
        raise EmailDraftValidationError("Please describe the purpose of the email.")
    if not request.key_points.strip():
        raise EmailDraftValidationError("Please list the key points the email should cover.")


def generate_email_draft(request: EmailDraftRequest, client: ClaudeClientProtocol) -> EmailDraftResult:
    """Draft an email via Claude. `client` needs only a `.generate(system_prompt,
    user_prompt)` method, so tests can inject a fake without touching the real API."""
    validate_request(request)

    warnings = find_sensitive_data_warnings(
        f"{request.purpose} {request.key_points} {request.sender_name}"
    )

    user_prompt = build_user_prompt(
        recipient_type=request.recipient_type,
        purpose=request.purpose,
        key_points=request.key_points,
        tone=request.tone,
        sender_name=request.sender_name,
    )
    raw_email = client.generate(system_prompt=BASE_SYSTEM_PROMPT, user_prompt=user_prompt)
    return EmailDraftResult(email=with_disclaimer(raw_email), warnings=warnings)
