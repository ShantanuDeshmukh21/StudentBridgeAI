import pytest

from studentbridge.features.email_drafter import (
    EmailDraftRequest,
    EmailDraftValidationError,
    generate_email_draft,
)
from studentbridge.responsible_ai import AI_DISCLAIMER


class _FakeClient:
    def __init__(self, response_text="Subject: Deadline Extension Request\n\nDear Professor..."):
        self.response_text = response_text
        self.last_call = None

    def generate(self, system_prompt, user_prompt):
        self.last_call = (system_prompt, user_prompt)
        return self.response_text


def _request(**overrides):
    defaults = dict(
        recipient_type="my Organic Chemistry professor",
        purpose="Requesting a deadline extension",
        key_points="I was sick last week, I have a doctor's note",
        tone="Professional and polite",
        sender_name="Jordan Lee",
    )
    defaults.update(overrides)
    return EmailDraftRequest(**defaults)


def test_generate_email_draft_returns_email_with_disclaimer():
    client = _FakeClient()

    result = generate_email_draft(_request(), client)

    assert "Subject: Deadline Extension Request" in result.email
    assert AI_DISCLAIMER in result.email
    assert result.warnings == []
    assert "my Organic Chemistry professor" in client.last_call[1]
    assert "Jordan Lee" in client.last_call[1]


def test_generate_email_draft_flags_sensitive_data():
    client = _FakeClient()
    request = _request(key_points="my SSN is 123-45-6789")

    result = generate_email_draft(request, client)

    assert any("Social Security" in w for w in result.warnings)


@pytest.mark.parametrize(
    "overrides,expected_message",
    [
        ({"recipient_type": "  "}, "who this email is for"),
        ({"purpose": ""}, "purpose of the email"),
        ({"key_points": "   "}, "key points"),
    ],
)
def test_generate_email_draft_validates_input(overrides, expected_message):
    client = _FakeClient()
    request = _request(**overrides)

    with pytest.raises(EmailDraftValidationError, match=expected_message):
        generate_email_draft(request, client)
