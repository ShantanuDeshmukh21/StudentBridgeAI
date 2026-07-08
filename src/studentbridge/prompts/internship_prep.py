"""Prompt template for the Internship Prep feature."""


def build_user_prompt(target_role: str, prep_focus: str, background: str, specific_questions: str = "") -> str:
    prompt = (
        "Help a student prepare for the following internship opportunity.\n\n"
        f"Target role: {target_role}\n"
        f"Focus area requested: {prep_focus}\n"
        f"Relevant background (experience, coursework, skills): {background}\n"
    )
    if specific_questions:
        prompt += f"Specific questions or material to review: {specific_questions}\n"
    prompt += (
        "\nProvide concrete, actionable guidance for the requested focus area. Base your feedback "
        "only on the background and materials the student provided — do not assume anything else "
        "about their qualifications or background. If asked for interview practice, include a small "
        "set of realistic practice questions relevant to the target role."
    )
    return prompt
