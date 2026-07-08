"""Prompt template for the Study Planner feature."""


def build_user_prompt(subjects: str, deadlines: str, hours_per_week: int, notes: str = "") -> str:
    prompt = (
        "Create a structured study plan based on the following information.\n\n"
        f"Subjects/courses: {subjects}\n"
        f"Upcoming deadlines or exams: {deadlines}\n"
        f"Available study time: {hours_per_week} hours per week\n"
    )
    if notes:
        prompt += f"Additional notes from the student: {notes}\n"
    prompt += (
        "\nOrganize the plan by week, balance time across subjects based on urgency and "
        "workload, and include brief study strategies (e.g. active recall, spaced repetition) "
        "where relevant. Present it as a clear, scannable schedule."
    )
    return prompt
