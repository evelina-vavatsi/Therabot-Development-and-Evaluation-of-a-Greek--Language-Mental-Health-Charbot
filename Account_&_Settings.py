# pages/Account_&_Settings.py
import os, json
import streamlit as st
from streamlit.components.v1 import html as components_html

# =============================
# 🎨 Global style (ίδιο φόντο/εφέ – safe injection)
# =============================
def inject_global_style():
    css = """
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700&family=Playfair+Display:ital,wght@1,600&display=swap');
    .stApp {
      background-image: url("data:image/svg+xml,%3csvg xmlns='http://www.w3.org/2000/svg' version='1.1' width='1440' height='560' preserveAspectRatio='none' viewBox='0 0 1440 560'%3e%3cg mask='url(%26quot%3b%23SvgjsMask2597%26quot%3b)' fill='none'%3e%3crect width='1440' height='560' fill='url(%26quot%3b%23SvgjsLinearGradient2598%26quot%3b)'/%3e%3c/g%3e%3cdefs%3e%3cmask id='SvgjsMask2597'%3e%3crect width='1440' height='560' fill='white'/%3e%3c/mask%3e%3clinearGradient x1='15.28%25' y1='-39.29%25' x2='84.72%25' y2='139.29%25' id='SvgjsLinearGradient2598'%3e%3cstop stop-color='%230e2a47' offset='0'/%3e%3cstop stop-color='rgba(224%2c255%2c253%2c1)' offset='1'/%3e%3c/linearGradient%3e%3c/defs%3e%3c/svg%3e");
      background-attachment: fixed;
      background-size: cover;
      background-position: center;
      font-family: 'Plus Jakarta Sans', sans-serif;
      color: #2c3e50;
    }
    /* Κρύψε το εικονίδιο-λινκ στα headings (↪) */
    a.anchor-link, h1 a, h2 a, h3 a, h4 a, h5 a, h6 a { display: none !important; }
    h1 {
      font-family: 'Playfair Display', serif;
      font-size: 3.0em;
      color: #1c3d5a;
      letter-spacing: -0.5px;
      text-shadow: 1px 1px 2px #fff;
      animation: fadeInDown 0.8s ease-out;
    }
    .section { background: rgba(255,255,255,0.55); border-radius: 16px; padding: 1.5em; box-shadow: 0px 3px 10px rgba(0,0,0,0.08); }
    @keyframes fadeInDown { from {opacity:0; transform: translateY(-20px);} to {opacity:1; transform: translateY(0);} }
    """
    components_html(f"<style>{css}</style>", height=0, scrolling=False)

inject_global_style()

# =============================
# 💾 Μόνιμη αποθήκευση (JSON) + avatars
# =============================
SETTINGS_DIR = ".therabot_users"
AVATAR_DIR   = os.path.join(SETTINGS_DIR, "avatars")
os.makedirs(AVATAR_DIR, exist_ok=True)

DEFAULT_SETTINGS = {
    "daily_quote": True,     # πάντα ενεργό
    "memory_enabled": False, # διακόπτης μνήμης συνομιλίας
    "profile": {
        "name": "",
        "bio": "",
        "avatar_path": "",   # σχετική διαδρομή μέσα στο .therabot_users
    },
}

def _safe_username(username: str) -> str:
    return "".join(c for c in username if c.isalnum() or c in "-_").strip() or "guest"

def settings_path(username: str) -> str:
    return os.path.join(SETTINGS_DIR, f"{_safe_username(username)}.json")

def load_user_settings(username: str) -> dict:
    path = settings_path(username)
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
            merged = {**DEFAULT_SETTINGS, **data}
            merged["daily_quote"] = True  # κλείδωμα
            merged.setdefault("profile", {}).setdefault("name", "")
            merged["profile"].setdefault("bio", "")
            merged["profile"].setdefault("avatar_path", "")
            return merged
        except Exception:
            pass
    # deep copy
    return json.loads(json.dumps(DEFAULT_SETTINGS))

def save_user_settings(username: str, data: dict) -> None:
    try:
        d = json.loads(json.dumps(data))
        d["daily_quote"] = True
        with open(settings_path(username), "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
    except Exception:
        pass

# =============================
# 🔑 Session init
# =============================
if "user" not in st.session_state:
    st.session_state.user = None
if "settings" not in st.session_state:
    st.session_state.settings = json.loads(json.dumps(DEFAULT_SETTINGS))

# =============================
# UI
# =============================
st.title("⚙️ Account & Settings")

# ---- Account (login)
st.subheader("👤 Account")
if st.session_state.user:
    st.caption(f"Είσαι συνδεδεμένη ως **{st.session_state.user}**")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("Sign out", use_container_width=True):
            st.session_state.user = None
            st.session_state.settings = json.loads(json.dumps(DEFAULT_SETTINGS))
            st.success("Έγινε sign out.")
            st.rerun()
    with c2:
        if st.button("Reload settings", use_container_width=True):
            st.session_state.settings = load_user_settings(st.session_state.user)
            st.info("Ξαναφορτώθηκαν οι ρυθμίσεις.")
else:
    u = st.text_input("Username", placeholder="e.g. evelina")
    if st.button("Sign in", type="primary", use_container_width=True, disabled=not u.strip()):
        st.session_state.user = u.strip()
        st.session_state.settings = load_user_settings(st.session_state.user)
        st.success(f"Καλώς ήρθες, {st.session_state.user}!")
        st.rerun()

st.markdown("---")

# ---- Προφίλ
st.subheader("🪪 Προφίλ")
disabled = st.session_state.user is None
prof = st.session_state.settings["profile"]

# Προεπισκόπηση avatar (αν υπάρχει)
avatar_abs = os.path.join(SETTINGS_DIR, prof["avatar_path"]) if prof.get("avatar_path") else ""
if prof.get("avatar_path") and os.path.exists(avatar_abs):
    st.image(avatar_abs, width=120, caption=prof.get("name") or "Avatar")

with st.form("profile_form", clear_on_submit=False):
    name = st.text_input("Όνομα", value=prof.get("name",""), disabled=disabled, placeholder="π.χ. Εβελίνα")
    bio  = st.text_area("Bio", value=prof.get("bio",""), disabled=disabled, height=120, placeholder="Λίγα λόγια για εσένα...")
    avatar_file = st.file_uploader("Φωτογραφία προφίλ (PNG/JPG)", type=["png","jpg","jpeg"], disabled=disabled)

    submitted = st.form_submit_button("💾 Αποθήκευση προφίλ", disabled=disabled, use_container_width=True)
    if submitted:
        # Αποθήκευση νέου avatar
        avatar_rel = prof.get("avatar_path","")
        if avatar_file is not None:
            ext = os.path.splitext(avatar_file.name)[1].lower() or ".png"
            safe = _safe_username(st.session_state.user)
            avatar_rel = os.path.join("avatars", f"{safe}{ext}")
            with open(os.path.join(SETTINGS_DIR, avatar_rel), "wb") as out:
                out.write(avatar_file.read())

        st.session_state.settings["profile"] = {
            "name": name.strip(),
            "bio": bio.strip(),
            "avatar_path": avatar_rel,
        }
        save_user_settings(st.session_state.user, st.session_state.settings)
        st.success("Το προφίλ αποθηκεύτηκε.")
        st.rerun()

st.markdown("---")

# ---- Ρύθμιση Μνήμης Συνομιλίας
st.subheader("🧠 Μνήμη συνομιλίας")
with st.form("memory_form", clear_on_submit=False):
    mem = st.toggle(
        "Ενεργοποίηση μνήμης",
        value=st.session_state.settings.get("memory_enabled", False),
        help="Όταν είναι ενεργό, το TheraBot θα αποθηκεύει σημαντικά στοιχεία από τις συζητήσεις σου για επόμενες συζητήσεις.",
        disabled=disabled
    )
    ok = st.form_submit_button("💾 Αποθήκευση ρύθμισης μνήμης", disabled=disabled, use_container_width=True)
    if ok:
        st.session_state.settings["memory_enabled"] = bool(mem)
        save_user_settings(st.session_state.user, st.session_state.settings)
        st.success("Η ρύθμιση μνήμης αποθηκεύτηκε.")
        st.rerun()
