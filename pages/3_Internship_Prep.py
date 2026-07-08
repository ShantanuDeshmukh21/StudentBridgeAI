import streamlit as st

from studentbridge.claude_client import ClaudeClient, ClaudeClientError
from studentbridge.features.internship_prep import (
    InternshipPrepRequest,
    InternshipPrepValidationError,
    generate_internship_prep,
    validate_request,
)

st.set_page_config(page_title="Internship Prep - StudentBridge AI", page_icon="💼")
st.title("💼 Internship Prep")
st.caption("Get tailored guidance on resumes, interviews, and application strategy.")

with st.form("internship_prep_form"):
    target_role = st.text_input(
        "Target role", placeholder="e.g. Software Engineering Intern at a mid-size fintech"
    )
    prep_focus = st.selectbox(
        "What would you like help with?",
        ["Resume feedback", "Interview practice", "Application strategy", "General prep"],
    )
    background = st.text_area(
        "Relevant background",
        placeholder="e.g. Sophomore CS major, one class project in Python, no prior internships",
    )
    specific_questions = st.text_area(
        "Anything specific to address? (optional)",
        placeholder="e.g. paste a resume bullet point, or describe what worries you about the interview",
    )
    submitted = st.form_submit_button("Get prep guidance")

if submitted:
    request = InternshipPrepRequest(
        target_role=target_role,
        prep_focus=prep_focus,
        background=background,
        specific_questions=specific_questions,
    )
    try:
        validate_request(request)
        client = ClaudeClient()
        with st.spinner("Preparing your guidance..."):
            result = generate_internship_prep(request, client)
    except InternshipPrepValidationError as exc:
        st.error(str(exc))
    except ClaudeClientError as exc:
        st.error(str(exc))
    else:
        for warning in result.warnings:
            st.warning(warning)
        st.markdown(result.guidance)
