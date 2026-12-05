"""
In-Memory Audio Validation and Transcription via Gemini Multimodal API.
"""
import streamlit as st
from google import genai
from google.genai import types

MIME_MAP = {
    "wav": "audio/wav",
    "mp3": "audio/mp3",
    "m4a": "audio/mp4",
    "ogg": "audio/ogg",
}


def transcribe_audio(uploaded_file) -> str:
    """Transcribes uploaded/recorded audio bytes in memory without saving to disk."""
    api_key = st.secrets.get("GEMINI_API_KEY", "")
    if not api_key or api_key == "YOUR_GEMINI_API_KEY_HERE":
        raise ValueError("Missing GEMINI_API_KEY in .streamlit/secrets.toml")

    file_name = getattr(uploaded_file, "name", "recording.wav")
    ext = file_name.rsplit(".", 1)[-1].lower() if "." in file_name else "wav"
    mime_type = MIME_MAP.get(ext, "audio/wav")

    audio_bytes = uploaded_file.getvalue()
    if not audio_bytes:
        raise ValueError("Uploaded audio file is empty.")

    client = genai.Client(api_key=api_key)

    prompt = (
        "Transcribe this call recording or voice message verbatim. "
        "The speaker may use English, Hindi, or mixed Hinglish. "
        "Keep Hindi words in Devanagari or clear Roman Hindi as spoken, and do NOT translate "
        "names, phone numbers, amounts, or agencies. Output ONLY the transcript text."
    )

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=[
            types.Part.from_bytes(data=audio_bytes, mime_type=mime_type),
            prompt,
        ],
    )

    return (response.text or "").strip()
