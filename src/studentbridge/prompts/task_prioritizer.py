"""Prompt template for the Task Prioritizer feature."""


def build_user_prompt(task_list: str, available_time: str = "", additional_context: str = "") -> str:
    prompt = (
        "A student has the following list of tasks, possibly unordered and mixing different "
        "types of work (academic, personal, applications, etc.):\n\n"
        f"{task_list}\n"
    )
    if available_time:
        prompt += f"\nTime the student has available: {available_time}\n"
    if additional_context:
        prompt += f"\nAdditional context (priorities, deadlines, constraints): {additional_context}\n"
    prompt += (
        "\nGroup and reorder these into a clear, prioritized action plan. For each task, briefly "
        "explain why it belongs at that priority level (e.g. urgency, dependency on other tasks, "
        "consequence of delay). Do not invent deadlines, courses, or constraints the student did not "
        "mention. If the list seems to have more tasks than the available time reasonably allows, say "
        "so explicitly rather than silently dropping anything."
    )
    return prompt
