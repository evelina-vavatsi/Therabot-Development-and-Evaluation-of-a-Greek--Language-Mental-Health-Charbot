

import streamlit as st
import random
import requests
from datetime import date
import textwrap
from components.auth import require_session_state

st.set_page_config(page_title="TheraBot", layout="wide")

# =============================
# 🎨 Custom Styling
# =============================
st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700&family=Playfair+Display:ital,wght@1,600&display=swap" rel="stylesheet">

<style>
.stApp {
    background-image: url("data:image/svg+xml,%3csvg xmlns='http://www.w3.org/2000/svg' version='1.1' width='1440' height='560' preserveAspectRatio='none' viewBox='0 0 1440 560'%3e%3cg mask='url(%26quot%3b%23SvgjsMask2597%26quot%3b)' fill='none'%3e%3crect width='1440' height='560' fill='url(%26quot%3b%23SvgjsLinearGradient2598%26quot%3b)'/%3e%3c/g%3e%3cdefs%3e%3cmask id='SvgjsMask2597'%3e%3crect width='1440' height='560' fill='white'/%3e%3c/mask%3e%3clinearGradient x1='15.28%25' y1='-39.29%25' x2='84.72%25' y2='139.29%25' id='SvgjsLinearGradient2598'%3e%3cstop stop-color='%230e2a47' offset='0'/%3e%3cstop stop-color='rgba(224%2c255%2c253%2c1)' offset='1'/%3e%3c/linearGradient%3e%3c/defs%3e%3c/svg%3e");
    background-attachment: fixed;
    background-size: cover;
    background-position: center;
    font-family: 'Plus Jakarta Sans', sans-serif;
    color: #2c3e50;
}

.main-container {
    text-align: center;
    padding-top: 3em;
    padding-bottom: 4em;
}

h1 {
    font-family: 'Playfair Display', serif;
    font-size: 3.2em;
    color: #1c3d5a;
    letter-spacing: -0.5px;
    text-shadow: 1px 1px 2px #fff;
    animation: fadeInDown 1s ease-out;
}

.tagline {
    font-size: 1.4em;
    color: #203040;
    font-weight: 600;
    margin-top: -0.2em;
    animation: fadeIn 2s ease-in;
}

/* Quote title */
.quote-title {
    font-weight: 700;
    color: #0e2a47;
    margin-top: 1em;
}

/* Quote box */
.quote-box {
    font-style: italic;
    background: rgba(255, 255, 255, 0.55);
    border-radius: 12px;
    padding: 1.2em 1.5em;
    display: inline-block;
    color: #0e2a47;
    margin-top: 0.5em;
    font-size: 1.05em;
    box-shadow: 0px 3px 10px rgba(0, 0, 0, 0.08);
    max-width: 800px;
}

.cta {
    display: inline-block;
    background: linear-gradient(135deg, #9cc7ff, #78b0f7);
    color: #ffffff;
    padding: 0.9em 1.8em;
    border-radius: 12px;
    font-weight: 600;
    margin-top: 2em;
    text-decoration: none !important;
    box-shadow: 0px 6px 14px rgba(0, 0, 0, 0.15);
    transition: all 0.3s ease;
    border: none;
}
.cta:hover {
    background: linear-gradient(135deg, #88bcff, #66a8f3);
    transform: translateY(-3px);
    box-shadow: 0px 8px 18px rgba(0, 0, 0, 0.2);
}

.section {
    background: transparent;
    padding: 3em 2em;
    border-radius: 0;
    margin-top: 4em;
}
.section h2 {
    font-size: 1.8em;
    color: #1c3d5a;
    font-weight: 700;
    text-align: center;
    margin-bottom: 1.5em;
}

.feature-grid {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 2em;
}
.feature {
    width: 280px;
    background: linear-gradient(145deg, #e3f2ff, #c6e4ff);
    border-radius: 22px;
    padding: 1.6em;
    text-align: center;
    box-shadow: 0px 4px 10px rgba(0,0,0,0.08);
    transition: all 0.3s ease;
}
.feature:hover {
    background: linear-gradient(145deg, #d1e9ff, #b5dbff);
    transform: translateY(-6px);
    box-shadow: 0px 8px 16px rgba(0,0,0,0.1);
}
.feature h3 {
    font-weight: 600;
    color: #0e2a47;
    margin-bottom: 0.6em;
}
.feature p {
    font-size: 0.95em;
    color: #445b6b;
}

@keyframes fadeInDown {
    from { opacity: 0; transform: translateY(-20px); }
    to { opacity: 1; transform: translateY(0); }
}
@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}
</style>
""", unsafe_allow_html=True)

# =============================
# 🌿 Quote of the Day (dynamic or fallback)
# =============================
try:
    KRKRI_BASE = "http://ec2-3-19-37-251.us-east-2.compute.amazonaws.com:4000/v1/chat/completions"
    headers = {"Authorization": "Bearer sk-06WEXUkI-bxAQ8ndZ063og"}
    payload = {
        "model": "krikri-dpo-context",
        "messages": [
            {"role": "system", "content": "Είσαι CBT-based σύμβουλος και δημιουργείς σύντομα, πλήρη και νοηματικά quotes (μία πρόταση)."},
            {"role": "user", "content": "Δώσε ένα σύντομο 'Quote of the Day' εμπνευσμένο από τη γνωστική-συμπεριφορική θεραπεία, μία μόνο πρόταση με τελεία στο τέλος."}
        ],
        "temperature": 0.6,
        "max_tokens": 60
    }

    response = requests.post(KRKRI_BASE, headers=headers, json=payload, timeout=5)
    if response.status_code == 200:
        quote = response.json()["choices"][0]["message"]["content"].strip()

        # ✂️ Αν υπάρξει περισσότερη από μία προτάσεις, κράτα μόνο την πρώτη.
        if "." in quote:
            quote = quote.split(".")[0].strip() + "."

except Exception:
    cbt_quotes = [
        "Η δύναμή σου φαίνεται περισσότερο στις δύσκολες μέρες.",
        "Εστίασε σε όσα μπορείς να ελέγξεις και άφησε τα υπόλοιπα να φύγουν.",
        "Η αποδοχή είναι το πρώτο βήμα για την ηρεμία.",
        "Κάθε σκέψη είναι μόνο μια ιδέα — όχι η αλήθεια.",
        "Η καλοσύνη προς τον εαυτό σου είναι μια πράξη θάρρους."
    ]
    index = hash(str(date.today())) % len(cbt_quotes)
    quote = cbt_quotes[index]

# =============================
# 🌿 Home Page Content
# =============================
html_block = textwrap.dedent(f"""
<div class="main-container">
<h1>TheraBot</h1>
<p class="tagline">Ένας ψηφιακός σύμμαχος για την ψυχική σου ευεξία</p>

<h4 class="quote-title">💬 Quote of the Day</h4>
<div class="quote-box">“{quote}”</div>

<a href="/Emotion_Diary" class="cta">Ξεκίνα το Ημερολόγιο Συναισθημάτων</a>
</div>

<div class="section">
<h2>Τι μπορεί να κάνει το TheraBot για εσένα;</h2>
<div class="feature-grid">
    <div class="feature">
        <h3>💬 Θεραπευτικοί Διάλογοι</h3>
        <p>Ανάλυση συναισθημάτων, σκέψεων και γνωστικών στρεβλώσεων μέσα από φυσικό διάλογο.</p>
    </div>
    <div class="feature">
        <h3>📊 Παρακολούθηση Διάθεσης</h3>
        <p>Καθημερινή καταγραφή συναισθημάτων και αυτόματη εξαγωγή στατιστικών για τη συναισθηματική σου πορεία.</p>
    </div>
    <div class="feature">
        <h3>🧠 Προσωποποιημένη Στήριξη</h3>
        <p>Το μοντέλο προσαρμόζεται στον τρόπο που εκφράζεσαι και σου προτείνει τεχνικές CBT.</p>
    </div>
    <div class="feature">
        <h3>🌙 Ηρεμία & Ισορροπία</h3>
        <p>Με καθοδηγούμενες ασκήσεις mindfulness και θετικές υπενθυμίσεις για μια πιο ήρεμη μέρα.</p>
    </div>
</div>
</div>

<div style="text-align:center; margin-top:5em; color:#607580; font-size:0.9em;">
© 2025 Copywrite · Evelina Vavatsi
</div>
""")

st.markdown(html_block, unsafe_allow_html=True)






