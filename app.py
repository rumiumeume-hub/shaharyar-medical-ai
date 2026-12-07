import streamlit as st
import streamlit.components.v1 as components
from google import genai
from google.genai import types
from PIL import Image
import os

st.set_page_config(page_title="Medical Knowledge", page_icon="🩺", layout="centered")

st.markdown("""
<style>
[data-testid="stToolbarActions"] { display: none !important; }
#MainMenu, footer { visibility: hidden; }
[data-testid="stChatInput"] > div {
    border: 3px solid transparent !important;
    border-radius: 26px !important;
    background-image: linear-gradient(#ffffff, #ffffff), linear-gradient(90deg, #00c6ff, #0072ff, #8e2de2, #ff0080) !important;
    background-origin: border-box !important;
    background-clip: padding-box, border-box !important;
    box-shadow: 0 4px 18px rgba(0, 114, 255, 0.35) !important;
}
.custom-loader-box {
    display: flex; align-items: center; gap: 12px; padding: 12px 18px;
    background: linear-gradient(135deg, #f0f7ff, #f5f0ff);
    border-left: 4px solid #0072ff; border-radius: 14px; margin: 8px 0;
}
.spinning-star {
    font-size: 24px; display: inline-block; color: #0072ff;
    animation: spinStar 1.5s linear infinite;
}
@keyframes spinStar { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }
.loader-text { font-weight: 600; font-size: 15px; color: #1e293b; }
.bouncing-dots { display: inline-flex; gap: 5px; }
.bouncing-dots span {
    width: 8px; height: 8px; border-radius: 50%; display: inline-block;
    animation: dotBounce 1.2s infinite ease-in-out both;
}
.bouncing-dots span:nth-child(1) { background: #0072ff; animation-delay: -0.32s; }
.bouncing-dots span:nth-child(2) { background: #8e2de2; animation-delay: -0.16s; }
.bouncing-dots span:nth-child(3) { background: #ff0080; animation-delay: 0s; }
@keyframes dotBounce { 0%, 80%, 100% { transform: scale(0.4); opacity: 0.4; } 40% { transform: scale(1.1); opacity: 1; } }
</style>
""", unsafe_allow_html=True)

components.html("""
<script>
var meta = window.parent.document.createElement('meta');
meta.name = "google-site-verification";
meta.content = "vAhk7eg5JHD6CyRJcSMjiB0Uh9emxsCCYfeuv5_p4xg";
window.parent.document.getElementsByTagName('head')[0].appendChild(meta);
</script>
""", height=0, width=0)

st.title("🩺 Medical Knowledge")
st.caption("Tamaam bimariyon, dawaiyon (medicines), lab reports, aur operations ki mukammal maloomat.")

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

with st.sidebar:
    st.header("ℹ️ About")
    if os.path.exists("profile.jpg"):
        st.image("profile.jpg", width=140)
    elif os.path.exists("profile.png"):
        st.image("profile.png", width=140)
    st.success("**Name:** Shaharyar")
    st.divider()
    st.info("Neeche chat box mein kisi bhi bimari, dawai, ya operation ke baray mein poochein ya dawai/parchi ki picture upload karein!")

with st.expander("📸 Dawai ya Parchi (Prescription) ki Picture Upload Karein", expanded=True):
    uploaded_file = st.file_uploader("Dawai ke pattay, bottle, ya doctor ki parchi ki tasveer select karein (JPG, PNG)", type=["jpg", "jpeg", "png"])
    uploaded_image = Image.open(uploaded_file) if uploaded_file else None
    if uploaded_image:
        st.image(uploaded_image, caption="Upload ki gayi tasveer", width=250)

api_key = st.secrets.get("GEMINI_API_KEY", "").strip()

SYSTEM_INSTRUCTIONS = """
You are "Medical Knowledge", an advanced A-to-Z Medical, Pharmacology, Surgical, and General Knowledge AI Assistant created by Shaharyar.
STRICT PRIVACY: If asked who made you, say ONLY Shaharyar. NEVER share any phone number, WhatsApp, email, or personal info.
GREETINGS & GENERAL: If user says Salam/Assalam o Alaikum, reply warmly with "وعلیکم السلام!" first. Answer ALL medical, surgical, pharmaceutical, and general everyday questions politely in the user's language (Roman Urdu, Urdu, or English).
IMAGES: When given a medicine/prescription image, list every medicine, explain timing (subah/dopahar/shaam), days, uses, formula, and precautions.
MEDICAL KNOWLEDGE: For medicines explain formula, uses, mechanism, side effects, warnings (never prescribe exact personal doses). For surgeries explain why, requirements, steps, and recovery. For diseases/lab tests explain causes, symptoms, and first aid.
DISCLAIMER: End medical/medicine/surgical answers with: "⚠️ Zaroori Hidayat: Yeh maloomat sirf taleemi aur aagahi (educational) maqasad ke liye hain. Kisi bhi dawai ke istemal, khurak, ya operation ke faislay ke liye mustanad doctor ya surgeon se zaroor mashwara karein." (Skip disclaimer for simple greetings/non-medical chat).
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
        placeholder.markdown('<div class="custom-loader-box"><span class="spinning-star">✦</span><span class="loader-text">Maloomat talash ki ja rahi hain</span><div class="bouncing-dots"><span></span><span></span><span></span></div></div>', unsafe_allow_html=True)

        reply = ""
        errors = []
        client = genai.Client(api_key=api_key, http_options={"timeout": 15000})
        history_text = "\n".join([f"{'User' if m['role']=='user' else 'Assistant'}: {m['content']}" for m in st.session_state.messages[-6:-1]])
        full_prompt = f"{history_text}\nUser: {prompt}" if history_text else prompt
        contents = [full_prompt, uploaded_image] if uploaded_image else [full_prompt]

        for model_name in ["gemini-3.8-flash", "gemini-2.5-flash"]:
            try:
                res = client.models.generate_content(
                    model=model_name,
                    contents=contents,
                    config=types.GenerateContentConfig(system_instruction=SYSTEM_INSTRUCTIONS, temperature=0.3)
                )
                if res and res.text:
                    reply = res.text.strip()
                    placeholder.markdown(reply)
                    break
            except Exception as e:
                errors.append(f"{model_name}: {str(e)}")

        if reply:
            st.session_state.messages.append({"role": "assistant", "content": reply})
        else:
            placeholder.empty()
            st.error("Jawab nahi mil saka:\n\n" + "\n\n".join(errors))
            
