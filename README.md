# AI Email Generator

A simple Gradio web app that generates professional, customizable emails using Google Gemini (via Google AI Studio's OpenAI-compatible API).

## Requirements

* Python 3.12+
* A free Gemini API key from [Google AI Studio](https://aistudio.google.com/)

## Setup & Run

1. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

   *(If running inside the parent `AI AGENT COURSE` workspace with `uv`, the shared `.venv` already has these installed.)*

2. **Create a `.env` file** in the `AI-Email.generator` root directory:

   ```dotenv
   MODEL_PROVIDER=gemini
   GEMINI_API_KEY=your_gemini_api_key_here
   GEMINI_MODEL=gemini-3.5-flash-lite
   GEMINI_BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai/
   ```

3. **Run the app**

   ```bash
   python main.py
   ```

   *(Or from `AI-Email.generator` using the parent `uv` project:)*

   ```powershell
   uv run --project .. .\main.py
   ```

4. Open **http://127.0.0.1:7860** in your browser.
