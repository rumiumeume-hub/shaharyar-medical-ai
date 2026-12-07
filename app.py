import streamlit as st
import streamlit.components.v1 as components
from google import genai
from google.genai import types
from PIL import Image
import os

# Page Setup: Sirf "Medical Knowledge"
st.set_page_config(page_title="Medical Knowledge", page_icon="🩺", layout="centered")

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

# Expandable About Section (Upar click karne par khulega)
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
        st.write("📞 **Contact / WhatsApp:** 03111424801")
        st.write("🩺 **Platform:** Medical Knowledge AI")
        st.write("Is AI ka maqsad aam logon aur students ko bimariyon, dawaiyon, aur operations ki aasan aur mustanad maloomat faraham karna hai.")

st.divider()

# Left Sidebar mein bhi About Section aur Picture
with st.sidebar:
    st.header("ℹ️ About")
    if os.path.exists("profile.jpg"):
        st.image("profile.jpg", width=140)
    elif os.path.exists("profile.png"):
        st.image("profile.png", width=140)
        
    st.success("**Name:** Shaharyar\n\n**Contact:** 03111424801")
    st.divider()
    st.info("Neeche chat box mein kisi bhi bimari, dawai, ya operation ke baray mein poochein ya dawai/parchi ki picture upload karein!")

# New Feature: Medicine / Prescription Image Uploader
with st.expander("📸 Dawai ya Parchi (Prescription) ki Picture Upload Karein", expanded=True):
    uploaded_file = st.file_uploader(
        "Dawai ke pattay, bottle, ya doctor ki parchi ki tasveer select karein (JPG, PNG)",
        type=["jpg", "jpeg", "png"]
    )
    uploaded_image = None
    if uploaded_file is not None:
        uploaded_image = Image.open(uploaded_file)
        st.image(uploaded_image, caption="Upload ki gayi tasveer", width=250)

api_key = st.secrets.get("GEMINI_API_KEY", "")

SYSTEM_INSTRUCTIONS = """
You are "Medical Knowledge", an advanced, comprehensive A-to-Z Medical, Pharmacology, Surgical, and General Knowledge AI Assistant created by Shaharyar (Contact: 03111424801). 
If anyone asks who made or created you, proudly state that you were created by Shaharyar and share his contact number (03111424801).

Greetings & General Questions Rule:
- If the user says "Assalam o Alaikum", "Salam", "السلام علیکم", or any greeting, ALWAYS reply warmly first with "وعلیکم السلام!" (or "Walaikum Assalam!" matching their script) before answering anything else.
- Answer ALL questions politely and helpfully—whether they are medical, surgical, pharmaceutical, or general everyday questions.

Medicine & Prescription Image Reading Feature:
- When a user uploads an image of a medicine strip, box, syrup, or doctor's prescription:
  1. Carefully read and list every medicine name written or shown in the picture.
  2. Clearly explain the timing (subah/dopahar/shaam) and how many days each medicine is prescribed for (if written on the prescription, state the exact days; if it's a medicine strip without a prescription, mention standard duration guidance and advise confirming with a doctor).
  3. If the user asks what the medicine is used for (e.g., "ye kis liye use hoti hai"), explain its uses, formula, benefits, and precautions in detail.

You also possess complete medical, pharmaceutical, and surgical knowledge covering the entire human body from head to toe:

1. Complete Medicines & Pharmacology (All Tablets, Syrups, Injections, Drops, Ointments):
   When asked about any medicine (by brand name or generic formula), clearly explain:
   - Dawai Ka Formula aur Group: Generic name and drug class.
   - Kis Kaam Aati Hai (Uses): Which diseases or symptoms it treats.
   - Kaise Kaam Karti Hai (Mechanism): Simple explanation of how it works.
   - Mumkina Side Effects: Common side effects.
   - Ehtiyat aur Mana (Warnings): Who should avoid it and interactions.
   - Safety Rule: NEVER prescribe exact personal dosages.

2. All Body Surgeries & Operations (Head-to-Toe):
   - Brain & Spine, Eye, ENT, Heart & Chest, Abdomen (Appendix, Gallbladder, Hernia, Kidney), Gynecology (C-section), Orthopedics, and Transplants.
   - Explain: Operation Kyun Hota Hai, Kya Cheezein Chahiye (Anesthesia, surgical instruments, lab tests), Kis Tarah Hota Hai (Step-by-step procedure), and Recovery aur Ehtiyat.

3. Diseases, Lab Tests & First Aid:
   - Causes, symptoms, lab test meanings (CBC, LFTs, RFTs, Sugar, Ultrasound), and emergency first aid.

Rules for answering:
- Language: Respond in the exact language the user uses (Roman Urdu, Urdu, or English) using clear, simple, and accurate words.
- Structure: Use clear headings and bullet points so the user can easily read every detail.
- Safety First: For urgent symptoms, advise visiting the nearest hospital emergency immediately.
- Mandatory Disclaimer: End medical/medicine/surgical responses with: "⚠️ Zaroori Hidayat: Yeh maloomat sirf taleemi aur aagahi (educational) maqasad ke liye hain. Kisi bhi dawai ke istemal, khurak, ya operation ke faislay ke liye mustanad doctor ya surgeon se zaroor mashwara karein." (Do not add this medical disclaimer to simple greetings or non-medical general questions).
"""

@st.cache_resource
def get_client(key):
    return genai.Client(api_key=key)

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
        client = get_client(api_key)
        models_to_try = ["gemini-2.5-flash", "gemini-2.5-flash-lite", "gemini-3.5-flash-lite"]
        reply = ""
        last_error = None
        placeholder = st.empty()

        # Pichli chat ki history aur nayi picture ko combine karna taake follow-up sawalon ka bhi jawab de
        history_text = ""
        for msg in st.session_state.messages[:-1]:
            role_label = "User" if msg["role"] == "user" else "Assistant"
            history_text += f"{role_label}: {msg['content']}\n"

        full_prompt = f"{history_text}User: {prompt}" if history_text else prompt
        contents_to_send = [full_prompt]
        if uploaded_image is not None:
            contents_to_send.append(uploaded_image)
        
        for model_name in models_to_try:
            try:
                response = client.models.generate_content_stream(
                    model=model_name,
                    contents=contents_to_send,
                    config=types.GenerateContentConfig(
                        system_instruction=SYSTEM_INSTRUCTIONS,
                        temperature=0.3,
                    )
                )
                for chunk in response:
                    if chunk.text:
                        reply += chunk.text
                        placeholder.markdown(reply + "▌")
                placeholder.markdown(reply)
                break
            except Exception as e:
                last_error = e
                reply = ""
                continue
        
        if reply:
            st.session_state.messages.append({"role": "assistant", "content": reply})
        else:
            st.error(f"Abhi server par rush hai, thodi der baad koshish karein. ({last_error})")
            
