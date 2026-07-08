import httpx
import pytest
from anthropic import APIError

from studentbridge.claude_client import ClaudeClient, ClaudeClientError
from studentbridge.config import Settings


def _settings(api_key="test-key"):
    return Settings(anthropic_api_key=api_key, model="claude-sonnet-4-6", max_tokens=512, temperature=0.5)


class _FakeTextBlock:
    def __init__(self, text):
        self.type = "text"
        self.text = text


class _FakeResponse:
    def __init__(self, text):
        self.content = [_FakeTextBlock(text)]


class _FakeMessagesClient:
    def __init__(self, response_text="hello from Claude"):
        self.response_text = response_text
        self.last_call_kwargs = None

    def create(self, **kwargs):
        self.last_call_kwargs = kwargs
        return _FakeResponse(self.response_text)


class _FailingMessagesClient:
    def create(self, **kwargs):
        raise APIError("boom", request=httpx.Request("POST", "https://api.anthropic.com/v1/messages"), body=None)


def test_missing_api_key_raises_without_injected_client():
    with pytest.raises(ClaudeClientError, match="ANTHROPIC_API_KEY"):
        ClaudeClient(settings=_settings(api_key=None))


def test_generate_returns_text_and_forwards_settings():
    fake = _FakeMessagesClient(response_text="here is your study plan")
    client = ClaudeClient(settings=_settings(), messages_client=fake)

    result = client.generate(system_prompt="system", user_prompt="user question")

    assert result == "here is your study plan"
    assert fake.last_call_kwargs["model"] == "claude-sonnet-4-6"
    assert fake.last_call_kwargs["max_tokens"] == 512
    assert fake.last_call_kwargs["temperature"] == 0.5
    assert fake.last_call_kwargs["system"] == "system"
    assert fake.last_call_kwargs["messages"] == [{"role": "user", "content": "user question"}]


def test_generate_wraps_api_errors():
    client = ClaudeClient(settings=_settings(), messages_client=_FailingMessagesClient())

    with pytest.raises(ClaudeClientError, match="Claude API request failed"):
        client.generate(system_prompt="system", user_prompt="user question")
