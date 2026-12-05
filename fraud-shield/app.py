"""
FRAUD SHIELD - Production Bilingual Frontend Application (Streamlit)
Hackathon: PromptWars x Quad Bengaluru
Main Highlight: Bilingual (English + हिंदी) AI Voice-Clone & Family Emergency Panic-Call Defense
("Verify the Situation, Not the Voice") + Live Speakerphone Co-Pilot + GPS Location Mismatch Radar
"""

import urllib.parse
import streamlit as st
from backend.gemini import analyze_scam
from backend.audio import transcribe_audio
from backend.speech import generate_speech

# ==============================================================================
# 1. PAGE CONFIGURATION & MODERN CYBERSECURITY CSS
# ==============================================================================
st.set_page_config(
    page_title="Fraud Shield | Verify the Situation, Not the Voice",
    page_icon="🛡️",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {background: transparent !important;}

    .block-container {
        padding-top: 1.4rem;
        padding-bottom: 3.5rem;
        max-width: 850px;
    }

    /* Hero Banner */
    .hero-container {
        background: radial-gradient(circle at top right, rgba(16, 185, 129, 0.18), transparent 55%),
                    linear-gradient(145deg, #16213E 0%, #0B132B 100%);
        border: 1px solid rgba(58, 80, 107, 0.75);
        border-top: 3px solid #10B981;
        border-radius: 16px;
        padding: 1.45rem 1.7rem;
        margin-bottom: 1.1rem;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.35);
    }
    .hero-pill {
        display: inline-block;
        background: rgba(16, 185, 129, 0.15);
        color: #34D399;
        border: 1px solid rgba(16, 185, 129, 0.4);
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 1.1px;
        padding: 0.25rem 0.75rem;
        border-radius: 999px;
        text-transform: uppercase;
        margin-bottom: 0.55rem;
    }
    .hero-header-row {
        display: flex;
        align-items: center;
        gap: 0.8rem;
    }
    .hero-title {
        font-size: 2.1rem;
        font-weight: 800;
        color: #F8FAFC;
        margin: 0;
        letter-spacing: -0.5px;
    }
    .hero-tagline {
        font-size: 1.05rem;
        font-weight: 600;
        color: #34D399;
        margin-top: 0.3rem;
        margin-bottom: 0.4rem;
    }
    .hero-desc {
        font-size: 0.92rem;
        color: #94A3B8;
        margin: 0;
        line-height: 1.5;
    }

    /* Active Family Safe-Word & GPS Vault Strip */
    .vault-strip {
        background: linear-gradient(135deg, rgba(56, 189, 248, 0.12) 0%, rgba(16, 185, 129, 0.10) 100%);
        border: 1px solid rgba(56, 189, 248, 0.38);
        border-radius: 12px;
        padding: 0.75rem 1.05rem;
        margin-bottom: 0.9rem;
        font-size: 0.85rem;
        color: #E2E8F0;
        line-height: 1.5;
    }

    /* Live Speakerphone Co-Pilot Prompt Card */
    .copilot-card {
        background: linear-gradient(135deg, rgba(245, 158, 11, 0.14) 0%, rgba(30, 41, 59, 0.88) 100%);
        border: 1.5px solid rgba(245, 158, 11, 0.55);
        border-radius: 12px;
        padding: 0.95rem 1.15rem;
        margin-bottom: 0.95rem;
        color: #FEF3C7;
        font-size: 0.92rem;
        line-height: 1.55;
    }

    /* GPS Location Mismatch Card */
    .gps-mismatch-card {
        background: linear-gradient(135deg, rgba(239, 68, 68, 0.15) 0%, rgba(15, 23, 42, 0.92) 100%);
        border: 1.5px solid #EF4444;
        border-radius: 14px;
        padding: 1.05rem 1.25rem;
        margin: 0.95rem 0;
    }
    .gps-header {
        font-weight: 800;
        color: #FCA5A5;
        font-size: 0.95rem;
        text-transform: uppercase;
        letter-spacing: 0.6px;
        margin-bottom: 0.65rem;
    }
    .gps-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 0.8rem;
    }
    .gps-cell-real {
        background: rgba(16, 185, 129, 0.12);
        border: 1px solid rgba(16, 185, 129, 0.45);
        border-radius: 10px;
        padding: 0.75rem;
    }
    .gps-cell-fake {
        background: rgba(239, 68, 68, 0.14);
        border: 1px solid rgba(239, 68, 68, 0.45);
        border-radius: 10px;
        padding: 0.75rem;
    }

    /* Tabs Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: #111A33;
        padding: 6px;
        border-radius: 12px;
        border: 1px solid #263556;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px;
        padding: 0.55rem 1.15rem;
        font-weight: 600;
        color: #94A3B8;
    }
    .stTabs [aria-selected="true"] {
        background-color: #1E2D4D !important;
        color: #34D399 !important;
    }

    /* Results Cards */
    .result-hero-card {
        background: linear-gradient(145deg, #16213E 0%, #0F172A 100%);
        border: 1px solid #2D3F63;
        border-radius: 16px;
        padding: 1.4rem;
        margin-bottom: 1rem;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.3);
    }
    .risk-badge {
        display: inline-block;
        padding: 0.4rem 1rem;
        border-radius: 999px;
        font-weight: 800;
        font-size: 0.95rem;
        letter-spacing: 0.9px;
        text-transform: uppercase;
        margin-bottom: 0.55rem;
    }
    .risk-high {
        background-color: rgba(239, 68, 68, 0.16);
        color: #FCA5A5;
        border: 1.5px solid #EF4444;
    }
    .risk-medium {
        background-color: rgba(245, 158, 11, 0.16);
        color: #FCD34D;
        border: 1.5px solid #F59E0B;
    }
    .risk-low {
        background-color: rgba(16, 185, 129, 0.16);
        color: #6EE7B7;
        border: 1.5px solid #10B981;
    }

    /* Big Calm-Down & Callback Banner */
    .callback-box {
        background: linear-gradient(135deg, rgba(239, 68, 68, 0.22) 0%, rgba(127, 29, 29, 0.32) 100%);
        border: 2px solid #EF4444;
        border-radius: 14px;
        padding: 1.2rem 1.35rem;
        margin: 1rem 0;
    }
    .callback-title {
        color: #FFFFFF;
        font-weight: 800;
        font-size: 1.15rem;
        margin-bottom: 0.35rem;
    }
    .callback-sub {
        color: #FECACA;
        font-size: 0.95rem;
        line-height: 1.5;
    }

    /* Summary & Flag Cards */
    .summary-card {
        background-color: #16213E;
        border: 1px solid #2D3F63;
        border-left: 4px solid #38BDF8;
        border-radius: 12px;
        padding: 1.1rem 1.25rem;
        color: #F1F5F9;
        font-size: 0.98rem;
        line-height: 1.6;
        margin-bottom: 1rem;
    }
    .flag-card {
        background-color: #16213E;
        border: 1px solid #2D3F63;
        border-left: 4px solid #EF4444;
        border-radius: 12px;
        padding: 1rem 1.2rem;
        margin-bottom: 0.8rem;
    }
    .flag-indicator {
        font-weight: 700;
        color: #F8FAFC;
        font-size: 0.98rem;
    }
    .flag-evidence {
        font-style: italic;
        color: #FCA5A5;
        background-color: rgba(11, 19, 43, 0.75);
        border: 1px solid rgba(239, 68, 68, 0.25);
        padding: 0.45rem 0.75rem;
        border-radius: 6px;
        margin: 0.5rem 0;
        font-size: 0.88rem;
    }
    .flag-reason {
        color: #CBD5E1;
        font-size: 0.9rem;
        margin: 0;
    }
    .action-step {
        background-color: rgba(16, 185, 129, 0.08);
        border: 1px solid rgba(16, 185, 129, 0.28);
        border-radius: 10px;
        padding: 0.75rem 1rem;
        margin-bottom: 0.55rem;
        color: #F1F5F9;
        font-size: 0.94rem;
    }
    .step-num {
        display: inline-block;
        background-color: #10B981;
        color: #06281E;
        font-weight: 800;
        width: 24px;
        height: 24px;
        line-height: 24px;
        text-align: center;
        border-radius: 50%;
        margin-right: 0.65rem;
        font-size: 0.82rem;
    }

    div.stButton > button {
        border-radius: 10px;
        font-weight: 600;
    }
    div.stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #10B981 0%, #059669 100%);
        color: #042118;
        font-weight: 700;
        border: none;
        padding: 0.65rem 1.2rem;
        font-size: 1rem;
        box-shadow: 0 4px 14px rgba(16, 185, 129, 0.3);
    }
    div.stButton > button[kind="primary"]:hover {
        color: #FFFFFF;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ==============================================================================
# 2. DEMO SCENARIOS (BILINGUAL VOICE-CLONE + GPS MISMATCH + ALL OTHER SCAMS)
# ==============================================================================
PANIC_CALL_DEMOS = {
    "🆘 Panicked Son (English + GPS Mismatch)": {
        "unknown_number": True,
        "safe_word_status": "Failed / Caller did NOT say the Family Safe Word",
        "text": (
            "Mom please don't panic, my phone broke in a car accident in Jayanagar! "
            "I'm calling from a stranger's phone. The police officer here says if we don't pay "
            "₹45,000 hospital and settlement fee via UPI right now, they will arrest me and file an FIR. "
            "Please don't tell Dad—just send it immediately to this UPI ID, I can't talk long!"
        ),
    },
    "🇮🇳 घबराया हुआ बेटा कॉल (Hindi Voice Clone)": {
        "unknown_number": True,
        "safe_word_status": "Dodged / Refused to answer Family Safe Word",
        "text": (
            "पापा मैं आरव बोल रहा हूँ, प्लीज जल्दी करो! जयनगर में मेरा एक्सीडेंट हो गया है और पुलिस ने मुझे "
            "पकड़ लिया है। मेरा फोन टूट गया है इसलिए दूसरे नंबर से कॉल कर रहा हूँ। इंस्पेक्टर साहब कह रहे हैं "
            "₹60,000 अभी UPI पर भेजो वरना जेल भेज देंगे। मम्मी को बिल्कुल मत बताना!"
        ),
    },
}

TEXT_SCAM_DEMOS = {
    "🚨 Digital Arrest (CBI / Police)": {
        "source": "WhatsApp",
        "text": (
            "URGENT NOTICE - MUMBAI CRIME BRANCH & CBI: Your Aadhaar number [Aadhaar Redacted] "
            "has been linked to a money laundering case (FIR #MH-904/2026). You are placed "
            "under DIGITAL ARREST immediately. Do NOT disconnect this video call and do NOT inform "
            "any family member. Transfer ₹1,45,000 to the RBI Verification Account within 30 minutes."
        ),
    },
    "💼 Prepaid Task / Telegram Job Scam": {
        "source": "WhatsApp",
        "text": (
            "Congratulations! You earned ₹300 for liking 3 YouTube videos. To unlock VIP Merchant "
            "Task #4 and withdraw your ₹4,800 bonus, join our Telegram group and deposit ₹5,000 "
            "prepaid task security—100% guaranteed instant return!"
        ),
    },
    "🏦 Bank KYC Account Block": {
        "source": "SMS",
        "text": (
            "Dear Customer, Your SBI YONO account will be suspended today at 5:00 PM because "
            "your PAN & KYC details have expired. Click http://sbi-kyc-update-verify.in immediately "
            "and enter your ATM PIN and OTP to avoid permanent account freeze."
        ),
    },
    "💸 UPI Collect Request Scam": {
        "source": "WhatsApp",
        "text": (
            "Bhaiya I accidentally sent ₹15,000 to your Google Pay number instead of my mother's "
            "hospital bill! Please check the payment request I just sent and enter your UPI PIN "
            "to accept and return my money urgently."
        ),
    },
}

# ==============================================================================
# 3. SESSION STATE INITIALIZATION
# ==============================================================================
def init_session_state():
    defaults = {
        "view_mode": "analyzer",
        "input_text": "",
        "message_source": "WhatsApp",
        "panic_transcript": "",
        "is_panic_call_mode": False,
        "analysis_result": None,
        "tts_audio_bytes": None,
        "auto_play_tts": False,
        # Family Safe-Word & GPS Safety Circle Defaults
        "relative_name": "Aarav (Son)",
        "relative_phone": "+91 98765 43210",
        "family_safe_word": "MANGO-74",
        "live_gps_location": "Shivajinagar, Bengaluru",
        "relative_routine": "In college classes (9:00 AM – 4:00 PM)",
        # Situation Verification Controls
        "ctx_unknown_number": True,
        "ctx_safe_word": "Failed / Caller did NOT say the Family Safe Word",
        "auto_copilot": True,
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val

init_session_state()

# ==============================================================================
# 4. HELPER FUNCTIONS & SVG GAUGE RENDERER
# ==============================================================================
def load_panic_demo(label: str):
    demo = PANIC_CALL_DEMOS[label]
    st.session_state.panic_transcript = demo["text"]
    st.session_state.ctx_unknown_number = demo["unknown_number"]
    st.session_state.ctx_safe_word = demo["safe_word_status"]
    st.session_state.view_mode = "analyzer"


def load_text_demo(label: str):
    demo = TEXT_SCAM_DEMOS[label]
    st.session_state.input_text = demo["text"]
    st.session_state.message_source = demo["source"]
    st.session_state.view_mode = "analyzer"


def clear_all():
    st.session_state.input_text = ""
    st.session_state.panic_transcript = ""
    st.session_state.analysis_result = None
    st.session_state.is_panic_call_mode = False
    st.session_state.tts_audio_bytes = None
    st.session_state.auto_play_tts = False
    st.session_state.view_mode = "analyzer"


def execute_panic_verification(transcript_text: str, lang_choice: str, auto_speak: bool = False):
    situation_ctx = {
        "relative_name": st.session_state.relative_name,
        "live_gps_location": st.session_state.live_gps_location,
        "routine": st.session_state.relative_routine,
        "unknown_number": "Yes (Unknown/New Number)" if st.session_state.ctx_unknown_number else "No (Known Number)",
        "safe_word_status": st.session_state.ctx_safe_word,
    }
    res = analyze_scam(
        transcript_text,
        lang_choice,
        source="Live Speakerphone / Emergency Voice Note",
        situation_context=situation_ctx,
    )
    st.session_state.analysis_result = res
    st.session_state.is_panic_call_mode = True
    st.session_state.tts_audio_bytes = None
    if auto_speak:
        st.session_state.tts_audio_bytes = generate_speech(
            res.get("verdict_headline", "") + ". " + res.get("summary", ""),
            res.get("recommended_actions", []),
            lang_choice,
        )
        st.session_state.auto_play_tts = True
    st.session_state.view_mode = "results"
    st.rerun()


def format_copyable_report(result: dict) -> str:
    lines = [
        "🛡️ FRAUD SHIELD ALERT",
        f"Verdict: {result.get('verdict_headline', '')}",
        f"Risk Level: {result['risk_level']} ({result['risk_score']}/100)",
        f"Category: {result['scam_category']}",
        f"Trusted GPS Pin: {st.session_state.live_gps_location} | Caller Claimed: {result.get('claimed_location', 'Unknown')}",
        f"\nWhy: {result['summary']}",
        "\nImmediate Steps:",
    ]
    for idx, act in enumerate(result.get("recommended_actions", []), 1):
        lines.append(f"{idx}. {act}")
    lines.append("\nEmergency Helpline (India): Call 1930 | https://cybercrime.gov.in/")
    return "\n".join(lines)


def render_risk_gauge_svg(score: int, risk_level: str) -> str:
    color_map = {"HIGH": "#EF4444", "MEDIUM": "#F59E0B", "LOW": "#10B981"}
    stroke_color = color_map.get(risk_level, "#F59E0B")
    radius = 44
    circumference = 2 * 3.14159 * radius
    clamped = max(0, min(100, score))
    dash_offset = circumference * (1 - clamped / 100.0)

    return f"""
    <div style="display:flex; align-items:center; justify-content:center;">
        <svg width="120" height="120" viewBox="0 0 120 120">
            <circle cx="60" cy="60" r="{radius}" fill="none" stroke="#1E293B" stroke-width="10" />
            <circle cx="60" cy="60" r="{radius}" fill="none" stroke="{stroke_color}" stroke-width="10"
                stroke-dasharray="{circumference:.1f}" stroke-dashoffset="{dash_offset:.1f}"
                stroke-linecap="round" transform="rotate(-90 60 60)" />
            <text x="60" y="57" text-anchor="middle" fill="#F8FAFC" font-size="24" font-weight="800">{clamped}</text>
            <text x="60" y="75" text-anchor="middle" fill="#94A3B8" font-size="11" font-weight="600">/ 100</text>
        </svg>
    </div>
    """


# ==============================================================================
# 5. SIDEBAR: SAFETY, PRIVACY & ABOUT
# ==============================================================================
with st.sidebar:
    st.markdown("## 🛡️ About Fraud Shield")
    st.write(
        "**Fraud Shield** protects panicked users against **AI voice-clone family emergencies**, "
        "digital arrest threats, prepaid task scams, and UPI phishing by verifying the **situation, GPS check-in, and safe word**."
    )
    st.markdown("### 🚨 Indian Cyber Fraud Helpline")
    st.error(
        "**Lost money or shared OTP/bank details?**\n\n"
        "📞 **Call 1930** immediately (24x7 National Helpline)\n\n"
        "🌐 **Report Online:** [cybercrime.gov.in](https://cybercrime.gov.in/)"
    )
    st.markdown("### 🔒 Privacy & Architecture Note")
    st.info(
        "- Audio and messages are processed **in memory only** and **never stored**.\n"
        "- Mobile browsers sandbox cellular dialer audio, so Fraud Shield uses **Live Speakerphone Co-Pilot** + **Family Circle GPS Check-In**."
    )

# ==============================================================================
# 6. HERO HEADER & FAMILY SAFE-WORD + GPS VAULT
# ==============================================================================
st.markdown(
    """
    <div class="hero-container">
        <div class="hero-pill">● Bilingual (English / हिंदी) • Verify the Situation, Not the Voice</div>
        <div class="hero-header-row">
            <svg width="38" height="38" viewBox="0 0 24 24" fill="none">
                <path d="M12 2L4 5V11.09C4 16.14 7.41 20.85 12 22C16.59 20.85 20 16.14 20 11.09V5L12 2Z"
                      fill="#10B981" fill-opacity="0.2" stroke="#10B981" stroke-width="2"/>
                <path d="M9 12L11 14L15 10" stroke="#34D399" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
            </svg>
            <div class="hero-title">FRAUD SHIELD</div>
        </div>
        <div class="hero-tagline">Spot it. Stop it. Before it costs anything.</div>
        <p class="hero-desc">
            Put a suspicious call on speakerphone—Fraud Shield checks your Family Safe Word and live GPS check-in pin in English or Hindi before you send a single rupee.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# Family Safe-Word & GPS Safety Circle Vault
with st.expander(
    f"🔐 Family Safety Vault  |  {st.session_state.relative_name}  •  Safe Word: {st.session_state.family_safe_word}  •  GPS: {st.session_state.live_gps_location}",
    expanded=False,
):
    st.caption("Configure your family's secret code word and trusted Family-Circle GPS check-in pin.")
    v_col1, v_col2 = st.columns(2)
    with v_col1:
        st.session_state.relative_name = st.text_input("Family Member Name", value=st.session_state.relative_name)
        st.session_state.family_safe_word = st.text_input("Secret Family Safe Word", value=st.session_state.family_safe_word)
    with v_col2:
        st.session_state.relative_phone = st.text_input("Saved Real Phone Number", value=st.session_state.relative_phone)
        st.session_state.live_gps_location = st.text_input(
            "Trusted Phone Live GPS Check-In", value=st.session_state.live_gps_location
        )

col_lang, col_vault_info = st.columns([1.15, 1.85])
with col_lang:
    selected_language = st.selectbox(
        "🌐 Language / भाषा",
        options=["Auto", "English", "हिंदी"],
        index=0,
    )
with col_vault_info:
    st.markdown(
        f"""
        <div class="vault-strip">
            🔑 <strong>Safe Word:</strong> <code>{st.session_state.family_safe_word}</code> &nbsp;|&nbsp;
            📍 <strong>Live GPS Pin:</strong> <code>{st.session_state.live_gps_location}</code>
        </div>
        """,
        unsafe_allow_html=True,
    )

is_hi = selected_language == "हिंदी"

# ==============================================================================
# 7. VIEW ROUTING: ANALYZER vs. RESULTS
# ==============================================================================
if st.session_state.view_mode == "analyzer":
    tab_panic, tab_text = st.tabs([
        "🆘 Live Panic-Call & Voice-Clone Co-Pilot" if not is_hi else "🆘 लाइव पैनिक-कॉल और वॉयस-क्लोन सुरक्षा",
        "💬 Check SMS / WhatsApp / Task Scam" if not is_hi else "💬 SMS / WhatsApp / जॉब स्कैम जाँचें",
    ])

    # ==========================================================================
    # TAB 1 (HIGHLIGHT FEATURE): BILINGUAL LIVE SPEAKERPHONE & VOICE-CLONE CHECKER
    # ==========================================================================
    with tab_panic:
        # Bilingual Live Speakerphone Prompt Script
        if is_hi:
            st.markdown(
                f"""
                <div class="copilot-card">
                    <strong>📢 लाइव स्पीकरफोन गाइड (कॉल पर यह पूछें):</strong><br>
                    1. फोन को <strong>Speakerphone</strong> पर रखें और नीचे माइक बटन दबाएँ।<br>
                    2. कॉलर से पूछें: <em>"रुकिए, पहले हमारा फैमिली सेफ-वर्ड (Safe Word) बताइए — <strong>{st.session_state.family_safe_word}</strong> क्या है?"</em><br>
                    3. यदि वे टालें या पैसे मांगें, तो तुरंत रिकॉर्डिंग रोकें।
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                f"""
                <div class="copilot-card">
                    <strong>📢 Live Speakerphone Co-Pilot (Ask This Out Loud on the Call):</strong><br>
                    1. Put the call on <strong>Speakerphone</strong> and tap the microphone below.<br>
                    2. Ask the caller: <em>"Hold on—tell me our Family Safe Word (<strong>{st.session_state.family_safe_word}</strong>) right now."</em><br>
                    3. Tap stop as soon as they speak—Fraud Shield will auto-check the transcript & GPS location.
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.markdown("##### ⚡ 1-Tap Bilingual Panic-Call Demos" if not is_hi else "##### ⚡ 1-क्लिक पैनिक-कॉल डेमो (English / हिंदी)")
        p_cols = st.columns(2)
        for idx, label in enumerate(PANIC_CALL_DEMOS.keys()):
            with p_cols[idx % 2]:
                st.button(
                    label,
                    key=f"panic_demo_{idx}",
                    use_container_width=True,
                    on_click=load_panic_demo,
                    args=(label,),
                )

        st.markdown("##### 🎙️ Step 1: Live Speakerphone Mic or Call Recording" if not is_hi else "##### 🎙️ चरण 1: लाइव स्पीकरफोन माइक या कॉल रिकॉर्डिंग")
        st.session_state.auto_copilot = st.checkbox(
            "⚡ One-Tap Live Co-Pilot: Auto-transcribe, verify & speak warning immediately after recording"
            if not is_hi
            else "⚡ वन-टैप लाइव को-पायलट: रिकॉर्डिंग रुकते ही अपने-आप जाँचें और हिंदी/अंग्रेजी में चेतावनी सुनाएँ",
            value=st.session_state.auto_copilot,
        )

        mic_audio = (
            st.audio_input("Tap to listen to speakerphone call (English / हिंदी)")
            if hasattr(st, "audio_input")
            else None
        )
        uploaded_audio = st.file_uploader(
            "Or upload call recording (.wav, .mp3, .m4a, .ogg)" if not is_hi else "या कॉल रिकॉर्डिंग अपलोड करें (.wav, .mp3, .m4a, .ogg)",
            type=["wav", "mp3", "m4a", "ogg"],
        )
        active_audio = mic_audio if mic_audio is not None else uploaded_audio

        if active_audio is not None:
            st.audio(active_audio)
            if st.session_state.auto_copilot and mic_audio is not None:
                with st.spinner("Live Co-Pilot: Transcribing & verifying situation..." if not is_hi else "लाइव को-पायलट: कॉल की जाँच हो रही है..."):
                    try:
                        live_text = transcribe_audio(mic_audio)
                        st.session_state.panic_transcript = live_text
                        execute_panic_verification(live_text, selected_language, auto_speak=True)
                    except Exception as err:
                        st.error(f"Live Co-Pilot error: {err}")
            else:
                if st.button("📝 Transcribe & Analyze Audio" if not is_hi else "📝 ऑडियो ट्रांसक्राइब करें और जाँचें", use_container_width=True):
                    if active_audio.size > 15 * 1024 * 1024:
                        st.error("Audio exceeds 15 MB limit.")
                    else:
                        with st.spinner("Transcribing call audio (English / Hindi / Hinglish)..."):
                            try:
                                live_text = transcribe_audio(active_audio)
                                st.session_state.panic_transcript = live_text
                                if st.session_state.auto_copilot:
                                    execute_panic_verification(live_text, selected_language, auto_speak=True)
                            except Exception as err:
                                st.error(f"Transcription failed: {err}")

        st.markdown("##### 🔍 Step 2: Situation Fact-Check" if not is_hi else "##### 🔍 चरण 2: स्थिति की सच्चाई जाँचें (Fact-Check)")
        f_col1, f_col2 = st.columns(2)
        with f_col1:
            st.session_state.ctx_unknown_number = st.checkbox(
                "📞 Calling from an unknown / new number?" if not is_hi else "📞 अनजान या नए नंबर से कॉल आ रहा है?",
                value=st.session_state.ctx_unknown_number,
            )
        with f_col2:
            safe_word_options = [
                "Failed / Caller did NOT say the Family Safe Word",
                "Dodged / Refused to answer Family Safe Word",
                "Not asked yet",
                "Verified — Caller gave exact Safe Word",
            ]
            st.session_state.ctx_safe_word = st.selectbox(
                f"🔑 Safe Word ('{st.session_state.family_safe_word}') Status",
                options=safe_word_options,
                index=safe_word_options.index(st.session_state.ctx_safe_word)
                if st.session_state.ctx_safe_word in safe_word_options
                else 0,
            )

        st.markdown("##### 📝 Step 3: Call Transcript (English / हिंदी / Hinglish)" if not is_hi else "##### 📝 चरण 3: कॉलर क्या कह रहा है?")
        st.session_state.panic_transcript = st.text_area(
            "Call transcript",
            value=st.session_state.panic_transcript,
            height=130,
            label_visibility="collapsed",
            placeholder="Transcript appears here after recording/uploading audio, or paste what the caller said...",
        )

        p_btn1, p_btn2 = st.columns([3.2, 1])
        with p_btn1:
            run_panic_check = st.button(
                "🛡️ Verify Situation & GPS Now" if not is_hi else "🛡️ अभी स्थिति और लोकेशन जाँचें",
                type="primary",
                use_container_width=True,
            )
        with p_btn2:
            st.button("🗑️ Clear", key="clear_panic", use_container_width=True, on_click=clear_all)

        if run_panic_check:
            cleaned_transcript = st.session_state.panic_transcript.strip()
            if not cleaned_transcript:
                st.warning("Click a Panic-Call Demo above, record/upload audio, or type what the caller said.")
            else:
                with st.spinner("Verifying GPS check-in, safe-word status, and transcript..."):
                    try:
                        execute_panic_verification(cleaned_transcript, selected_language, auto_speak=False)
                    except Exception as err:
                        st.error(f"Verification failed: {err}")

    # ==========================================================================
    # TAB 2 (SUPPORTING FEATURES): DIGITAL ARREST, TASK SCAMS, BANK KYC & UPI
    # ==========================================================================
    with tab_text:
        st.markdown("##### ⚡ Other Indian Scam Examples (Click to Load)")
        demo_cols = st.columns(2)
        for idx, label in enumerate(TEXT_SCAM_DEMOS.keys()):
            with demo_cols[idx % 2]:
                st.button(
                    label,
                    key=f"text_demo_{idx}",
                    use_container_width=True,
                    on_click=load_text_demo,
                    args=(label,),
                )

        st.markdown("##### 📩 Paste Suspicious SMS, WhatsApp, or Job/Investment Offer")
        st.session_state.message_source = st.selectbox(
            "Where did you receive this?",
            options=["WhatsApp", "SMS", "Telegram", "Email", "Other"],
            index=["WhatsApp", "SMS", "Telegram", "Email", "Other"].index(st.session_state.message_source)
            if st.session_state.message_source in ["WhatsApp", "SMS", "Telegram", "Email", "Other"]
            else 0,
        )

        st.session_state.input_text = st.text_area(
            "Paste suspicious message",
            value=st.session_state.input_text,
            height=150,
            max_chars=4000,
            label_visibility="collapsed",
            placeholder="Paste any suspicious Digital Arrest notice, Telegram prepaid task offer, Bank KYC link, or UPI request...",
        )

        t_btn1, t_btn2 = st.columns([3.2, 1])
        with t_btn1:
            run_text_check = st.button("🔍 Analyze Message", type="primary", use_container_width=True)
        with t_btn2:
            st.button("🗑️ Clear", key="clear_text", use_container_width=True, on_click=clear_all)

        if run_text_check:
            cleaned_text = st.session_state.input_text.strip()
            if not cleaned_text:
                st.warning("Please paste a message or select one of the examples above.")
            else:
                with st.spinner("Analyzing message patterns with Gemini AI..."):
                    try:
                        st.session_state.analysis_result = analyze_scam(
                            cleaned_text,
                            selected_language,
                            source=st.session_state.message_source,
                        )
                        st.session_state.is_panic_call_mode = False
                        st.session_state.tts_audio_bytes = None
                        st.session_state.auto_play_tts = False
                        st.session_state.view_mode = "results"
                        st.rerun()
                    except Exception as err:
                        st.error(f"Analysis failed: {err}")

elif st.session_state.view_mode == "results" and st.session_state.analysis_result:
    # ==========================================================================
    # RESULTS VIEW: CALM-DOWN VERDICT, GPS RADAR, CALLBACK & WHATSAPP ALERT
    # ==========================================================================
    res = st.session_state.analysis_result
    risk_level = res.get("risk_level", "MEDIUM").upper()
    risk_score = int(res.get("risk_score", 50))
    badge_class = {"HIGH": "risk-high", "MEDIUM": "risk-medium", "LOW": "risk-low"}.get(risk_level, "risk-medium")

    # Auto-play spoken warning if Live Co-Pilot triggered it
    if st.session_state.tts_audio_bytes:
        st.audio(st.session_state.tts_audio_bytes, format="audio/mp3", autoplay=st.session_state.auto_play_tts)
        st.session_state.auto_play_tts = False

    # 1. Top Visual Gauge + Category Card
    st.markdown('<div class="result-hero-card">', unsafe_allow_html=True)
    g_col, info_col = st.columns([1, 2.2])
    with g_col:
        st.markdown(render_risk_gauge_svg(risk_score, risk_level), unsafe_allow_html=True)
    with info_col:
        st.markdown(f'<div class="risk-badge {badge_class}">🚨 {risk_level} RISK</div>', unsafe_allow_html=True)
        st.markdown(f"#### {res.get('scam_category', 'Suspicious Activity')}")
        st.caption(
            f"Detected Language: **{res.get('detected_language', 'Unknown')}** &nbsp;•&nbsp; "
            f"Output: **{res.get('output_language', selected_language)}**"
        )
    st.markdown("</div>", unsafe_allow_html=True)

    # 2. GPS LOCATION MISMATCH RADAR (Shivajinagar vs. Jayanagar)
    claimed_loc = res.get("claimed_location", "Not mentioned")
    if res.get("location_mismatch_detected") or (
        st.session_state.is_panic_call_mode and claimed_loc and claimed_loc.lower() != "not mentioned"
    ):
        st.markdown(
            f"""
            <div class="gps-mismatch-card">
                <div class="gps-header">📍 GPS LOCATION MISMATCH DETECTED — SITUATION DOES NOT MATCH</div>
                <div class="gps-grid">
                    <div class="gps-cell-real">
                        <div style="color:#6EE7B7; font-size:0.75rem; font-weight:700; text-transform:uppercase;">✅ Trusted Phone GPS Check-In</div>
                        <div style="color:#FFFFFF; font-size:1.05rem; font-weight:800; margin-top:0.2rem;">{st.session_state.live_gps_location}</div>
                        <div style="color:#A7F3D0; font-size:0.8rem; margin-top:0.2rem;">{st.session_state.relative_name}'s real phone pin</div>
                    </div>
                    <div class="gps-cell-fake">
                        <div style="color:#FCA5A5; font-size:0.75rem; font-weight:700; text-transform:uppercase;">🚨 Caller Claimed Location</div>
                        <div style="color:#FFFFFF; font-size:1.05rem; font-weight:800; margin-top:0.2rem;">{claimed_loc}</div>
                        <div style="color:#FECACA; font-size:0.8rem; margin-top:0.2rem;">Conflicts with live check-in!</div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # 3. Big Calm-Down & Hang-Up Callback Box
    if risk_level in ("HIGH", "MEDIUM"):
        callback_line = (
            f"<strong>📞 Hang up immediately and call {st.session_state.relative_name} on their saved number: "
            f"<code>{st.session_state.relative_phone}</code></strong><br>"
            f"Ask for your secret Family Safe Word (<code>{st.session_state.family_safe_word}</code>) before sending any money."
            if st.session_state.is_panic_call_mode
            else "<strong>🛑 Do NOT transfer money, share OTPs/UPI PINs, or call back any number inside this message.</strong>"
        )
        st.markdown(
            f"""
            <div class="callback-box">
                <div class="callback-title">🛑 {res.get('verdict_headline', 'STOP — Do Not Send Money Yet')}</div>
                <div class="callback-sub">{callback_line}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    if st.session_state.is_panic_call_mode:
        st.info(
            "🎙️ **Why Situation Verification Works:** Even if a scammer clones a relative's voice in English or Hindi, "
            "they fail the **GPS Check-In**, **Family Safe-Word**, and **Saved-Number Callback** check."
        )

    if risk_level == "LOW":
        st.warning(
            "⚠️ **Stay Cautious:** A LOW risk score does **not** prove a call or message is genuine. "
            "Never share OTPs or transfer money without verifying independently."
        )

    # 4. Plain-Language Explanation
    st.markdown("#### 📋 Plain-Language Explanation")
    st.markdown(f'<div class="summary-card">{res.get("summary", "")}</div>', unsafe_allow_html=True)

    # 5. Numbered Action Steps
    st.markdown("#### ✅ What You Should Do Right Now")
    for idx, action in enumerate(res.get("recommended_actions", []), 1):
        st.markdown(
            f'<div class="action-step"><span class="step-num">{idx}</span>{action}</div>',
            unsafe_allow_html=True,
        )

    # 6. Red Flags & Evidence
    red_flags = res.get("red_flags", [])
    if red_flags:
        st.markdown("#### 🚩 Warning Signals Detected")
        for flag in red_flags:
            st.markdown(
                f"""
                <div class="flag-card">
                    <div class="flag-indicator">⚠️ {flag.get('indicator', 'Suspicious Signal')}</div>
                    <div class="flag-evidence">"{flag.get('evidence', '')}"</div>
                    <p class="flag-reason">{flag.get('reason', '')}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # 7. Indian Emergency Helpline Footer
    st.error(
        f"🚨 **Indian Cyber Fraud Helpline:** {res.get('urgent_help', 'Call 1930 immediately and report at https://cybercrime.gov.in/')}"
    )

    st.divider()

    # 8. Action Bar: Listen (TTS), Alert Family on WhatsApp, Copy, Reset
    wa_text = urllib.parse.quote(
        f"🚨 FRAUD SHIELD ALERT: {res.get('verdict_headline', 'Possible scam detected')} "
        f"(Risk: {risk_level} {risk_score}/100). GPS shows {st.session_state.relative_name} at "
        f"{st.session_state.live_gps_location}, NOT {claimed_loc}. Call {st.session_state.relative_phone} immediately!"
    )
    wa_url = f"https://wa.me/?text={wa_text}"

    act_col1, act_col2, act_col3, act_col4 = st.columns(4)
    with act_col1:
        listen_clicked = st.button("🔊 Listen", use_container_width=True)
    with act_col2:
        st.link_button("📲 Alert Family", wa_url, use_container_width=True)
    with act_col3:
        show_copy = st.button("📋 Copy", use_container_width=True)
    with act_col4:
        if st.button("🔄 New Check", type="primary", use_container_width=True):
            clear_all()
            st.rerun()

    if listen_clicked:
        with st.spinner("Generating spoken guidance..."):
            st.session_state.tts_audio_bytes = generate_speech(
                res.get("verdict_headline", "") + ". " + res.get("summary", ""),
                res.get("recommended_actions", []),
                selected_language,
            )
            if st.session_state.tts_audio_bytes:
                st.rerun()
            else:
                st.warning("Audio playback temporarily unavailable.")

    if show_copy:
        st.code(format_copyable_report(res), language="text")

    st.caption(f"ℹ️ {res.get('uncertainty_note', 'AI output is an indicator, not proof.')}")