"""Cross-cutting responsible AI guardrails applied to every feature.

See docs/RESPONSIBLE_AI.md for the policy this module implements.
"""
from __future__ import annotations

import re

AI_DISCLAIMER = (
    "AI-generated draft. Review before use, and verify any dates, policies, or "
    "requirements with official sources (your institution, employer, or the original posting)."
)

BASE_SYSTEM_PROMPT = (
    "You are StudentBridge AI, an assistant that helps students with study planning, "
    "academic organization, professional email drafting, internship preparation, and task "
    "prioritization. Follow these rules:\n"
    "- Do not present speculation as fact. If you are uncertain, say so explicitly.\n"
    "- Do not claim to know a student's specific institution, courses, deadlines, or policies "
    "unless the user has stated them directly in their request.\n"
    "- Do not provide legal, financial, medical, or licensed career-counseling advice; if asked, "
    "say this is outside your scope and suggest the appropriate professional.\n"
    "- Do not assume a student's background, demographics, or prior achievements.\n"
    "- Produce drafts for the student to review and personalize, not final content to be sent "
    "or submitted automatically."
)

# Heuristic, best-effort checks — not exhaustive. They exist to warn the user
# before sensitive data is sent to the API, not to guarantee detection.
_SENSITIVE_PATTERNS = {
    "Social Security Number": re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),
    "credit card number": re.compile(r"\b(?:\d{4}[ -]?){3}\d{4}\b"),
}


def find_sensitive_data_warnings(text: str) -> list[str]:
    """Return a warning for each pattern of likely sensitive data found in `text`."""
    warnings = []
    for label, pattern in _SENSITIVE_PATTERNS.items():
        if pattern.search(text):
            warnings.append(
                f"Your input looks like it may contain a {label}. Please remove sensitive "
                "personal data before submitting."
            )
    return warnings


def with_disclaimer(output: str) -> str:
    """Append the standard AI-generated-content disclaimer to a feature's output."""
    return f"{output}\n\n---\n{AI_DISCLAIMER}"
