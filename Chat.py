import streamlit as st
import random, time
from ASR import record_and_transcribe
from bot import generate_reply  # ✅ συνδέει το TheraBot model

st.set_page_config(page_title="TheraBot", layout="wide")

# ==============================
# 🎨 ΙΔΙΟ BACKGROUND ΜΕ HOME + ΕΦΕ (χωρίς anchors 🔗)
# ==============================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&display=swap');

a[data-testid="stHeaderAction"], a[href^="#"] { 
    display: none !important; 
}
@keyframes fadeIn { from {opacity: 0; transform: translateY(10px);} to {opacity: 1; transform: translateY(0);} }
@keyframes softGlow { 0%,100% { box-shadow: 0 0 15px rgba(74,144,226,0.2);} 50% { box-shadow: 0 0 25px rgba(74,144,226,0.35);} }

.stApp {
    background-image: url("data:image/svg+xml,%3csvg xmlns='http://www.w3.org/2000/svg' version='1.1' xmlns:xlink='http://www.w3.org/1999/xlink' xmlns:svgjs='http://svgjs.dev/svgjs' width='1440' height='560' preserveAspectRatio='none' viewBox='0 0 1440 560'%3e%3cg mask='url(%26quot%3b%23SvgjsMask2597%26quot%3b)' fill='none'%3e%3crect width='1440' height='560' x='0' y='0' fill='url(%26quot%3b%23SvgjsLinearGradient2598%26quot%3b)'/%3e%3cpath d='M1440 0L1019.35 0L1440 121.86z' fill='rgba(255%2c255%2c255%2c.1)'/%3e%3cpath d='M1019.35 0L1440 121.86L1440 302.68L584.23 0z' fill='rgba(255%2c255%2c255%2c.075)'/%3e%3cpath d='M584.23 0L1440 302.68L1440 408.07L394.72 0z' fill='rgba(255%2c255%2c255%2c.05)'/%3e%3cpath d='M394.72 0L1440 408.07L1440 496.3L206.16 0z' fill='rgba(255%2c255%2c255%2c.025)'/%3e%3cpath d='M0 560L59.7 560L0 457z' fill='rgba(0%2c0%2c0%2c.1)'/%3e%3cpath d='M0 457L59.7 560L400.6 560L0 246.34z' fill='rgba(0%2c0%2c0%2c.075)'/%3e%3cpath d='M0 246.34L400.6 560L1020.89 560L0 219.86z' fill='rgba(0%2c0%2c0%2c.05)'/%3e%3cpath d='M0 219.86L1020.89 560L1077.5 560L0 93.69z' fill='rgba(0%2c0%2c0%2c.025)'/%3e%3c/g%3e%3cdefs%3e%3cmask id='SvgjsMask2597'%3e%3crect width='1440' height='560' fill='white'/%3e%3c/mask%3e%3clinearGradient x1='15.28%25' y1='-39.29%25' x2='84.72%25' y2='139.29%25' gradientUnits='userSpaceOnUse' id='SvgjsLinearGradient2598'%3e%3cstop stop-color='%230e2a47' offset='0'/%3e%3cstop stop-color='rgba(224%2c255%2c253%2c1)' offset='1'/%3e%3c/linearGradient%3e%3c/defs%3e%3c/svg%3e");
    background-attachment: fixed;
    background-size: cover;
    background-position: center;
    font-family: 'Inter', sans-serif;
}
.header {
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(12px);
    border-radius: 20px;
    padding: 2.5rem 3rem;
    margin-bottom: 2rem;
    text-align: center;
    box-shadow: 0 6px 25px rgba(0,0,0,0.1);
    animation: fadeIn 1.2s ease-in-out;
}
.header h1 { font-size: 2.6rem; font-weight: 700; color: #0e2a47; animation: fadeIn 1.5s ease-in-out; }
.header p { color: #1c314e; font-size: 1.05rem; animation: fadeIn 1.8s ease-in-out; }

[data-testid="stChatMessage"] {
    padding: 1rem;
    margin: 0.7rem 0;
    border-radius: 18px;
    backdrop-filter: blur(10px);
    box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    animation: fadeIn 0.6s ease-in-out;
    transition: transform 0.2s ease;
}
[data-testid="stChatMessage"]:hover { transform: scale(1.02); }
[data-testid="stChatMessage"][data-testid*='user'] { background: rgba(240,248,255,0.6); text-align: right; }
[data-testid="stChatMessage"][data-testid*='assistant'] { background: rgba(255,255,255,0.25); }

div[data-baseweb="input"] > div {
    background: rgba(255,255,255,0.85);
    border-radius: 14px;
    border: 1px solid #bcdffb;
    transition: all 0.25s ease-in-out;
}
div[data-baseweb="input"] > div:focus-within { box-shadow: 0 0 10px rgba(74,144,226,0.4); }

.stButton > button {
    background: linear-gradient(90deg, #4a90e2, #357ab8);
    color: white;
    border-radius: 10px;
    font-weight: 600;
    padding: 0.5em 0.9em;
    transition: all 0.25s ease-in-out;
    animation: softGlow 4s infinite;
}
.stButton > button:hover {
    transform: scale(1.05);
    box-shadow: 0px 4px 14px rgba(74,144,226,0.4);
}
</style>
""", unsafe_allow_html=True)

# ==============================
# Περιεχόμενο
# ==============================
st.markdown("""
<div class="header">
    <h1>🤖 TheraBot</h1>
    <p>Καλώς ήρθες! Πώς νιώθεις σήμερα; Μπορείς να γράψεις ή να μιλήσεις ελεύθερα.</p>
</div>
""", unsafe_allow_html=True)

# ==============================
# Κατάσταση συνομιλίας
# ==============================
if "messages" not in st.session_state:
    st.session_state.messages = []
if "free_input" not in st.session_state:
    st.session_state.free_input = ""

# Εμφάνιση ιστορικού
for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

status = st.empty()
def ui_tick(level, elapsed, silence):
    status.info(f"🎙️ Καταγραφή… {elapsed:0.1f}s • παύση {silence:0.1f}s")

st.divider()
c_text, c_mic, c_send = st.columns([10, 1, 1])

with c_text:
    st.session_state.free_input = st.text_input(
        "Τι σκέφτεσαι;",
        value=st.session_state.free_input,
        label_visibility="collapsed",
        key="text_box",
        placeholder="Μοιράσου ό,τι νιώθεις..."
    )

with c_mic:
    mic_clicked = st.button("🎙", help="Έναρξη εγγραφής φωνής")

with c_send:
    send_clicked = st.button("➤", help="Αποστολή")

# ==============================
# 🎙️ Εγγραφή & μεταγραφή φωνής
# ==============================
if mic_clicked:
    st.toast("🎙️ Ξεκίνησα να ακούω...", icon="🎧")
    with st.spinner("Μεταγραφή σε εξέλιξη…"):
        text = record_and_transcribe(on_tick=ui_tick)
    status.empty()
    if text and text.strip():
        st.session_state.messages.append({"role": "user", "content": text})
        with st.chat_message("user"):
            st.markdown(text)
        with st.chat_message("assistant"):
            reply_text = generate_reply(st.session_state.messages)
            st.markdown(reply_text)
        st.session_state.messages.append({"role": "assistant", "content": reply_text})

# ==============================
# 📝 Είσοδος μέσω κειμένου
# ==============================
if send_clicked and st.session_state.free_input.strip():
    prompt = st.session_state.free_input.strip()
    st.session_state.free_input = ""

    print("✅ SEND BUTTON CLICKED")
    print("🎯 Calling generate_reply()")

    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        reply_text = generate_reply(st.session_state.messages)
        st.markdown(reply_text)

    st.session_state.messages.append({"role": "assistant", "content": reply_text})


