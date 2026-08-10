# MaKami Voice Assistant

A voice-enabled chatbot prototype for exploring accessible, student-facing AI experiences at MaKami College.

Users can type a question or use the microphone in the chat input. The app transcribes speech with Whisper, generates a concise answer with Llama 3.3, and reads the answer aloud using a neural text-to-speech voice.

## Architecture

```text
Voice input → Whisper speech-to-text → Llama 3.3 → Edge TTS → Spoken response
```

## Stack

- **UI:** Streamlit
- **Speech-to-text:** Whisper Large V3 Turbo, served through Groq
- **LLM:** Llama 3.3 70B, served through Groq
- **Text-to-speech:** Microsoft neural voices through `edge-tts`
- **Styling:** MaKami-inspired navy and teal theme

## Run locally

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/makami-voice-assistant.git
cd makami-voice-assistant
```

### 2. Create and activate a virtual environment (recommended)

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS/Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add a Groq API key

Create `.streamlit/secrets.toml`:

```toml
GROQ_API_KEY = "gsk_your_key_here"
```

Get an API key from [Groq Console](https://console.groq.com/keys). Never commit `secrets.toml` or an API key to Git.

### 5. Start the app

```bash
streamlit run app.py
```

Open the local address printed in your terminal, typically `http://localhost:8501`.

## Deploy to Streamlit Community Cloud

1. Push this repository to GitHub.
2. In [Streamlit Community Cloud](https://share.streamlit.io/), create a new app from the repository.
3. Select the `main` branch and `app.py` as the entry point.
4. In **Advanced settings → Secrets**, add:

```toml
GROQ_API_KEY = "gsk_your_key_here"
```

5. Deploy and test both typed and microphone interactions.

## Notes

- This is a prototype, not an official MaKami College service.
- Keep responses brief because they are also delivered as speech.
- The application does not use a private college knowledge base; answers should be validated before being used for official student guidance.

## Future enhancements

- Add a verified program and admissions knowledge base with retrieval-augmented generation (RAG).
- Add source citations and escalation to a human advisor.
- Add multilingual support and accessibility testing.
- Add analytics, feedback capture, monitoring, and guardrails for production use.

## Demo prompt

> What programs does MaKami College offer, and how can I learn more?
