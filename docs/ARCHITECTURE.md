# Architecture

_This document is updated as the project develops. Current status: scaffolding, core infra, all four features, main app polish, and documentation finalization complete; final review and release remain._

## Overview
StudentBridge AI is a Streamlit application backed by the Anthropic Claude API. It is organized in layers so that UI, business logic, prompt engineering, and the API client can each be changed or tested independently.

```
Streamlit UI (pages/)
      │
Feature Services (src/studentbridge/features/)
      │
Prompt Templates (src/studentbridge/prompts/)
      │
Claude Client Wrapper (src/studentbridge/claude_client.py)
      │
Config (src/studentbridge/config.py)
      │
Responsible AI Layer (src/studentbridge/responsible_ai.py)
```

## Layers

### UI (`pages/`, `app.py`)
One Streamlit page per feature. Pages collect user input, call a feature service, and render the result. Pages contain no prompt text and make no direct API calls. `app.py` is the landing page: it links to each feature page via `st.page_link` and summarizes the responsible AI commitments, but contains no feature logic itself.

### Feature services (`src/studentbridge/features/`)
Each feature (Study Planner, Email Drafter, Internship Prep, Task Prioritizer) has a service module that: validates input, builds a prompt from a template, calls the Claude client wrapper, and returns structured output to the UI.

Each feature module exposes a `validate_request()` function, and **pages call it before constructing a `ClaudeClient`**. This ordering matters: constructing the client is what triggers the "API key not configured" check, so validating first means a student who leaves a field blank sees the actual validation message instead of a misleading API-key error.

### Prompt templates (`src/studentbridge/prompts/`)
Prompt text lives here, separate from business logic, so prompts can be iterated on and tested without touching feature code.

### Claude client wrapper (`src/studentbridge/claude_client.py`)
Single point of contact with the Anthropic API. `ClaudeClient` owns model selection, token limits, and temperature (all sourced from `Settings`), wraps `anthropic.APIError` into a `ClaudeClientError`, and accepts an injected `messages_client` so feature tests never need a real API key or network access. Every feature goes through `ClaudeClient.generate(system_prompt, user_prompt)`. Feature services type their `client` parameter as `ClaudeClientProtocol` — a structural Protocol covering just `.generate()` — so the fakes used in tests are checked against the same contract the real client and Streamlit pages rely on, without importing the concrete class.

### Config (`src/studentbridge/config.py`)
`load_settings()` reads `ANTHROPIC_API_KEY`, `CLAUDE_MODEL`, `CLAUDE_MAX_TOKENS`, and `CLAUDE_TEMPERATURE` from the environment (via `.env` in development) into an immutable `Settings` dataclass, with sane defaults for everything except the API key. It's a function rather than a cached singleton so tests can override `os.environ` per case. The API key is never hardcoded or logged.

### Responsible AI (`src/studentbridge/responsible_ai.py`)
Cross-cutting guardrails applied to every feature: `BASE_SYSTEM_PROMPT` (scope boundaries, anti-fabrication, anti-bias instructions injected into every Claude call), `with_disclaimer()` (appends the AI-generated-content disclaimer to feature output), and `find_sensitive_data_warnings()` (a best-effort heuristic check for SSN/credit-card-shaped input, used to warn users before their text is sent to the API). See [RESPONSIBLE_AI.md](RESPONSIBLE_AI.md).

## Testing strategy
Feature services and the Claude client wrapper are unit tested with mocked API responses (`unittest.mock`), so the test suite runs without network access or API cost. UI code (Streamlit pages) is kept thin specifically so it doesn't need its own test coverage in `tests/` — instead, each page was verified during development with Streamlit's `AppTest` harness (`streamlit.testing.v1`), which runs a page headlessly and lets us assert on rendered errors and warnings. This is how the `validate_request()`-before-`ClaudeClient()` ordering (see above) was caught and confirmed fixed for every feature.

## Milestones
1. Scaffolding (repo structure, config files) — done
2. Core infra: config, Claude client wrapper, responsible AI guardrails — done
3. Study Planner feature — done
4. Email Drafter feature — done
5. Internship Prep feature — done
6. Task Prioritizer feature — done
7. Main app polish (landing page, navigation) — done
8. Documentation finalization — done
9. Final review and release
