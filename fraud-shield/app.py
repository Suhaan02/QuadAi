"""
FRAUD SHIELD - Soft Light-Themed Bilingual Frontend Application (Streamlit)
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
# 1. PAGE CONFIGURATION & SOFT, FRIENDLY LIGHT CSS
# ==============================================================================
st.set_page_config(
    page_title="Fraud Shield | Family Call & Message Safety",
    page_icon="🛡️",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
        color: #1E293B;
    }

    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {background: transparent !important;}

    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 3.5rem;
        max-width: 820px;
    }

    /* Warm, Calm Hero Banner */
    .hero-container {
        background: linear-gradient(135deg, #FFFFFF 0%, #F0FDFA 60%, #ECFDF5 100%);
        border: 1px solid #CCFBF1;
        border-top: 4px solid #0D9488;
        border-radius: 20px;
        padding: 1.6rem 1.8rem;
        margin-bottom: 1.15rem;
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.05);
    }
    .hero-pill {
        display: inline-block;
        background: #CCFBF1;
        color: #0F766E;
        font-size: 0.78rem;
        font-weight: 700;
        padding: 0.3rem 0.85rem;
        border-radius: 999px;
        margin-bottom: 0.65rem;
    }
    .hero-header-row {
        display: flex;
        align-items: center;
        gap: 0.85rem;
    }
    .hero-title {
        font-size: 2.05rem;
        font-weight: 800;
        color: #0F172A;
        margin: 0;
        letter-spacing: -0.4px;
    }
    .hero-tagline {
        font-size: 1.08rem;
        font-weight: 700;
        color: #0D9488;
        margin-top: 0.3rem;
        margin-bottom: 0.45rem;
    }
    .hero-desc {
        font-size: 0.98rem;
        color: #475569;
        margin: 0;
        line-height: 1.6;
    }

    /* Active Family Safe-Word & GPS Vault Strip */
    .vault-strip {
        background-color: #FFFFFF;
        border: 1px solid #CBD5E1;
        border-left: 4px solid #0D9488;
        border-radius: 14px;
        padding: 0.8rem 1.1rem;
        margin-bottom: 0.9rem;
        font-size: 0.92rem;
        color: #334155;
        line-height: 1.55;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
    }

    /* Soft Warm Co-Pilot Guide Card */
    .copilot-card {
        background-color: #FFFBEB;
        border: 1px solid #FDE68A;
        border-left: 4px solid #F59E0B;
        border-radius: 16px;
        padding: 1.05rem 1.25rem;
        margin-bottom: 1rem;
        color: #78350F;
        font-size: 0.97rem;
        line-height: 1.65;
    }

    /* GPS Location Mismatch Card (Soft Light Styling) */
    .gps-mismatch-card {
        background-color: #FEF2F2;
        border: 1.5px solid #FCA5A5;
        border-radius: 18px;
        padding: 1.15rem 1.3rem;
        margin: 1rem 0;
        box-shadow: 0 4px 14px rgba(239, 68, 68, 0.06);
    }
    .gps-header {
        font-weight: 800;
        color: #B91C1C;
        font-size: 0.96rem;
        margin-bottom: 0.75rem;
    }
    .gps-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 0.85rem;
    }
    .gps-cell-real {
        background: #ECFDF5;
        border: 1px solid #A7F3D0;
        border-radius: 12px;
        padding: 0.85rem;
    }
    .gps-cell-fake {
        background: #FFFFFF;
        border: 1px solid #FECACA;
        border-radius: 12px;
        padding: 0.85rem;
    }

    /* Friendly Pill Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: #E2E8F0;
        padding: 6px;
        border-radius: 14px;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 10px;
        padding: 0.6rem 1.2rem;
        font-weight: 600;
        font-size: 0.96rem;
        color: #475569;
    }
    .stTabs [aria-selected="true"] {
        background-color: #FFFFFF !important;
        color: #0F766E !important;
        box-shadow: 0 2px 6px rgba(15, 23, 42, 0.08);
    }

    /* Results Top Score Card */
    .result-hero-card {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 20px;
        padding: 1.45rem;
        margin-bottom: 1rem;
        box-shadow: 0 6px 20px rgba(15, 23, 42, 0.05);
    }
    .risk-badge {
        display: inline-block;
        padding: 0.42rem 1.05rem;
        border-radius: 999px;
        font-weight: 800;
        font-size: 0.95rem;
        letter-spacing: 0.5px;
        margin-bottom: 0.55rem;
    }
    .risk-high {
        background-color: #FEE2E2;
        color: #B91C1C;
        border: 1.5px solid #F87171;
    }
    .risk-medium {
        background-color: #FEF3C7;
        color: #B45309;
        border: 1.5px solid #FBBF24;
    }
    .risk-low {
        background-color: #D1FAE5;
        color: #065F46;
        border: 1.5px solid #34D399;
    }

    /* Calm-Down & Callback Banner */
    .callback-box {
        background-color: #FEF2F2;
        border: 2px solid #F87171;
        border-radius: 18px;
        padding: 1.25rem 1.4rem;
        margin: 1rem 0;
    }
    .callback-title {
        color: #991B1B;
        font-weight: 800;
        font-size: 1.18rem;
        margin-bottom: 0.4rem;
    }
    .callback-sub {
        color: #7F1D1D;
        font-size: 1rem;
        line-height: 1.6;
    }

    /* Summary & Flag Cards */
    .summary-card {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-left: 4px solid #0284C7;
        border-radius: 14px;
        padding: 1.15rem 1.3rem;
        color: #1E293B;
        font-size: 1.02rem;
        line-height: 1.65;
        margin-bottom: 1rem;
        box-shadow: 0 2px 10px rgba(15, 23, 42, 0.03);
    }
    .flag-card {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-left: 4px solid #EF4444;
        border-radius: 14px;
        padding: 1.05rem 1.25rem;
        margin-bottom: 0.85rem;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
    }
    .flag-indicator {
        font-weight: 700;
        color: #0F172A;
        font-size: 1.02rem;
    }
    .flag-evidence {
        font-style: italic;
        color: #991B1B;
        background-color: #FEF2F2;
        border: 1px solid #FECACA;
        padding: 0.5rem 0.8rem;
        border-radius: 8px;
        margin: 0.5rem 0;
        font-size: 0.93rem;
    }
    .flag-reason {
        color: #475569;
        font-size: 0.95rem;
        margin: 0;
        line-height: 1.5;
    }
    .action-step {
        background-color: #F0FDFA;
        border: 1px solid #99F6E4;
        border-radius: 12px;
        padding: 0.85rem 1.05rem;
        margin-bottom: 0.6rem;
        color: #0F172A;
        font-size: 0.98rem;
        line-height: 1.5;
    }
    .step-num {
        display: inline-block;
        background-color: #0D9488;
        color: #FFFFFF;
        font-weight: 800;
        width: 26px;
        height: 26px;
        line-height: 26px;
        text-align: center;
        border-radius: 50%;
        margin-right: 0.7rem;
        font-size: 0.85rem;
    }

    /* Soft Rounded Buttons */
    div.stButton > button {
        border-radius: 12px;
        font-weight: 600;
        font-size: 0.95rem;
        border: 1px solid #CBD5E1;
        background-color: #FFFFFF;
        color: #1E293B;
    }
    div.stButton > button:hover {
        border-color: #0D9488;
        color: #0F766E;
        background-color: #F0FDFA;
    }
    div.stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #0D9488 0%, #0F766E 100%);
        color: #FFFFFF;
        font-weight: 700;
        border: none;
        padding: 0.7rem 1.25rem;
        font-size: 1.02rem;
        box-shadow: 0 4px 12px rgba(13, 148, 136, 0.25);
    }
    div.stButton > button[kind="primary"]:hover {
        background: linear-gradient(135deg, #0F766E 0%, #115E59 100%);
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
# 4. HELPER FUNCTIONS & SOFT LIGHT SVG GAUGE RENDERER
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
    color_map = {"HIGH": "#DC2626", "MEDIUM": "#D97706", "LOW": "#059669"}
    stroke_color = color_map.get(risk_level, "#D97706")
    radius = 44
    circumference = 2 * 3.14159 * radius
    clamped = max(0, min(100, score))
    dash_offset = circumference * (1 - clamped / 100.0)

    return f"""
    <div style="display:flex; align-items:center; justify-content:center;">
        <svg width="120" height="120" viewBox="0 0 120 120">
            <circle cx="60" cy="60" r="{radius}" fill="none" stroke="#E2E8F0" stroke-width="10" />
            <circle cx="60" cy="60" r="{radius}" fill="none" stroke="{stroke_color}" stroke-width="10"
                stroke-dasharray="{circumference:.1f}" stroke-dashoffset="{dash_offset:.1f}"
                stroke-linecap="round" transform="rotate(-90 60 60)" />
            <text x="60" y="57" text-anchor="middle" fill="#0F172A" font-size="24" font-weight="800">{clamped}</text>
            <text x="60" y="75" text-anchor="middle" fill="#64748B" font-size="11" font-weight="600">/ 100</text>
        </svg>
    </div>
    """


# ==============================================================================
# 5. SIDEBAR: SAFETY, PRIVACY & ABOUT
# ==============================================================================
with st.sidebar:
    st.markdown("## 🛡️ About Fraud Shield")
    st.write(
        "**Fraud Shield** helps families stay calm and verify suspicious calls or messages "
        "by checking the **situation, GPS check-in, and family safe word** before sending money."
    )
    st.markdown("### 🚨 Indian Cyber Fraud Helpline")
    st.error(
        "**Lost money or shared OTP/bank details?**\n\n"
        "📞 **Call 1930** immediately (24x7 National Helpline)\n\n"
        "🌐 **Report Online:** [cybercrime.gov.in](https://cybercrime.gov.in/)"
    )
    st.markdown("### 🔒 Privacy & Safe Handling")
    st.info(
        "- Audio and messages are processed **in memory only** and are **never saved**.\n"
        "- Do not share passwords, OTPs, or full card numbers."
    )

# ==============================================================================
# 6. HERO HEADER & FAMILY SAFE-WORD + GPS VAULT
# ==============================================================================
st.markdown(
    """
    <div class="hero-container">
        <div class="hero-pill">🛡️ Simple Family Call & Message Safety • English & हिंदी</div>
        <div class="hero-header-row">
            <svg width="40" height="40" viewBox="0 0 24 24" fill="none">
                <path d="M12 2L4 5V11.09C4 16.14 7.41 20.85 12 22C16.59 20.85 20 16.14 20 11.09V5L12 2Z"
                      fill="#0D9488" fill-opacity="0.16" stroke="#0D9488" stroke-width="2"/>
                <path d="M9 12L11 14L15 10" stroke="#0F766E" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
            </svg>
            <div class="hero-title">FRAUD SHIELD</div>
        </div>
        <div class="hero-tagline">Verify the Situation, Not the Voice.</div>
        <p class="hero-desc">
            Received a panicked emergency call or scary message? Check your Family Safe Word and live location pin in one tap before sending money.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# Family Safe-Word & GPS Safety Circle Vault
with st.expander(
    f"🔐 Family Safety Setup  |  {st.session_state.relative_name}  •  Safe Word: {st.session_state.family_safe_word}  •  GPS: {st.session_state.live_gps_location}",
    expanded=False,
):
    st.caption("Set your family's secret code word and trusted location check-in pin.")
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
        "🆘 Check a Panicked Phone Call" if not is_hi else "🆘 घबराहट वाली कॉल जाँचें",
        "💬 Check an SMS or WhatsApp Message" if not is_hi else "💬 SMS या WhatsApp संदेश जाँचें",
    ])

    # ==========================================================================
    # TAB 1 (HIGHLIGHT FEATURE): BILINGUAL LIVE SPEAKERPHONE & VOICE-CLONE CHECKER
    # ==========================================================================
    with tab_panic:
        if is_hi:
            st.markdown(
                f"""
                <div class="copilot-card">
                    <strong>📢 कॉल पर यह पूछें (लाइव स्पीकरफोन गाइड):</strong><br>
                    1. फोन को <strong>Speakerphone</strong> पर रखें और नीचे माइक बटन दबाएँ।<br>
                    2. कॉलर से पूछें: <em>"रुकिए, पहले हमारा फैमिली सेफ-वर्ड बताइए — <strong>{st.session_state.family_safe_word}</strong> क्या है?"</em><br>
                    3. यदि वे टालें या पैसे मांगें, तो तुरंत रिकॉर्डिंग रोकें।
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                f"""
                <div class="copilot-card">
                    <strong>📢 What to Ask Out Loud on the Call:</strong><br>
                    1. Put the call on <strong>Speakerphone</strong> and tap the microphone below.<br>
                    2. Ask the caller: <em>"Hold on—tell me our Family Safe Word (<strong>{st.session_state.family_safe_word}</strong>) right now."</em><br>
                    3. Tap stop once they reply—Fraud Shield will check the call and their GPS location.
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.markdown("##### Try a Sample Emergency Call" if not is_hi else "##### उदाहरण कॉल आज़माएँ")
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

        st.markdown("##### 1. Listen to Call or Upload Recording" if not is_hi else "##### 1. कॉल सुनें या रिकॉर्डिंग डालें")
        st.session_state.auto_copilot = st.checkbox(
            "⚡ Auto-check and speak warning aloud right after recording stops"
            if not is_hi
            else "⚡ रिकॉर्डिंग रुकते ही अपने-आप जाँचें और बोलकर चेतावनी सुनाएँ",
            value=st.session_state.auto_copilot,
        )

        mic_audio = (
            st.audio_input("Tap to listen to speakerphone call (English / हिंदी)")
            if hasattr(st, "audio_input")
            else None
        )
        uploaded_audio = st.file_uploader(
            "Or choose a saved call recording (.wav, .mp3, .m4a, .ogg)" if not is_hi else "या कॉल रिकॉर्डिंग चुनें (.wav, .mp3, .m4a, .ogg)",
            type=["wav", "mp3", "m4a", "ogg"],
        )
        active_audio = mic_audio if mic_audio is not None else uploaded_audio

        if active_audio is not None:
            st.audio(active_audio)
            audio_sig = f"{active_audio.name}_{active_audio.size}"
            if st.session_state.get("last_transcribed_sig") != audio_sig:
                if active_audio.size > 15 * 1024 * 1024:
                    st.error("Audio exceeds 15 MB limit.")
                else:
                    with st.spinner(
                        "Automatically transcribing call audio..."
                        if not is_hi
                        else "कॉल ऑडियो को अपने-आप टेक्स्ट में बदला जा रहा है..."
                    ):
                        try:
                            live_text = transcribe_audio(active_audio)
                            st.session_state.panic_transcript = live_text
                            st.session_state.last_transcribed_sig = audio_sig
                            if st.session_state.auto_copilot:
                                execute_panic_verification(live_text, selected_language, auto_speak=True)
                            else:
                                st.rerun()
                        except Exception as err:
                            st.error(f"Could not read audio: {err}")

        st.markdown("##### 2. Quick Call Check" if not is_hi else "##### 2. कॉल के बारे में दो आसान सवाल")
        f_col1, f_col2 = st.columns(2)
        with f_col1:
            st.session_state.ctx_unknown_number = st.checkbox(
                "📞 Is this an unknown or new phone number?" if not is_hi else "📞 क्या यह अनजान या नया नंबर है?",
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
                f"🔑 Did they say '{st.session_state.family_safe_word}'?",
                options=safe_word_options,
                index=safe_word_options.index(st.session_state.ctx_safe_word)
                if st.session_state.ctx_safe_word in safe_word_options
                else 0,
            )

        st.markdown("##### 3. What Did the Caller Say?" if not is_hi else "##### 3. कॉलर ने क्या कहा?")
        st.session_state.panic_transcript = st.text_area(
            "Call transcript",
            value=st.session_state.panic_transcript,
            height=130,
            label_visibility="collapsed",
            placeholder="What the caller said will appear here, or you can type it briefly...",
        )

        p_btn1, p_btn2 = st.columns([3.2, 1])
        with p_btn1:
            run_panic_check = st.button(
                "🛡️ Check If This Call Is Safe" if not is_hi else "🛡️ जाँचें कि यह कॉल सुरक्षित है या नहीं",
                type="primary",
                use_container_width=True,
            )
        with p_btn2:
            st.button("Clear", key="clear_panic", use_container_width=True, on_click=clear_all)

        if run_panic_check:
            cleaned_transcript = st.session_state.panic_transcript.strip()
            if not cleaned_transcript:
                st.warning("Please tap a sample call above, record audio, or type what the caller said.")
            else:
                with st.spinner("Checking call details and GPS location..."):
                    try:
                        execute_panic_verification(cleaned_transcript, selected_language, auto_speak=False)
                    except Exception as err:
                        st.error(f"Could not complete check: {err}")

    # ==========================================================================
    # TAB 2 (SUPPORTING FEATURES): DIGITAL ARREST, TASK SCAMS, BANK KYC & UPI
    # ==========================================================================
    with tab_text:
        st.markdown("##### Try a Sample Suspicious Message")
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

        st.markdown("##### Paste the Message You Received")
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
            placeholder="Paste any suspicious Police/CBI threat, job offer, bank KYC link, or payment request here...",
        )

        t_btn1, t_btn2 = st.columns([3.2, 1])
        with t_btn1:
            run_text_check = st.button("🔍 Check Message", type="primary", use_container_width=True)
        with t_btn2:
            st.button("Clear", key="clear_text", use_container_width=True, on_click=clear_all)

        if run_text_check:
            cleaned_text = st.session_state.input_text.strip()
            if not cleaned_text:
                st.warning("Please paste a message or select one of the examples above.")
            else:
                with st.spinner("Checking message..."):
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
                        st.error(f"Could not complete check: {err}")

elif st.session_state.view_mode == "results" and st.session_state.analysis_result:
    # ==========================================================================
    # RESULTS VIEW: CALM-DOWN VERDICT, GPS RADAR, CALLBACK & WHATSAPP ALERT
    # ==========================================================================
    res = st.session_state.analysis_result
    risk_level = res.get("risk_level", "MEDIUM").upper()
    risk_score = int(res.get("risk_score", 50))
    badge_class = {"HIGH": "risk-high", "MEDIUM": "risk-medium", "LOW": "risk-low"}.get(risk_level, "risk-medium")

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
            f"Language: **{res.get('detected_language', 'Unknown')}** &nbsp;•&nbsp; "
            f"Explanation: **{res.get('output_language', selected_language)}**"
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
                <div class="gps-header">📍 Location Mismatch Found — Caller Is Not Where They Claim</div>
                <div class="gps-grid">
                    <div class="gps-cell-real">
                        <div style="color:#065F46; font-size:0.78rem; font-weight:700;">✅ Real Phone GPS Location</div>
                        <div style="color:#0F172A; font-size:1.08rem; font-weight:800; margin-top:0.2rem;">{st.session_state.live_gps_location}</div>
                        <div style="color:#047857; font-size:0.84rem; margin-top:0.2rem;">{st.session_state.relative_name}'s trusted phone</div>
                    </div>
                    <div class="gps-cell-fake">
                        <div style="color:#B91C1C; font-size:0.78rem; font-weight:700;">🚨 Caller Claimed Location</div>
                        <div style="color:#0F172A; font-size:1.08rem; font-weight:800; margin-top:0.2rem;">{claimed_loc}</div>
                        <div style="color:#B91C1C; font-size:0.84rem; margin-top:0.2rem;">Does not match live location</div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # 3. Calm-Down & Hang-Up Callback Box
    if risk_level in ("HIGH", "MEDIUM"):
        callback_line = (
            f"<strong>📞 Hang up now and call {st.session_state.relative_name} on their saved number: "
            f"<code>{st.session_state.relative_phone}</code></strong><br>"
            f"Ask for your secret Family Safe Word (<code>{st.session_state.family_safe_word}</code>) before sending any money."
            if st.session_state.is_panic_call_mode
            else "<strong>🛑 Do NOT send money, share OTPs/UPI PINs, or call any number written in this message.</strong>"
        )
        st.markdown(
            f"""
            <div class="callback-box">
                <div class="callback-title">🛑 {res.get('verdict_headline', 'Pause — Do Not Send Money Yet')}</div>
                <div class="callback-sub">{callback_line}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    if st.session_state.is_panic_call_mode:
        st.info(
            "💡 **Why This Helps:** Even if a scammer copies a family member's voice, "
            "they cannot pass your **Location Check**, **Family Safe Word**, and **Saved-Number Callback**."
        )

    if risk_level == "LOW":
        st.warning(
            "⚠️ **Stay Careful:** A low risk score does not guarantee safety. "
            "Never share OTPs or send money without checking directly with your family member."
        )

    # 4. Plain-Language Explanation
    st.markdown("#### 📋 What This Means")
    st.markdown(f'<div class="summary-card">{res.get("summary", "")}</div>', unsafe_allow_html=True)

    # 5. Numbered Action Steps
    st.markdown("#### ✅ What You Should Do Now")
    for idx, action in enumerate(res.get("recommended_actions", []), 1):
        st.markdown(
            f'<div class="action-step"><span class="step-num">{idx}</span>{action}</div>',
            unsafe_allow_html=True,
        )

    # 6. Red Flags & Evidence
    red_flags = res.get("red_flags", [])
    if red_flags:
        st.markdown("#### 🚩 Warning Signs Found")
        for flag in red_flags:
            st.markdown(
                f"""
                <div class="flag-card">
                    <div class="flag-indicator">⚠️ {flag.get('indicator', 'Warning Sign')}</div>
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
        with st.spinner("Preparing spoken guidance..."):
            st.session_state.tts_audio_bytes = generate_speech(
                res.get("verdict_headline", "") + ". " + res.get("summary", ""),
                res.get("recommended_actions", []),
                selected_language,
            )
            if st.session_state.tts_audio_bytes:
                st.rerun()
            else:
                st.warning("Spoken audio is temporarily unavailable.")

    if show_copy:
        st.code(format_copyable_report(res), language="text")

    st.caption(f"ℹ️ {res.get('uncertainty_note', 'This is an AI-assisted safety check, not legal proof.')}")