# StudentBridge AI

A Claude-powered assistant that helps college and graduate students with study planning, academic organization, professional email drafting, internship preparation, and task prioritization.

> **Status: under active development.** This README is updated as each milestone lands — see [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for the full design.

## Features (planned)
- [ ] Study Planner — turn a course load and deadlines into a structured study schedule
- [ ] Email Drafter — draft professional emails to professors, recruiters, and advisors
- [ ] Internship Prep — tailored prep guidance (resume feedback, interview practice, application strategy)
- [ ] Task Prioritizer — turn a messy task list into a prioritized action plan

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

## Responsible AI
This project treats responsible AI as a core design requirement, not an afterthought. See [docs/RESPONSIBLE_AI.md](docs/RESPONSIBLE_AI.md) for details on disclaimers, data handling, and transparency measures baked into every feature.

## Development
Run tests with:
```
pytest
```

## License
MIT (see [LICENSE](LICENSE))
