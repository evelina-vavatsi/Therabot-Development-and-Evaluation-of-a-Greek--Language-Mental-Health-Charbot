import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date

st.set_page_config(page_title="Ημερολόγιο Συναισθημάτων", layout="wide")

st.title("🪶 Ημερολόγιο Συναισθημάτων")

# -------------------------------------
# 🎨 Custom CSS — ίδια χρώματα & φόντο, μόνο εφέ
# -------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&display=swap');

/* ✨ Fade-in animation */
@keyframes fadeIn {
    from {opacity: 0; transform: translateY(15px);}
    to {opacity: 1; transform: translateY(0);}
}

/* Φόντο σελίδας — ίδιο */
.stApp {
    background: linear-gradient(135deg, #0e2a47, #e0fffd);
    background-attachment: fixed;
    background-size: cover;
    background-position: center;
    font-family: 'Inter', sans-serif;
    animation: fadeIn 1s ease-in-out;
}

/* Απόκρυψη link icons */
a[data-testid="stHeaderAction"], a[href^="#"] {
    display: none !important;
}

/* Ελαφρύ fade στα sections */
.block-container > * {
    animation: fadeIn 1.2s ease-in-out;
}

/* Τίτλοι — ίδια χρώματα */
h1, h2, h3, h4, h5 {
    color: #1c2a40;
    font-weight: 600;
    letter-spacing: -0.3px;
}

/* Tabs — ίδια, απλά πιο ομαλά */
.stTabs [data-baseweb="tab-list"] {
    border-bottom: 2px solid rgba(255, 255, 255, 0.3);
    margin-bottom: 1em;
}
.stTabs [data-baseweb="tab-list"] button {
    background-color: rgba(255,255,255,0.85);
    border-radius: 0px !important;
    border: 1px solid rgba(0,0,0,0.1);
    margin-right: 4px;
    padding: 0.6em 1.3em;
    color: #1c2a40;
    font-weight: 500;
    transition: all 0.25s ease-in-out;
}
.stTabs [data-baseweb="tab-list"] button:hover {
    background-color: #bcdffb;
    transform: translateY(-2px);
}
.stTabs [data-baseweb="tab-list"] button[aria-selected="true"] {
    background-color: #4a90e2;
    color: white;
    border-bottom: 3px solid #1c2a40;
    box-shadow: 0 3px 12px rgba(74,144,226,0.3);
}

/* Είσοδοι */
textarea, input, select {
    background-color: rgba(255,255,255,0.9) !important;
    border: 1px solid #bcdffb !important;
    border-radius: 10px !important;
    color: #1c1c1c !important;
    font-size: 0.95rem !important;
    transition: box-shadow 0.3s ease;
}
textarea:focus, input:focus, select:focus {
    box-shadow: 0 0 10px rgba(74,144,226,0.3);
}

/* Sliders */
.stSlider > div > div > div > div {
    background: linear-gradient(90deg, #6ab7ff, #1565c0);
}

/* Κουμπί — ίδιο, αλλά με hover glow */
.stButton > button {
    background-color: #4a90e2;
    color: white;
    border-radius: 10px;
    padding: 0.6em 1.4em;
    border: none;
    font-weight: 500;
    transition: all 0.25s ease-in-out;
}
.stButton > button:hover {
    background-color: #357ab8;
    transform: scale(1.05);
    box-shadow: 0 0 15px rgba(74,144,226,0.4);
}

/* Διαγράμματα */
div[data-testid="stPlotlyChart"] {
    background: transparent !important;
    box-shadow: none !important;
    padding: 0 !important;
    animation: fadeIn 1.5s ease-in-out;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# Αρχικοποίηση δεδομένων
# -----------------------------
DATA_FILE = "emotion_diary.csv"

def load_data():
    try:
        return pd.read_csv(DATA_FILE)
    except FileNotFoundError:
        return pd.DataFrame(columns=[
            "Ημερομηνία", "Συναισθήματα", "Ευγνωμοσύνη",
            "Διάθεση_Πρωί", "Διάθεση_Βράδυ", "Στρες", "Ενέργεια", "Λόγος"
        ])

def save_data(df):
    df.to_csv(DATA_FILE, index=False)

df = load_data()

# -----------------------------
# Tabs
# -----------------------------
tab1, tab2 = st.tabs(["📘 Καταγραφή Ημέρας", "📊 Στατιστικά & Ιστορικό"])

# ==============================
# TAB 1 — ΚΑΤΑΓΡΑΦΗ ΗΜΕΡΑΣ
# ==============================
with tab1:
    st.subheader("Καταγραφή Σημερινών Συναισθημάτων")

    col1, col2 = st.columns(2)

    with col1:
        ημερομηνία = st.date_input("Ημερομηνία", value=date.today())
        διαθέσιμα_συναισθήματα = [
            "Χαρούμενος", "Ήρεμος", "Αγχωμένος", "Κουρασμένος", "Ευγνώμων",
            "Στεναχωρημένος", "Ενθουσιασμένος", "Απογοητευμένος", "Ανακουφισμένος", "Θυμωμένος", "Σοκαρισμένος",
            "Ερωτευμένος", "Προβληματισμένος"
        ]
        συναισθήματα = st.multiselect("Σήμερα ένιωσα...", διαθέσιμα_συναισθήματα)
        ευγνωμοσύνη = st.text_area("Είμαι ευγνώμων για...")

    with col2:
        διάθεση_πρωί = st.slider("Διάθεση το πρωί", 0, 10, 5)
        διάθεση_βράδυ = st.slider("Διάθεση το βράδυ", 0, 10, 5)
        στρες = st.slider("Επίπεδο στρες (%)", 0, 100, 40)
        ενέργεια = st.slider("Ενέργεια (0–5)", 0, 5, 3)

    λόγος = st.text_area("Γιατί νιώθω έτσι σήμερα;")

    if st.button("💾 Αποθήκευση καταγραφής"):
        νέα_γραμμή = pd.DataFrame([{
            "Ημερομηνία": ημερομηνία,
            "Συναισθήματα": ", ".join(συναισθήματα),
            "Ευγνωμοσύνη": ευγνωμοσύνη,
            "Διάθεση_Πρωί": διάθεση_πρωί,
            "Διάθεση_Βράδυ": διάθεση_βράδυ,
            "Στρες": στρες,
            "Ενέργεια": ενέργεια,
            "Λόγος": λόγος
        }])
        df = pd.concat([df, νέα_γραμμή], ignore_index=True)
        save_data(df)
        st.success("✅ Η καταγραφή αποθηκεύτηκε με επιτυχία!")

# ==============================
# TAB 2 — ΣΤΑΤΙΣΤΙΚΑ & ΙΣΤΟΡΙΚΟ
# ==============================
with tab2:
    st.subheader("📅 Ιστορικό & Στατιστικά Συναισθημάτων")

    if df.empty:
        st.info("Δεν υπάρχουν ακόμη καταγραφές.")
    else:
        επιλεγμένη_ημερομηνία = st.date_input(
            "Επίλεξε ημερομηνία για προβολή:", value=date.today(),
            min_value=pd.to_datetime(df["Ημερομηνία"]).min().date(),
            max_value=pd.to_datetime(df["Ημερομηνία"]).max().date()
        )

        επιλεγμένο = df[df["Ημερομηνία"] == str(επιλεγμένη_ημερομηνία)]

        if not επιλεγμένο.empty:
            st.write("### Καταγραφή ημέρας:")
            st.write(επιλεγμένο.iloc[0].to_dict())
        else:
            st.warning("Δεν υπάρχει καταγραφή για αυτήν την ημερομηνία.")

        df["Ημερομηνία"] = pd.to_datetime(df["Ημερομηνία"])
        τρέχων_μήνας = df[df["Ημερομηνία"].dt.month == date.today().month]

        st.markdown("### 📈 Στατιστικά Μήνα")

        όλα_συναισθήματα = []
        for s in τρέχων_μήνας["Συναισθήματα"]:
            όλα_συναισθήματα.extend(s.split(", "))
        συναισθήματα_df = pd.Series(όλα_συναισθήματα).value_counts().reset_index()
        συναισθήματα_df.columns = ["Συναίσθημα", "Συχνότητα"]

        col1, col2 = st.columns(2)
        with col1:
            fig1 = px.pie(
                συναισθήματα_df,
                names="Συναίσθημα",
                values="Συχνότητα",
                title="Κατανομή Συναισθημάτων του Μήνα"
            )
            st.plotly_chart(fig1, use_container_width=True)

        with col2:
            fig2 = px.bar(
                τρέχων_μήνας,
                x="Ημερομηνία",
                y=["Διάθεση_Πρωί", "Διάθεση_Βράδυ"],
                barmode="group",
                title="Εξέλιξη Διάθεσης Πρωί / Βράδυ"
            )
            st.plotly_chart(fig2, use_container_width=True)

        if not συναισθήματα_df.empty:
            κυρίαρχο = συναισθήματα_df.iloc[0]["Συναίσθημα"]
            if κυρίαρχο in ["Χαρούμενος", "Ήρεμος", "Ευγνώμων", "Ανακουφισμένος"]:
                st.success(f"🌞 Ο μήνας σου ήταν κυρίως {κυρίαρχο}! Συνέχισε έτσι ❤️")
            else:
                st.warning(f"🌧️ Παρατήρησες αρκετό {κυρίαρχο}. Δώσε λίγο χρόνο στον εαυτό σου 💙")


