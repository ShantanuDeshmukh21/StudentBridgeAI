import streamlit as st

st.set_page_config(page_title="StudentBridge AI", page_icon="🎓", layout="centered")

st.title("🎓 StudentBridge AI")
st.caption(
    "A Claude-powered assistant that helps students with study planning, professional "
    "email drafting, internship prep, and task prioritization."
)

st.markdown(
    "Pick a feature below to get started. Every page produces an **AI-generated "
    "starting point for you to review and edit** — nothing is sent, submitted, or acted "
    "on automatically."
)

st.divider()

features = [
    ("pages/1_Study_Planner.py", "📅", "Study Planner", "Turn your courses and deadlines into a structured study schedule."),
    ("pages/2_Email_Drafter.py", "✉️", "Email Drafter", "Draft professional emails to professors, recruiters, and advisors."),
    ("pages/3_Internship_Prep.py", "💼", "Internship Prep", "Get tailored guidance on resumes, interviews, and application strategy."),
    ("pages/4_Task_Prioritizer.py", "✅", "Task Prioritizer", "Turn a messy task list into a clear, prioritized action plan."),
]

for path, icon, name, description in features:
    col_icon, col_text = st.columns([1, 6])
    with col_icon:
        st.markdown(f"## {icon}")
    with col_text:
        st.page_link(path, label=f"**{name}**")
        st.caption(description)

st.divider()

with st.expander("About responsible AI in this app"):
    st.markdown(
        "- Every output is AI-generated and labeled as such — it is a draft for you to "
        "review, not a final artifact.\n"
        "- The app never sends emails, submits applications, or takes action on your "
        "behalf.\n"
        "- The app doesn't know your actual institution, courses, or deadlines unless you "
        "state them yourself — always verify dates and policies against official "
        "sources.\n"
        "- No input or output is stored beyond your current session.\n\n"
        "See [docs/RESPONSIBLE_AI.md](https://github.com/ShantanuDeshmukh21/StudentBridgeAI/blob/main/docs/RESPONSIBLE_AI.md) "
        "for the full policy."
    )
