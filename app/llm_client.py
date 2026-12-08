from openai import OpenAI

from app.config import (
    get_gemini_api_key,
    get_gemini_base_url,
    get_gemini_model,
    get_model_provider,
)


def get_client_and_model() -> tuple[OpenAI, str, str]:
    """Create and return the configured OpenAI-compatible client, model, and provider."""
    provider = get_model_provider()

    if provider == "gemini":
        client = OpenAI(
            api_key=get_gemini_api_key(),
            base_url=get_gemini_base_url(),
        )
        model = get_gemini_model()
        return client, model, provider

    raise ValueError(f"Unsupported MODEL_PROVIDER: {provider}")


def call_llm(prompt: str) -> str:
    """Send a prompt to the configured LLM and return its text response."""
    client, model, provider = get_client_and_model()

    print(f"Using {provider}")
    print(f"Model: {model}")

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": "You are an expert professional email writer.",
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
    )

    if response.usage:
        print("\n=== Token Usage ===")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Completion tokens: {response.usage.completion_tokens}")
        print(f"Total tokens: {response.usage.total_tokens}")

    return response.choices[0].message.content or ""
