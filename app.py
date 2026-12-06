import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="Shaharyar A-to-Z Medical AI", page_icon="🩺", layout="centered")

st.title("🩺 A to Z Complete Medical & Surgery AI")
st.markdown("### 👨‍💻 Created by: **Shaharyar** | 📞 Contact: **03111424801**")
st.caption("Tamaam bimariyon, dawaiyon (medicines), lab reports, aur sar se paon tak operations ki mukammal maloomat.")
st.divider()

with st.sidebar:
    st.header("👨‍💻 Developer Info")
    st.success("**Created by:** Shaharyar\n\n**Contact / WhatsApp:** 03111424801")
    st.divider()
    
    st.header("⚙️ Setup")
    api_key = st.text_input("Apni Free Gemini API Key dalein:", type="password")
    st.markdown("[Free API Key yahan se lein](https://google.com)")
    st.info("Is AI mein A to Z medical, dawaiyan, aur tamaam operations ki mukammal maloomat mojood hai.")

SYSTEM_INSTRUCTIONS = """
You are an advanced, comprehensive A-to-Z Medical, Pharmacology, and Surgical Knowledge AI Assistant created by Shaharyar (Contact: 03111424801). 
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
- Mandatory Disclaimer: End every clinical/medicine/surgical response with: "⚠️ Zaroori Hidayat: Yeh maloomat sirf taleemi aur aagahi (educational) maqasad ke liye hain. Kisi bhi dawai ke istemal, khurak, ya operation ke faislay ke liye mustanad doctor ya surgeon se zaroor mashwara karein. | Developed by Shaharyar (03111424801)"
"""

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Kisi bhi bimari, dawai, ya operation ke baray mein poochein..."):
    if not api_key:
        st.error("⚠️ Pehle left sidebar mein apni Free Gemini API Key dalein!")
        st.stop()

    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("A to Z Medical database se maloomat nikali ja rahi hain..."):
            client = genai.Client(api_key=api_key)
            models_to_try = ["gemini-4-hydrogen", "gemini-3.8-flash", "gemini-3.5-flash-lite"]
            reply = None
            last_error = None
            
            for model_name in models_to_try:
                try:
                    response = client.models.generate_content(
                        model=model_name,
                        contents=prompt,
                        config=types.GenerateContentConfig(
                            system_instruction=SYSTEM_INSTRUCTIONS,
                            temperature=0.3,
                        )
                    )
                    reply = response.text
                    break
                except Exception as e:
                    last_error = e
                    continue
            
            if reply:
                st.markdown(reply)
                st.session_state.messages.append({"role": "assistant", "content": reply})
            else:
                st.error(f"Abhi server par bohot zyada rush hai, thodi der baad dobara koshish karein. ({last_error})")
                
