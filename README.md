# StudentBridge AI

A Claude-powered assistant that helps college and graduate students with study planning, academic organization, professional email drafting, internship preparation, and task prioritization.

> **Status: v1.0.** All four features below are implemented, tested, and reviewed; see [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for the full design.

## Features
- [x] Study Planner — turn a course load and deadlines into a structured study schedule
- [x] Email Drafter — draft professional emails to professors, recruiters, and advisors
- [x] Internship Prep — tailored prep guidance (resume feedback, interview practice, application strategy)
- [x] Task Prioritizer — turn a messy task list into a prioritized action plan

## Tech Stack
- Python 3.9+
- [Streamlit](https://streamlit.io/) for the UI
- [Anthropic Claude API](https://docs.anthropic.com/) for AI generation
- `pytest` for testing

## Project Structure
```
studentbridge-ai/
├── app.py                       # Streamlit entry point / landing page
├── pages/                       # One Streamlit page per feature
├── src/studentbridge/
│   ├── config.py                # Env-based configuration
│   ├── claude_client.py         # Anthropic API wrapper
│   ├── responsible_ai.py        # Guardrails, disclaimers, transparency
│   ├── features/                # Business logic per feature
│   └── prompts/                 # Prompt templates per feature
├── tests/                       # Unit tests (mocked Claude responses)
└── docs/                        # Architecture & responsible AI docs
```

## Setup
1. Clone the repo and create a virtual environment:
   ```
   python -m venv .venv
   .venv\Scripts\activate      # Windows
   source .venv/bin/activate   # macOS/Linux
   ```
2. Install dependencies:
   ```
   pip install -r requirements-dev.txt   # includes pytest; use requirements.txt for production
   pip install -e .
   ```
3. Copy `.env.example` to `.env` and add your Anthropic API key:
   ```
   cp .env.example .env
   ```
4. Run the app:
   ```
   streamlit run app.py
   ```
   `app.py` is the landing page — it links to each feature page and summarizes the responsible AI commitments below.

## Deployment
The app has no server-side state or database, so it deploys as-is to [Streamlit Community Cloud](https://streamlit.io/cloud): point it at `app.py` on the `main` branch and set `ANTHROPIC_API_KEY` (and optionally `CLAUDE_MODEL`, `CLAUDE_MAX_TOKENS`, `CLAUDE_TEMPERATURE`) as app secrets rather than committing a `.env` file. Any other host that can run `streamlit run app.py` with those same environment variables works the same way.

## Responsible AI
This project treats responsible AI as a core design requirement, not an afterthought. See [docs/RESPONSIBLE_AI.md](docs/RESPONSIBLE_AI.md) for details on disclaimers, data handling, and transparency measures baked into every feature.

## Development
Run tests with:
```
pytest
```
The suite (27 tests as of this writing) unit tests every feature service and the Claude client wrapper against mocked API responses — no network access or API key required to run it.

## License
MIT (see [LICENSE](LICENSE))
