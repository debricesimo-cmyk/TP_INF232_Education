import streamlit as st
import pandas as pd
import os

# --- CONFIGURATION & STYLE ---
st.set_page_config(page_title="EduData - Collecte Scolaire", layout="wide")

# Fichier pour stocker les données
DATA_FILE = "stats_ecoles.csv"

# Initialisation du fichier CSV s'il n'existe pas
if not os.path.exists(DATA_FILE):
    df_init = pd.DataFrame(columns=["Ecole", "Region", "Nb_Eleves", "Nb_Tables_Bancs", "Acces_Eau"])
    df_init.to_csv(DATA_FILE, index=False)

# --- LOGIQUE DE L'APPLICATION ---
st.title(" Système de Collecte des Besoins Scolaires")
st.markdown("---")

# Création de deux onglets : un pour la saisie, un pour l'analyse
tab_collecte, tab_analyse = st.tabs(["📝 Formulaire de Collecte", "📊 Tableau de Bord Analytique"])

with tab_collecte:
    st.subheader("Enregistrement d'un établissement")
    
    with st.form("form_ecole", clear_on_submit=True):
        col1, col2 = st.columns(2)
        with col1:
            nom_ecole = st.text_input("Nom de l'école")
            region = st.selectbox("Région", ["Centre", "Littoral", "Ouest", "Nord", "Sud", "Est"])
        with col2:
            nb_eleves = st.number_input("Nombre d'élèves", min_value=0, step=1)
            nb_tables = st.number_input("Nombre de tables-bancs disponibles", min_value=0, step=1)
        
        acces_eau = st.radio("Accès à l'eau potable ?", ["Oui", "Non"])
        
        btn_valider = st.form_submit_button("Enregistrer les données")

    # Validation et Sauvegarde (Robustesse)
    if btn_valider:
        if nom_ecole == "":
            st.error("Erreur : Le nom de l'école ne peut pas être vide.")
        else:
            nouvelle_entree = pd.DataFrame([[nom_ecole, region, nb_eleves, nb_tables, acces_eau]], 
                                            columns=["Ecole", "Region", "Nb_Eleves", "Nb_Tables_Bancs", "Acces_Eau"])
            nouvelle_entree.to_csv(DATA_FILE, mode='a', header=False, index=False)
            st.success(f"Données de l'école '{nom_ecole}' enregistrées avec succès !")

with tab_analyse:
    st.subheader("Analyse Descriptive des données collectées")
    
    df = pd.read_csv(DATA_FILE)
    
    if not df.empty:
        # Indicateurs Clés (Efficacité)
        c1, c2, c3 = st.columns(3)
        c1.metric("Total Écoles", len(df))
        c2.metric("Total Élèves", df["Nb_Eleves"].sum())
        # Calcul du ratio moyen tables/élèves
        ratio = (df["Nb_Tables_Bancs"].sum() / df["Nb_Eleves"].sum()) if df["Nb_Eleves"].sum() > 0 else 0
        c3.metric("Ratio Tables/Élève", f"{ratio:.2f}")

        st.markdown("---")
        
        # Graphique de répartition
        st.bar_chart(df.groupby("Region")["Nb_Eleves"].sum())
        
        # Affichage du tableau complet
        st.dataframe(df, use_container_width=True)
    else:
        st.warning("Aucune donnée disponible pour le moment.")

