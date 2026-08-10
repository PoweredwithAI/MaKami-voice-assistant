import asyncio
import tempfile

import edge_tts
import streamlit as st
from groq import Groq

NAVY = "#0B2B4B"
TEAL = "#00A5B5"
LIGHT_TEAL = "#EAF6F7"

st.set_page_config(page_title="MaKami Voice Assistant", page_icon="🎙️", layout="centered")

# --- MaKami-branded styling ---
st.markdown(f"""
    <style>
    .makami-header {{
        background: linear-gradient(90deg, {NAVY} 0%, {TEAL} 100%);
        padding: 1.5rem 2rem;
        border-radius: 12px;
        margin-bottom: 1.5rem;
    }}
    .makami-header h1 {{
        color: white;
        margin: 0;
        font-size: 1.8rem;
    }}
    .makami-header p {{
        color: {LIGHT_TEAL};
        margin: 0.3rem 0 0 0;
        font-size: 0.95rem;
    }}
    .stChatMessage {{
        border-radius: 10px;
    }}
    </style>

    <div class="makami-header">
        <h1>🎙️ MaKami Voice Assistant</h1>
        <p>Type below or tap the mic to speak — Whisper transcribes, Llama 3.3 answers, and the reply is spoken back. Fully open-source models.</p>
    </div>
""", unsafe_allow_html=True)

groq_key = st.secrets.get("GROQ_API_KEY") or st.text_input("Groq API Key", type="password")
if not groq_key:
    st.info("Get a free key at console.groq.com — no credit card needed.")
    st.stop()

client = Groq(api_key=groq_key)

SYSTEM_PROMPT = (
    "You are a friendly voice assistant for MaKami College, a career college in "
    "Edmonton and Calgary, Alberta offering programs in massage therapy, early "
    "childhood education, health care aide, business, and more. Keep answers under "
    "3 short sentences because they will be spoken aloud. Be warm and direct."
)

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "system", "content": SYSTEM_PROMPT}]

# --- Sidebar ---
with st.sidebar:
    st.header("Settings")
    voice = st.selectbox(
        "Voice",
        ["en-US-AriaNeural", "en-US-GuyNeural", "en-GB-SoniaNeural", "en-AU-NatashaNeural"],
        help="Microsoft neural voices via edge-tts (free, no key)",
    )
    if st.button("🗑️ Clear conversation"):
        st.session_state.messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        st.rerun()
    st.divider()
    st.caption("Prototype: voice as an interface layer for student-facing AI tools.")

# --- Chat history ---
for msg in st.session_state.messages:
    if msg["role"] != "system":
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

# --- Unified input bar: text box with built-in mic, pinned to bottom ---
prompt = st.chat_input("Type a message or tap the mic to speak", accept_audio=True)

user_text = None
if prompt:
    if prompt.audio is not None:
        with st.spinner("Transcribing..."):
            transcript = client.audio.transcriptions.create(
                model="whisper-large-v3-turbo",
                file=(prompt.audio.name, prompt.audio.read()),
            )
        user_text = transcript.text
    elif prompt.text:
        user_text = prompt.text

# --- LLM → TTS pipeline ---
if user_text:
    st.session_state.messages.append({"role": "user", "content": user_text})
    with st.chat_message("user"):
        st.write(user_text)

    with st.spinner("Thinking..."):
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=st.session_state.messages,
            max_tokens=200,
        )
    reply = response.choices[0].message.content
    st.session_state.messages.append({"role": "assistant", "content": reply})

    with st.chat_message("assistant"):
        st.write(reply)

    async def speak(text, path):
        tts = edge_tts.Communicate(text, voice)
        await tts.save(path)

    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
        asyncio.run(speak(reply, f.name))
        st.audio(f.name, format="audio/mpeg", autoplay=False)
        st.caption("🔊 Tap play to hear the response.")