"""Prompt template for the Email Drafter feature."""


def build_user_prompt(recipient_type: str, purpose: str, key_points: str, tone: str, sender_name: str = "") -> str:
    prompt = (
        "Draft a professional email based on the following information.\n\n"
        f"Recipient: {recipient_type}\n"
        f"Purpose of the email: {purpose}\n"
        f"Key points to include: {key_points}\n"
        f"Desired tone: {tone}\n"
    )
    if sender_name:
        prompt += f"Sign the email as: {sender_name}\n"
    else:
        prompt += "No sender name was provided; sign off with a placeholder like [Your Name].\n"
    prompt += (
        "\nInclude a clear subject line, a concise and appropriately formal greeting, a body that "
        "covers the key points without padding, and a professional closing. If any recipient details "
        "(such as a name) are missing, use a bracketed placeholder like [Recipient's Name] instead of "
        "guessing."
    )
    return prompt
