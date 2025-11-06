import streamlit as st
import base64

# ----------- ΡΥΘΜΙΣΕΙΣ ΣΕΛΙΔΑΣ -----------
st.set_page_config(page_title="Σχετικά με το TheraBot", page_icon="💫", layout="wide")

# ----------- BACKGROUND ΕΙΚΟΝΑ ΜΕ ΣΚΟΥΡΟ OVERLAY -----------
def set_bg(image_path):
    with open(image_path, "rb") as file:
        encoded = base64.b64encode(file.read()).decode()
    css = f"""
    <style>
    [data-testid="stAppViewContainer"] {{
        background-image: linear-gradient(rgba(20,20,20,0.65), rgba(20,20,20,0.65)),
                          url("data:image/jpg;base64,{encoded}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
        color: #f3f3f3;
        font-family: 'Poppins', sans-serif;
        animation: fadeIn 1.2s ease-in-out;
    }}

    @keyframes fadeIn {{
        from {{ opacity: 0; transform: translateY(20px); }}
        to {{ opacity: 1; transform: translateY(0); }}
    }}

    h1, h2, h3, p {{
        animation: fadeUp 1s ease-out forwards;
        opacity: 0;
    }}
    h1 {{ animation-delay: 0.1s; }}
    h3 {{ animation-delay: 0.3s; }}
    p  {{ animation-delay: 0.5s; }}

    @keyframes fadeUp {{
        0% {{ opacity: 0; transform: translateY(30px); }}
        100% {{ opacity: 1; transform: translateY(0); }}
    }}

    [data-testid="stSidebar"] {{
        background-color: rgba(255, 255, 255, 0.7);
    }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

set_bg("static/ai.jpg")

# ----------- ΚΕΝΤΡΙΚΗ ΕΝΟΤΗΤΑ -----------
st.markdown(
    """
    <div style='text-align:center; margin-top:40px;'>
        <h1 style='color:#f7f7f7;'>💫 Σχετικά με το TheraBot</h1>
        <h3 style='font-style:italic; color:#ddd;'>«Γιατί ακόμη και μια μικρή συζήτηση μπορεί να κάνει μεγάλη διαφορά.»</h3>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown("<hr style='margin-top:30px; border-color:#888;'>", unsafe_allow_html=True)

# ----------- ΠΕΡΙΕΧΟΜΕΝΟ ΜΕ ΔΙΑΦΑΝΗ ΚΑΡΤΑ -----------
st.markdown(
    """
    <div style='max-width:850px; margin:auto; text-align:justify; font-size:17px; line-height:1.7;
                background-color:rgba(0,0,0,0.45); padding:30px; border-radius:25px;
                box-shadow:0 4px 25px rgba(0,0,0,0.4); animation: fadeIn 1.3s ease-in-out; color:#f5f5f5;'>
                
    Το TheraBot γεννήθηκε από την ανάγκη για έναν πιο ανθρώπινο και προσιτό τρόπο ψηφιακής υποστήριξης.
    Σε μια εποχή όπου η τεχνολογία εξελίσσεται ταχύτερα από τα συναισθήματα, στόχος του είναι να προσφέρει έναν χώρο διαλόγου και αυτογνωσίας,
    όπου ο χρήστης μπορεί να εκφραστεί ελεύθερα και να νιώσει ότι ακούγεται.

    Συνδυάζοντας τις αρχές της Γνωσιακής Συμπεριφορικής Θεραπείας (CBT) με τις δυνατότητες της Τεχνητής Νοημοσύνης (AI)
    και της Επεξεργασίας Φυσικής Γλώσσας (NLP), το TheraBot λειτουργεί σαν ένας ψηφιακός συνοδοιπόρος
    που βοηθά τον χρήστη να αναγνωρίσει τις σκέψεις και τα συναισθήματά του, να εντοπίσει γνωστικές στρεβλώσεις
    και να εξασκηθεί σε πιο ισορροπημένες μορφές σκέψης.

    Το TheraBot έχει σχεδιαστεί για να ακούει με ενσυναίσθηση, να κατανοεί συναισθηματικά μοτίβα
    και να απαντά με φροντίδα και συνέπεια. Μέσα από φυσικό διάλογο, ενθαρρύνει την αυτοπαρατήρηση,
    τη συναισθηματική επίγνωση και την ενδυνάμωση, βοηθώντας τον χρήστη να χτίζει σταδιακά ψυχική ανθεκτικότητα και θετική σκέψη.

    Δεν αντικαθιστά την ψυχοθεραπεία· λειτουργεί ως εργαλείο αναστοχασμού και προσωπικής ανάπτυξης,
    προσφέροντας έναν ασφαλή, ήρεμο χώρο για συζήτηση και αυτογνωσία.

    Το όραμά του είναι απλό: να αποδείξει ότι η τεχνολογία, όταν χρησιμοποιείται με σεβασμό και ευαισθησία,
    μπορεί να γίνει γέφυρα — όχι εμπόδιο — ανάμεσα στον άνθρωπο και την εσωτερική του ισορροπία.

    <br><br>
    <div style='text-align:center; font-style:italic; color:#f0f0f0; font-size:18px;'>
    🌿 Μερικές φορές, το να μιλήσεις είναι το πρώτο βήμα για να αρχίσεις να νιώθεις ξανά καλά. 🌿
    </div>
    </div>
    """,
    unsafe_allow_html=True
)

