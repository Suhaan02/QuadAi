"""
Accessibility Text-to-Speech (TTS) Generator using gTTS.
"""
import io
from gtts import gTTS


def generate_speech(summary: str, actions: list[str], language: str = "Auto") -> bytes | None:
    """Converts summary and top recommended actions into MP3 bytes in memory."""
    try:
        top_actions = " ".join(actions[:3]) if actions else ""
        spoken_text = f"{summary} {top_actions}".strip()
        if not spoken_text:
            return None

        has_hindi_script = any("\u0900" <= ch <= "\u097F" for ch in spoken_text)
        tts_lang = "hi" if (language == "हिंदी" or has_hindi_script) else "en"

        tts = gTTS(text=spoken_text, lang=tts_lang, slow=False)
        mp3_fp = io.BytesIO()
        tts.write_to_fp(mp3_fp)
        mp3_fp.seek(0)
        return mp3_fp.getvalue()
    except Exception:
        return None
