from app.llm_client import call_llm
from app.prompts import build_email_prompt


def generate_email(
    email_type: str,
    tone: str,
    purpose: str,
    additional_context: str,
) -> str:
    """Generate an email using the configured LLM provider."""
    prompt = build_email_prompt(email_type, tone, purpose, additional_context)
    result = call_llm(prompt)
    return result
