# Responsible AI Considerations

StudentBridge AI assists students with academic and career decisions, so it is designed with the following principles from the start rather than bolted on afterward.

## 1. Transparency
- Every AI-generated output is visibly labeled as AI-generated within the UI.
- The app never presents itself as a human advisor, professor, or recruiter.

## 2. Human-in-the-loop
- Drafted emails, study plans, and prep guidance are **starting points for the user to review and edit**, not final artifacts to be sent or acted on automatically.
- The app never sends emails, submits applications, or takes any action on the user's behalf — it only drafts content for the user to act on.

## 3. Accuracy and epistemic honesty
- The app does not have access to a student's actual institution, courses, or deadlines unless the user provides them directly in their input.
- Outputs that reference dates, policies, or requirements include a reminder to verify against official/authoritative sources (registrar, syllabus, career center, official job postings).
- The system prompt instructs Claude to avoid presenting speculation as fact and to flag uncertainty.

## 4. Data privacy
- No user input or generated output is persisted to a database or file by default — state lives only in the Streamlit session and is cleared when the session ends.
- The app does not request or store sensitive personal identifiers (SSNs, financial info, passwords). Guardrail checks in `responsible_ai.py` flag if a user pastes something that looks like sensitive data and warn them before sending it to the API.
- The Anthropic API key is loaded from environment variables only and is never logged or displayed in the UI.

## 5. Fairness and bias mitigation
- Internship/career prep prompts are written to avoid assumptions about a student's background, demographics, or prior achievement, and focus on the concrete inputs the student provides (major, target role, experience).
- The Internship Prep feature's prompt template explicitly instructs Claude to base feedback only on the background and materials the student actually provided, rather than inferring qualifications, so weaker self-reported backgrounds aren't penalized by assumption.
- The Task Prioritizer feature's prompt template instructs Claude not to invent deadlines, courses, or constraints the student didn't mention, and to say explicitly (rather than silently drop tasks) if the list exceeds the time available — so the plan reflects only what the student actually reported.

## 6. Scope boundaries
- The app explicitly does not provide legal, financial, medical, or licensed career-counseling advice, and says so when a request strays into that territory.

## 7. Cost and rate-limit awareness
- Every feature goes through one `ClaudeClient`, which centralizes model selection and enforces a configured `max_tokens` cap (`CLAUDE_MAX_TOKENS`) on every call, so no feature can silently request an unbounded response.

_This document is expanded as each feature is implemented with feature-specific considerations._
