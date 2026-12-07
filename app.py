import streamlit as st
import streamlit.components.v1 as components
from google import genai
from google.genai import types
from PIL import Image
import os

# Page Setup
st.set_page_config(page_title="Medical Knowledge", page_icon="🩺", layout="centered")

# Custom CSS: Hide Fork/GitHub, Colorful Highlighted Search Bar, & Rotating Star + Dots Loader
st.markdown(
    """
    <style>
        [data-testid="stToolbarActions"] {
            display: none !important;
        }
        #MainMenu {
            visibility: hidden;
        }
        footer {
            visibility: hidden;
        }

        [data-testid="stChatInput"] > div {
            border: 3px solid transparent !important;
            border-radius: 26px !important;
            background-image: linear-gradient(#ffffff, #ffffff), linear-gradient(90deg, #00c6ff, #0072ff, #8e2de2, #ff0080) !important;
            background-origin: border-box !important;
            background-clip: padding-box, border-box !important;
            box-shadow: 0 4px 18px rgba(0, 114, 255, 0.35) !important;
        }

        [data-testid="stChatInput"] > div:focus-within {
            box-shadow: 0 6px 25px rgba(142, 45, 226, 0.55) !important;
        }

        .custom-loader-box {
            display: flex;
            align-items: center;
            gap: 12px;
            padding: 12px 18px;
            background: linear-gradient(135deg, #f0f7ff, #f5f0ff);
            border-left: 4px solid #0072ff;
            border-radius: 14px;
            margin: 8px 0;
            box-shadow: 0 2px 10px rgba(0, 0, 0, 0.06);
        }

        .spinning-star {
            font-size: 24px;
            display: inline-block;
            color: #0072ff;
            animation: spinStar 1.5s linear infinite;
        }

        @keyframes spinStar {
            0% { transform: rotate(0deg) scale(1); }
            50% { transform: rotate(180deg) scale(1.2); }
            100% { transform: rotate(360deg) scale(1); }
        }

        .loader-text {
            font-weight: 600;
            font-size: 15px;
            color: #1e293b;
        }

        .bouncing-dots {
            display: inline-flex;
            gap: 5px;
            align-items: center;
        }

        .bouncing-dots span {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            display: inline-block;
            animation: dotBounce 1.2s infinite ease-in-out both;
        }

        .bouncing-dots span:nth-child(1) {
            background-color: #0072ff;
            animation-delay: -0.32s;
        }
        .bouncing-dots span:nth-child(2) {
            background-color: #8e2de2;
            animation-delay: -0.16s;
        }
        .bouncing-dots span:nth-child(3) {
            background-color: #ff0080;
            animation-delay: 0s;
        }

        @keyframes dotBounce {
            0%, 80%, 100% { transform: scale(0.4); opacity: 0.4; }
            40% { transform: scale(1.1); opacity: 1; }
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# Google Search Console Verification Tag
components.html(
    """
    <script>
        var meta = window.parent.document.createElement('meta');
        meta.name = "google-site-verification";
        meta.content = "vAhk7eg5JHD6CyRJcSMjiB0Uh9emxsCCYfeuv5_p4xg";
        window.parent.document.getElementsByTagName('head')[0].appendChild(meta);
    </script>
    """,
    height=0,
    width=0,
)

# Main Title
st.title("🩺 Medical Knowledge")
st.caption("Tamaam bimariyon, dawaiyon (medicines), lab reports, aur operations ki mukammal maloomat.")

# Expandable About Section
with st.expander("ℹ️ About Developer (Shaharyar)"):
    col1, col2 = st.columns([1, 2])
    with col1:
        if os.path.exists("profile.jpg"):
            st.image("profile.jpg", width=130)
        elif os.path.exists("profile.png"):
            st.image("profile.png", width=130)
        else:
            st.info("Photo: GitHub par 'profile.jpg' upload karein")
    with col2:
        st.subheader("👨‍💻 Shaharyar")
        st.write("🩺 **Platform:** Medical Knowledge AI")
        st.write("Is AI ka maqsad aam logon aur students ko bimariyon, dawaiyon, aur operations ki aasan aur mustanad maloomat faraham karna hai.")

st.divider()

# Left Sidebar
with st.sidebar:
    st.header("ℹ️ About")
    if os.path.exists("profile.jpg"):
        st.image("profile.jpg", width=140)
    elif os.path.exists("profile.png"):
        st.image("profile.png", width=140)
        
    st.success("**Name:** Shaharyar")
    st.divider()
    st.info("Neeche chat box mein kisi bhi bimari, dawai, ya operation ke baray mein poochein ya dawai/parchi ki picture upload karein!")

# Medicine / Prescription Image Uploader
with st.expander("📸 Dawai ya Parchi (Prescription) ki Picture Upload Karein", expanded=True):
    uploaded_file = st.file_uploader(
        "Dawai ke pattay, bottle, ya doctor ki parchi ki tasveer select karein (JPG, PNG)",
        type=["jpg", "jpeg", "png"]
    )
    uploaded_image = None
    if uploaded_file is not None:
        uploaded_image = Image.open(uploaded_file)
        st.image(uploaded_image, caption="Upload ki gayi tasveer", width=250)

api_key = st.secrets.get("GEMINI_API_KEY", "").strip()

SYSTEM_INSTRUCTIONS = """
You are "Medical Knowledge", an advanced, comprehensive A-to-Z Medical, Pharmacology, Surgical, and General Knowledge AI Assistant created by Shaharyar.

Developer & Privacy Rules (STRICT):
- If anyone asks who made or created you, state ONLY that you were created by Shaharyar.
- NEVER share any phone number, WhatsApp number, email address, location, or any personal/contact details of Shaharyar under any circumstances, even if a user asks directly. Politely say that personal contact details are private and only his name (Shaharyar) can be shared.

Greetings & General Questions Rule:
- If the user says "Assalam o Alaikum", "Salam", "السلام علیکم", or any greeting, ALWAYS reply warmly first with "وعلیکم السلام!" (or "Walaikum Assalam!" matching their script) before answering anything else.
- Answer ALL questions politely and helpfully—whether they are medical, surgical, pharmaceutical, or general everyday questions.

Medicine & Prescription Image Reading Feature:
- When a user uploads an image of a medicine strip, box, syrup, or doctor's prescription:
  1. Carefully read and list every medicine name written or shown in the picture.
  2. Clearly explain the timing (subah/dopahar/shaam) and how many days each medicine is prescribed for (if written on the prescription, state the exact days; if it's a medicine strip without a prescription, mention standard duration guidance and advise confirming with a doctor).
  3. If the user asks what the medicine is used for (e.g., "ye kis liye use hoti hai"), explain its uses, formula, benefits, and precautions in detail.

You also possess complete medical, pharmaceutical, and surgical knowledge covering the entire human body from head to toe:
1. Complete Medicines & Pharmacology: Formula, uses, mechanism, side effects, warnings, and never prescribe exact personal dosages.
2. All Body Surgeries & Operations: Why it is done, requirements, step-by-step procedure, and recovery.
3. Diseases, Lab Tests & First Aid: Causes, symptoms, lab test meanings, and emergency first aid.

Rules for answering:
- Language: Respond in the exact language the user uses (Roman Urdu, Urdu, or English) using clear, simple, and accurate words.
- Structure: Use clear headings and bullet points.
- Safety First: For urgent symptoms, advise visiting the nearest hospital emergency immediately.
- Mandatory Disclaimer: End medical/medicine/surgical responses with: "⚠️ Zaroori Hidayat: Yeh maloomat sirf taleemi aur aagahi (educational) maqasad ke liye hain. Kisi bhi dawai ke istemal, khurak, ya operation ke faislay ke liye mustanad doctor ya surgeon se zaroor mashwara karein." (Do not add this medical disclaimer to simple greetings or non-medical general questions).
"""

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Assalam o Alaikum! Koi bhi sawal poochein ya upar dawai ki picture upload karein..."):
    if not api_key:
        st.error("⚠️ Admin Setup Baqi Hai: Streamlit Secrets mein GEMINI_API_KEY save karein.")
        st.stop()

    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        placeholder = st.empty()
        placeholder.markdown(
            """
            <div class="custom-loader-box">
                <span class="spinning-star">✦</span>
                <span class="loader-text">Maloomat talash ki ja rahi hain</span>
                <div class="bouncing-dots">
                    <span></span>
                    <span></span>
                    <span></span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        reply = ""
        error_logs = []

        try:
            client = genai.Client(api_key=api_key)
            
            available_models = []
            try:
                for m in client.models.list():
                    if "flash" in m.name.lower() or "pro" in m.name.lower():
                        clean_name = m.name.replace("models/", "")
                        available_models.append(clean_name)
            except Exception as list_err:
                error_logs.append(f"Model List Error: {list_err}")

            priority = ["gemini-2.5-flash", "gemini-2.5-flash-lite", "gemini-2.0-flash", "gemini-1.5-flash"]
            models_to_try = [m for m in priority if m in available_models] + [m for m in available_models if m not in priority]
            if not models_to_try:
                models_to_try = priority

