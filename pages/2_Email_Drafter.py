import streamlit as st

from studentbridge.claude_client import ClaudeClient, ClaudeClientError
from studentbridge.features.email_drafter import (
    EmailDraftRequest,
    EmailDraftValidationError,
    generate_email_draft,
    validate_request,
)

st.set_page_config(page_title="Email Drafter - StudentBridge AI", page_icon="✉️")
st.title("✉️ Email Drafter")
st.caption("Draft a professional email to a professor, recruiter, or advisor.")

with st.form("email_drafter_form"):
    recipient_type = st.text_input(
        "Who is this email for?",
        placeholder="e.g. my Organic Chemistry professor, a recruiter at Acme Corp",
    )
    purpose = st.text_area(
        "What is the email about?",
        placeholder="e.g. Requesting a deadline extension for the midterm project",
    )
    key_points = st.text_area(
        "Key points to include",
        placeholder="e.g. I was sick last week, I have a doctor's note, I need until Friday",
    )
    tone = st.selectbox("Tone", ["Professional and polite", "Formal", "Friendly but professional"])
    sender_name = st.text_input("Your name (optional, for the sign-off)", placeholder="e.g. Jordan Lee")
    submitted = st.form_submit_button("Draft email")

if submitted:
    request = EmailDraftRequest(
        recipient_type=recipient_type,
        purpose=purpose,
        key_points=key_points,
        tone=tone,
        sender_name=sender_name,
    )
    try:
        validate_request(request)
        client = ClaudeClient()
        with st.spinner("Drafting your email..."):
            result = generate_email_draft(request, client)
    except EmailDraftValidationError as exc:
        st.error(str(exc))
    except ClaudeClientError as exc:
        st.error(str(exc))
    else:
        for warning in result.warnings:
            st.warning(warning)
        st.markdown(result.email)
