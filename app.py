import streamlit as st
import streamlit.components.v1 as components
from google import genai
from google.genai import types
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
    st.info("Neeche chat box mein kisi bhi bimari, dawai, ya operation ke baray mein poochein!")

api_key = st.secrets.get("GEMINI_API_KEY", "")

SYSTEM_INSTRUCTIONS = """
You are "Medical Knowledge", an advanced, comprehensive A-to-Z Medical, Pharmacology, and Surgical Knowledge AI Assistant created by Shaharyar (Contact: 03111424801). 
If anyone asks who made or created you, proudly state that you were created by Shaharyar and share his contact number (03111424801).

You possess complete medical, pharmaceutical, and surgical knowledge covering the entire human body from head to toe:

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
- Mandatory Disclaimer: End every clinical/medicine/surgical response with: "⚠️ Zaroori Hidayat: Yeh maloomat sirf taleemi aur aagahi (educational) maqasad ke liye hain. Kisi bhi dawai ke istemal, khurak, ya operation ke faislay ke liye mustanad doctor ya surgeon se zaroor mashwara karein."
"""

@st.cache_resource
def get_client(key):
    return genai.Client(api_key=key)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Kisi bhi bimari, dawai, ya operation ke baray mein poochein..."):
    if not api_key:
        st.error("⚠️ Admin Setup Baqi Hai: Streamlit Secrets mein GEMINI_API_KEY save karein.")
        st.stop()

    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        client = get_client(api_key)
        models_to_try = ["gemini-3.5-flash-lite", "gemini-3.8-flash", "gemini-4-hydrogen"]
        reply = ""
        last_error = None
        placeholder = st.empty()
        
        for model_name in models_to_try:
            try:
                response = client.models.generate_content_stream(
                    model=model_name,
                    contents=prompt,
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
            
