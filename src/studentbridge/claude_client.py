"""Single point of contact with the Anthropic Claude API.

Every feature service calls Claude through this wrapper, so model selection,
token limits, and error handling stay consistent and live in one place.
"""
from __future__ import annotations

from typing import Protocol

from anthropic import Anthropic, APIError

from studentbridge.config import Settings, load_settings


class ClaudeClientError(RuntimeError):
    """Raised when the client is misconfigured or the API call fails."""


class MessagesClient(Protocol):
    """The subset of the Anthropic SDK surface this wrapper depends on.

    Defining this as a Protocol lets tests inject a fake client without
    constructing a real Anthropic instance or mocking the whole SDK.
    """

    def create(self, **kwargs): ...


class ClaudeClientProtocol(Protocol):
    """The interface feature services depend on.

    Feature `generate_*` functions type their `client` parameter against this
    instead of the concrete `ClaudeClient`, so fake clients in tests are
    checked against the same contract real pages rely on.
    """

    def generate(self, system_prompt: str, user_prompt: str) -> str: ...


class ClaudeClient:
    def __init__(self, settings: Settings | None = None, messages_client: MessagesClient | None = None):
        self._settings = settings or load_settings()

        if messages_client is not None:
            self._messages = messages_client
        else:
            if not self._settings.anthropic_api_key:
                raise ClaudeClientError(
                    "ANTHROPIC_API_KEY is not set. Copy .env.example to .env and add your key."
                )
            self._messages = Anthropic(api_key=self._settings.anthropic_api_key).messages

    def generate(self, system_prompt: str, user_prompt: str) -> str:
        """Send a single-turn request to Claude and return the text response."""
        try:
            response = self._messages.create(
                model=self._settings.model,
                max_tokens=self._settings.max_tokens,
                temperature=self._settings.temperature,
                system=system_prompt,
                messages=[{"role": "user", "content": user_prompt}],
            )
        except APIError as exc:
            raise ClaudeClientError(f"Claude API request failed: {exc}") from exc

        return "".join(
            block.text for block in response.content if getattr(block, "type", None) == "text"
        )
