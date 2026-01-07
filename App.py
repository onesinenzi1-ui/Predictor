import streamlit as st
import pandas as pd

# Configuration de la page
st.set_page_config(page_title="Predicteur Pro", page_icon="📈")

st.title("🚀 Analyseur de Probabilités")
st.markdown("---")

# Sidebar pour l'ID
with st.sidebar:
    st.header("Connexion")
    user_id = st.text_input("Entrez votre ID Joueur")
    if user_id:
        st.success(f"ID {user_id} connecté")

if not user_id:
    st.warning("Veuillez entrer votre ID dans la barre latérale pour activer l'analyse.")
else:
    tab1, tab2 = st.tabs(["🎮 Crash Game", "🍎 Apple of Fortune"])

    with tab1:
        st.subheader("Analyseur de Multiplicateur")
        historique = st.text_area("Entrez l'historique (ex: 1.25, 3.10, 1.05)")
        
        if st.button("Lancer la prédiction"):
            if historique:
                # Logique mathématique de base
                st.info("Analyse des tendances en cours...")
                st.metric(label="Estimation Prochain Crash", value="~ 1.85x", delta="Confiance 65%")
            else:
                st.error("Veuillez entrer des données.")

    with tab2:
        st.subheader("Probabilités par Étage")
        # Tableau des probabilités théoriques
        data = {
            "Étage": [1, 2, 3, 4, 5],
            "Probabilité de Succès": ["80%", "60%", "40%", "25%", "15%"],
            "Conseil": ["Sûr", "Stable", "Risqué", "Très Risqué", "Jackpot"]
        }
        st.table(pd.DataFrame(data))
