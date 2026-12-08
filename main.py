from collections.abc import Iterator

import gradio as gr

from app.email_generator import generate_email

CUSTOM_CSS = """
.app-header {
    text-align: center;
    margin-bottom: 0.75rem;
}
.output-card {
    min-height: 380px;
}
"""

DEFAULT_OUTPUT = "*Your generated email will appear here.*"

EMAIL_TYPES = [
    "Job Application",
    "Follow-Up",
    "Cold Outreach",
    "Meeting Request",
    "Leave / PTO Request",
    "Thank You",
    "Apology / Clarification",
]

TONES = [
    "Professional",
    "Friendly",
    "Persuasive",
    "Concise",
    "Formal",
    "Empathetic",
]


def handle_generate_email(
    email_type: str,
    tone: str,
    purpose: str,
    additional_context: str,
) -> Iterator[tuple[str, dict]]:
    """Show a processing state while generating an email for the UI."""
    cleaned_purpose = (purpose or "").strip()
    if not cleaned_purpose:
        yield (
            "⚠️ Please enter the purpose of the email.",
            gr.update(value="Generate Email", interactive=True),
        )
        return

    cleaned_type = (email_type or "Professional Email").strip()
    cleaned_tone = (tone or "Professional").strip()
    cleaned_context = (additional_context or "").strip() or "None"

    yield (
        f"⏳ **Processing...** Writing your **{cleaned_tone.lower()}** {cleaned_type.lower()}...",
        gr.update(value="⏳ Processing...", interactive=False),
    )

    try:
        result = generate_email(
            cleaned_type,
            cleaned_tone,
            cleaned_purpose,
            cleaned_context,
        )
    except Exception as exc:
        result = f"❌ **Error generating email:** `{exc}`"

    yield result, gr.update(value="Generate Email", interactive=True)


def clear_fields() -> tuple[str, str, str, str, str]:
    """Reset all form fields and the output preview."""
    return EMAIL_TYPES[0], TONES[0], "", "", DEFAULT_OUTPUT


with gr.Blocks(title="AI Email Generator") as demo:
    gr.Markdown(
        "# AI Email Generator\n"
        "Pick an email type, tone, and purpose to draft a clean, ready-to-send email.",
        elem_classes=["app-header"],
    )

    with gr.Row(equal_height=False):
        with gr.Column(scale=1):
            email_type_input = gr.Dropdown(
                choices=EMAIL_TYPES,
                value=EMAIL_TYPES[0],
                allow_custom_value=True,
                label="Email Type",
            )
            tone_input = gr.Dropdown(
                choices=TONES,
                value=TONES[0],
                allow_custom_value=True,
                label="Tone",
            )
            purpose_input = gr.Textbox(
                label="Purpose",
                placeholder="Example: Follow up after a software engineering interview...",
                lines=3,
                autofocus=True,
            )
            context_input = gr.Textbox(
                label="Additional Context (Optional)",
                placeholder="Example: Recipient is Sarah (Hiring Manager), interviewed Tuesday...",
                lines=3,
            )
            with gr.Row():
                clear_btn = gr.Button("Clear", variant="secondary")
                submit_btn = gr.Button("Generate Email", variant="primary")

        with gr.Column(scale=2):
            output_md = gr.Markdown(
                value=DEFAULT_OUTPUT,
                label="Generated Email",
                show_label=True,
                container=True,
                padding=True,
                line_breaks=True,
                buttons=["copy"],
                elem_classes=["output-card"],
            )

    submit_btn.click(
        fn=handle_generate_email,
        inputs=[email_type_input, tone_input, purpose_input, context_input],
        outputs=[output_md, submit_btn],
    )
    clear_btn.click(
        fn=clear_fields,
        inputs=None,
        outputs=[
            email_type_input,
            tone_input,
            purpose_input,
            context_input,
            output_md,
        ],
    )


if __name__ == "__main__":
    demo.launch(theme=gr.themes.Ocean(), css=CUSTOM_CSS)
