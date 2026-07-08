import streamlit as st

from studentbridge.claude_client import ClaudeClient, ClaudeClientError
from studentbridge.features.task_prioritizer import (
    TaskPrioritizerRequest,
    TaskPrioritizerValidationError,
    generate_task_priorities,
    validate_request,
)

st.set_page_config(page_title="Task Prioritizer - StudentBridge AI", page_icon="✅")
st.title("✅ Task Prioritizer")
st.caption("Turn a messy task list into a clear, prioritized action plan.")

with st.form("task_prioritizer_form"):
    task_list = st.text_area(
        "Your tasks",
        placeholder="e.g. finish problem set 3, email professor about extension, apply to 2 internships, "
        "clean apartment, study for chem quiz",
    )
    available_time = st.text_input(
        "Time available (optional)", placeholder="e.g. about 5 hours today, or this weekend"
    )
    additional_context = st.text_area(
        "Anything else to consider? (optional)",
        placeholder="e.g. the problem set is due tomorrow, the internship applications close Friday",
    )
    submitted = st.form_submit_button("Prioritize my tasks")

if submitted:
    request = TaskPrioritizerRequest(
        task_list=task_list,
        available_time=available_time,
        additional_context=additional_context,
    )
    try:
        validate_request(request)
        client = ClaudeClient()
        with st.spinner("Prioritizing your tasks..."):
            result = generate_task_priorities(request, client)
    except TaskPrioritizerValidationError as exc:
        st.error(str(exc))
    except ClaudeClientError as exc:
        st.error(str(exc))
    else:
        for warning in result.warnings:
            st.warning(warning)
        st.markdown(result.plan)
