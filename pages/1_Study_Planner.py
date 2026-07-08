import streamlit as st

from studentbridge.claude_client import ClaudeClient, ClaudeClientError
from studentbridge.features.study_planner import (
    StudyPlanRequest,
    StudyPlanValidationError,
    generate_study_plan,
    validate_request,
)

st.set_page_config(page_title="Study Planner - StudentBridge AI", page_icon="📅")
st.title("📅 Study Planner")
st.caption("Turn your courses and deadlines into a structured study schedule.")

with st.form("study_planner_form"):
    subjects = st.text_area(
        "Subjects / courses",
        placeholder="e.g. Calculus II, Organic Chemistry, Intro to Marketing",
    )
    deadlines = st.text_area(
        "Upcoming deadlines or exams",
        placeholder="e.g. Chemistry midterm on March 12, Marketing project due March 20",
    )
    hours_per_week = st.number_input(
        "Available study hours per week", min_value=1, max_value=100, value=10, step=1
    )
    notes = st.text_area(
        "Anything else? (optional)",
        placeholder="e.g. I focus best in the morning, I struggle most with Chemistry",
    )
    submitted = st.form_submit_button("Generate study plan")

if submitted:
    request = StudyPlanRequest(
        subjects=subjects, deadlines=deadlines, hours_per_week=int(hours_per_week), notes=notes
    )
    try:
        validate_request(request)
        client = ClaudeClient()
        with st.spinner("Generating your study plan..."):
            result = generate_study_plan(request, client)
    except StudyPlanValidationError as exc:
        st.error(str(exc))
    except ClaudeClientError as exc:
        st.error(str(exc))
    else:
        for warning in result.warnings:
            st.warning(warning)
        st.markdown(result.plan)
