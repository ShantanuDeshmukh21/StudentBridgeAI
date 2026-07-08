# Architecture

_This document is updated as the project develops. Current status: scaffolding complete, core infra in progress._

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
One Streamlit page per feature. Pages collect user input, call a feature service, and render the result. Pages contain no prompt text and make no direct API calls.

### Feature services (`src/studentbridge/features/`)
Each feature (Study Planner, Email Drafter, Internship Prep, Task Prioritizer) has a service module that: validates input, builds a prompt from a template, calls the Claude client wrapper, and returns structured output to the UI.

### Prompt templates (`src/studentbridge/prompts/`)
Prompt text lives here, separate from business logic, so prompts can be iterated on and tested without touching feature code.

### Claude client wrapper (`src/studentbridge/claude_client.py`)
Single point of contact with the Anthropic API. Owns model selection, token limits, temperature, retries, and error handling. Every feature goes through this wrapper, so API behavior is consistent and changes (e.g. model upgrades) happen in one place.

### Config (`src/studentbridge/config.py`)
Loads settings from environment variables (via `.env` in development). The API key is never hardcoded or logged.

### Responsible AI (`src/studentbridge/responsible_ai.py`)
Cross-cutting guardrails applied to every feature: output disclaimers, input validation, and transparency labeling. See [RESPONSIBLE_AI.md](RESPONSIBLE_AI.md).

## Testing strategy
Feature services and the Claude client wrapper are unit tested with mocked API responses (`unittest.mock`), so the test suite runs without network access or API cost. UI code (Streamlit pages) is kept thin specifically so it doesn't need its own test coverage beyond manual verification.

## Milestones
1. Scaffolding (repo structure, config files) — done
2. Core infra: config, Claude client wrapper, responsible AI guardrails
3. Study Planner feature
4. Email Drafter feature
5. Internship Prep feature
6. Task Prioritizer feature
7. Main app polish (landing page, navigation)
8. Documentation finalization
9. Final review and release
