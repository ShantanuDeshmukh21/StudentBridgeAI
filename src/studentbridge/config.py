"""Environment-based configuration. The Claude API key is never hardcoded."""
from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()

DEFAULT_MODEL = "claude-sonnet-4-6"
DEFAULT_MAX_TOKENS = 1024
DEFAULT_TEMPERATURE = 0.7


@dataclass(frozen=True)
class Settings:
    anthropic_api_key: str | None
    model: str
    max_tokens: int
    temperature: float


def load_settings() -> Settings:
    """Read settings from environment variables. Call this fresh rather than caching
    a module-level instance, so tests can override os.environ per-case."""
    return Settings(
        anthropic_api_key=os.getenv("ANTHROPIC_API_KEY"),
        model=os.getenv("CLAUDE_MODEL", DEFAULT_MODEL),
        max_tokens=int(os.getenv("CLAUDE_MAX_TOKENS", str(DEFAULT_MAX_TOKENS))),
        temperature=float(os.getenv("CLAUDE_TEMPERATURE", str(DEFAULT_TEMPERATURE))),
    )
