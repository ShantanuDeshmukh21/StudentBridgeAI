from studentbridge.config import DEFAULT_MAX_TOKENS, DEFAULT_MODEL, DEFAULT_TEMPERATURE, load_settings


def test_load_settings_uses_defaults_when_unset(monkeypatch):
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    monkeypatch.delenv("CLAUDE_MODEL", raising=False)
    monkeypatch.delenv("CLAUDE_MAX_TOKENS", raising=False)
    monkeypatch.delenv("CLAUDE_TEMPERATURE", raising=False)

    settings = load_settings()

    assert settings.anthropic_api_key is None
    assert settings.model == DEFAULT_MODEL
    assert settings.max_tokens == DEFAULT_MAX_TOKENS
    assert settings.temperature == DEFAULT_TEMPERATURE


def test_load_settings_reads_environment_overrides(monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-key-123")
    monkeypatch.setenv("CLAUDE_MODEL", "claude-opus-4-7")
    monkeypatch.setenv("CLAUDE_MAX_TOKENS", "2048")
    monkeypatch.setenv("CLAUDE_TEMPERATURE", "0.2")

    settings = load_settings()

    assert settings.anthropic_api_key == "test-key-123"
    assert settings.model == "claude-opus-4-7"
    assert settings.max_tokens == 2048
    assert settings.temperature == 0.2
