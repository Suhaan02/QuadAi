# FRAUD SHIELD — Frontend Implementation & AI Handoff Summary

## 1. Completed Frontend (`app.py`)
- **Theme (`.streamlit/config.toml` + CSS):** Dark Navy (`#0B132B` / `#1C2541`), Off-White (`#F8FAFC`), Emerald Green (`#10B981`).
- **Analyzer View (`view_mode == "analyzer"`):**
  - **Text Tab:** 4 one-click demo buttons (Digital Arrest, Fake CBI Parcel, Bank KYC, UPI Collect), source selector, 4,000-char input box, validation, Clear button.
  - **Audio Tab:** File uploader (`.wav/.mp3/.m4a/.ogg`, 15 MB max), mic capture (`st.audio_input`), transcription step, editable transcript box, and Analyze Transcript button.
- **Results View (`view_mode == "results"`):**
  - Risk badge (`HIGH`/`MEDIUM`/`LOW`), 0–100 progress bar, category, detected language, summary, Indian helpline callout (`1930` / `cybercrime.gov.in`), numbered checklist, red-flag cards, TTS button, copyable report, and Low-Risk / Deepfake uncertainty warnings.

## 2. Backend Handoff Hooks (`# TODO [BACKEND HOOK]` in `app.py`)
1. Add `GEMINI_API_KEY = "..."` to `.streamlit/secrets.toml`.
2. `backend/gemini.py`: Implement `analyze_scam(text: str, output_language: str) -> dict` using `google-genai` structured JSON output (`detected_language`, `output_language`, `risk_level`, `risk_score`, `scam_category`, `summary`, `red_flags`, `recommended_actions`, `urgent_help`, `uncertainty_note`).
3. `backend/audio.py`: Implement `transcribe_audio(uploaded_file) -> str` using Gemini multimodal audio.
4. `backend/speech.py`: Implement `generate_speech(summary: str, actions: list, language: str) -> bytes | None` using `gTTS`.
