"""
Audio Transcription Module using google-genai SDK.
Processes uploaded/recorded audio in memory with automatic retry & model fallback on 503 spikes.
"""
import time
import streamlit as st
from google import genai
from google.genai import types

MIME_MAP = {
    "wav": "audio/wav",
    "mp3": "audio/mp3",
    "m4a": "audio/mp4",
    "ogg": "audio/ogg",
}

TRANSCRIPTION_PROMPT = (
    "Transcribe this phone call or voice recording verbatim in its original spoken language "
    "(English, Hindi, or Hinglish). Return ONLY the exact spoken words with proper punctuation, "
    "and do not add commentary or translation."
)


def transcribe_audio(uploaded_file) -> str:
    """Transcribes audio bytes in memory with automatic 503 retry and fallback."""
    api_key = st.secrets.get("GEMINI_API_KEY", "")
    if not api_key or api_key == "YOUR_GEMINI_API_KEY_HERE":
        raise ValueError("Missing GEMINI_API_KEY in .streamlit/secrets.toml")

    client = genai.Client(api_key=api_key)
    file_ext = uploaded_file.name.rsplit(".", 1)[-1].lower() if "." in uploaded_file.name else "wav"
    mime_type = MIME_MAP.get(file_ext, "audio/wav")
    audio_bytes = uploaded_file.getvalue()

    audio_part = types.Part.from_bytes(data=audio_bytes, mime_type=mime_type)
    models_to_try = ["gemini-3.5-flash-lite", "gemini-2.5-flash", "gemini-2.5-flash-lite"]

    last_err = None
    for model_name in models_to_try:
        for attempt in range(2):
            try:
                response = client.models.generate_content(
                    model=model_name,
                    contents=[TRANSCRIPTION_PROMPT, audio_part],
                    config=types.GenerateContentConfig(temperature=0.1),
                )
                transcript = (response.text or "").strip()
                if not transcript:
                    raise ValueError("No speech detected in the audio file.")
                return transcript
            except Exception as err:
                last_err = err
                err_str = str(err)
                if "503" in err_str or "UNAVAILABLE" in err_str or "429" in err_str:
                    time.sleep(1.2)
                    continue
                raise

    raise RuntimeError(f"Audio transcription temporarily busy across models. Last error: {last_err}")