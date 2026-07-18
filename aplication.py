import streamlit as st
import datetime

# Configuration de la page
st.set_page_config(page_title="Service de l'Eglise", layout="centered")

# --- 1. LISTES PAR DEFAUT (Si aucune modification) ---
if "lis_ansyen" not in st.session_state:
    st.session_state.lis_ansyen = [
        "Ancien Lesly", "Ancien Longor", 
        "Ancien Tilus", "Ancien Guyto", 
        "Ancien Andre", "Ancien Weche"
    ]

if "lis_teknisyen" not in st.session_state:
    st.session_state.lis_teknisyen = [
        "Tech Jonathan", "Tech Guy alexi",
        "Tech Rene H'Ben", "Tech Ritza noel",
        "Tech Guito", "Tech Demostene"
    ]

# --- 2. LOGIQUE DE ROTATION AUTOMATIQUE (Chaque Vendredi) ---
def jwenn_moun_de_sevis(lis_moun):
    jodi_a = datetime.date.today()
    # Date de référence fixe (Vendredi 2 Janvier 2026)
    dat_referans = datetime.date(2026, 1, 2)
    
    # Calculer le nombre de jours écoulés depuis la date de référence
    jou_pase = (jodi_a - dat_referans).days
    # Diviser par 7 pour obtenir le nombre de semaines écoulées
    semen_pase = jou_pase // 7
    
    total_moun = len(lis_moun)
    if total_moun < 2:
        return ["Pas assez de personnes", ""]
        
    # Calculer les paires
    total_pe = total_moun // 2
    index_pe = semen_pase % total_pe
    
    moun1 = lis_moun[index_pe * 2]
    moun2 = lis_moun[index_pe * 2 + 1]
    
    return [moun1, moun2]

# Calculer qui est de service pour la semaine en cours
ansyen_de_sevis = jwenn_moun_de_sevis(st.session_state.lis_ansyen)
teknisyen_de_sevis = jwenn_moun_de_sevis(st.session_state.lis_teknisyen)

# --- 3. CREATION DES 3 ONGLETS (Tabs) ---
st.title("ROULEMENT")
st.markdown("---")

tab1, tab2, tab3 = st.tabs(["Des Anciens", "Des Techniciens", "Espace des Admins"])

# --- ONGLET 1: SERVICE DES ANCIENS (Bleu) ---
with tab1:
    st.header("Anciens de service pour cette semaine :")
    st.info(f"### {ansyen_de_sevis[0]} et {ansyen_de_sevis[1]}")
    st.caption("Note : Le système change les noms automatiquement chaque vendredi matin.")

# --- ONGLET 2: SERVICE DES TECHNICIENS (Bleu) ---
with tab2:
    st.header("Techniciens de service pour cette semaine :")
    st.info(f"### {teknisyen_de_sevis[0]} et {teknisyen_de_sevis[1]}")
    st.caption("Note : Le système change les noms automatiquement chaque vendredi matin.")

# --- ONGLET 3: ESPACE ADMIN ---
with tab3:
    st.subheader("Zone Securisee")
    modpas = st.text_input("Entrez le mot de passe pour modifier les listes :", type="password")
    
    if modpas == "cabougeaphila":
        st.success("Connexion reussie !")
        
        # Modifier la liste des Anciens
        st.write("### Modifier la liste des Anciens")
        nouvo_ansyen = []
        for i, ansyen in enumerate(st.session_state.lis_ansyen):
            non = st.text_input(f"Ancien {i+1} :", value=ansyen, key=f"ansyen_{i}")
            nouvo_ansyen.append(non)
            
        # Modifier la liste des Techniciens
        st.write("### Modifier la liste des Techniciens")
        nouvo_teknisyen = []
        for i, teknisyen in enumerate(st.session_state.lis_teknisyen):
            non = st.text_input(f"Technicien {i+1} :", value=teknisyen, key=f"tech_{i}")
            nouvo_teknisyen.append(non)
            
        # Bouton pour sauvegarder
        if st.button("Sauvegarder les modifications"):
            st.session_state.lis_ansyen = nouvo_ansyen
            st.session_state.lis_teknisyen = nouvo_teknisyen
            st.success("Toutes les modifications ont ete enregistrees avec succes ! Veuillez rafraichir la page.")
    elif modpas != "":
        st.error("Le mot de passe est incorrect !")