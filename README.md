<div align="center">

# 🛡️ FRAUD SHIELD
### **Verify the Situation, Not the Voice.**

*Bilingual (English & हिंदी) AI Safety Co-Pilot Protecting Families Against AI Voice-Clone Panic Calls, Digital Arrests, and Payment Scams*

[![Built for PromptWars](https://img.shields.io/badge/Hackathon-PromptWars%20x%20Quad%20Bengaluru-0D9488?style=for-the-badge)](https://github.com/Suhaan02/QuadAi)
[![Powered by Gemini](https://img.shields.io/badge/AI-Google%20Gemini%203.5%20Flash--Lite-2563EB?style=for-the-badge&logo=googlegemini&logoColor=white)](https://ai.google.dev/)
[![Streamlit App](https://img.shields.io/badge/Live%20Demo-Streamlit%20Cloud-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://YOUR_DEPLOYED_STREAMLIT_URL)
[![Languages](https://img.shields.io/badge/Languages-English%20%7C%20%E0%A4%B9%E0%A4%BF%E0%A4%82%E0%A4%A6%E0%A5%80-F59E0B?style=for-the-badge)](#)

[**🚀 Launch Live App**](https://YOUR_DEPLOYED_STREAMLIT_URL) • [**🧠 Why It’s Unique**](#-why-fraud-shield-is-different) • [**⚙️ System Architecture**](#️-how-it-works-system-architecture) • [**🔭 Future Roadmap**](#-future-roadmap)

</div>

---

## 🎯 The Problem: Panic Overrides Common Sense

Every day across India, families receive terrifying phone calls that sound *just like* their child or relative:
> *"Mom, my phone broke in a car accident in Jayanagar! The police are here—transfer ₹45,000 via UPI right now or they will arrest me. Don't tell Dad!"*

When victims are **scared, rushed, and emotionally overwhelmed**, they freeze. Even tech-aware individuals transfer money before verifying basic facts—and **traditional scam filters fail** because:
1. **Keyword blockers miss social engineering** and polite grooming conversations.
2. **Acoustic deepfake detectors struggle on compressed cellular lines** and break on newer voice-cloning models—a single false *"voice is real"* verdict can cost a family their savings.

---

## 💡 Why Fraud Shield Is Different

### Core Innovation: *"Verify the Situation, Not the Voice"*

Even a near-perfect AI voice clone fails **situational fact-checks**. Instead of guessing whether audio waveforms are synthetic, **Fraud Shield** cross-examines **four independent reality signals** in seconds:

| Signal Layer | What Fraud Shield Checks | Why Scammers Fail It |
| :--- | :--- | :--- |
| **1. 🔐 Family Safe-Word Vault** | Pre-agreed family code word (e.g., `MANGO-74`) stored in the Family Safety Vault | An AI voice clone or impersonator does not know a secret offline code word |
| **2. 📍 GPS Location Mismatch Radar** | Trusted Family-Circle check-in pin (e.g., *Shivajinagar, Bengaluru*) vs. where the caller claims to be (e.g., *Jayanagar, Bengaluru*) | Exposes physical impossibility side-by-side in plain view |
| **3. 📞 Call Context & Routine** | Unknown/foreign numbers, *"my phone broke"* excuses, and daily class/work schedule | Breaks the artificial urgency created by calling from an unsaved number |
| **4. 🧠 Structured LLM Behavioral Analysis** | Urgency, secrecy (*"don't tell Mom/Dad"*), and UPI/bank demands via Pydantic-validated Gemini reasoning | Converts panic into a calm, numbered action plan with a **"Hang Up & Call Saved Number"** prompt |

---

## ⚙️ How It Works (System Architecture)

```mermaid
flowchart LR
    A["🎙️ Live Speakerphone / Audio Upload<br/>or 💬 SMS / WhatsApp Text"] --> B["⚡ Multimodal Transcription<br/>(Gemini 3.5 Flash-Lite • In-Memory)"]
    C["🔐 Family Safety Vault<br/>• Secret Safe Word<br/>• Trusted GPS Pin (Shivajinagar)<br/>• Saved Real Phone Number"] --> D
    B --> D["🧠 Situation & Risk Engine<br/>(Pydantic Structured Schema<br/>+ Prompt-Injection Guardrails)"]
    D --> E{"Risk Band<br/>0 – 100"}
    E -->|HIGH / MEDIUM| F["🛑 Hang Up & Call Saved Number<br/>📍 GPS Mismatch Radar Card<br/>🔊 Spoken Advice (gTTS En/Hi)<br/>📲 1-Tap WhatsApp Family Alert<br/>🚨 India 1930 Helpline"]
    E -->|LOW| G["⚠️ Caution & Independent<br/>Verification Reminder"]