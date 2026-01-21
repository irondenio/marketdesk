import streamlit as st
import os

from core.io.excel_store import (
    DEFAULT_PATH,
    get_active_source_path,
    validate_market_file,
    save_uploaded_file
)

def show_settings():
    st.title("Paramètres")

    st.subheader("Source de données")

    default_exists = os.path.exists(DEFAULT_PATH)
    active_path = get_active_source_path()

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**Fichier par défaut (fourni)**")
        st.code(DEFAULT_PATH)
        st.write("Statut :", "✅ Présent" if default_exists else "❌ Introuvable")

    with col2:
        st.markdown("**Source active (utilisée par l'app)**")
        st.code(active_path)
        if active_path == DEFAULT_PATH:
            st.success("Actuellement : fichier par défaut")
        else:
            st.info("Actuellement : fichier utilisateur (session)")

    st.divider()

    st.subheader("1) Revenir au fichier par défaut")
    st.caption("Utilise le fichier fourni comme source active.")
    if st.button("Utiliser le fichier par défaut"):
        st.session_state.pop("market_source_path", None)
        st.success("Source active = fichier par défaut.")

    st.divider()

    st.subheader("2) Charger votre propre fichier Excel")
    st.caption("Le fichier doit contenir au minimum les onglets prices et positions.")

    uploaded = st.file_uploader("Importer un fichier .xlsx", type=["xlsx"])

    if uploaded is not None:
        file_bytes = uploaded.getbuffer().tobytes()

        # Sauvegarde sans écraser le défaut
        saved_path = save_uploaded_file(file_bytes, filename_hint=uploaded.name)

        ok, issues = validate_market_file(saved_path)

        if ok:
            st.success("Fichier validé.")
            st.code(saved_path)

            c1, c2 = st.columns(2)

            with c1:
                if st.button("Utiliser ce fichier (session uniquement)"):
                    st.session_state["market_source_path"] = saved_path
                    st.success("Source active = fichier utilisateur (session).")

            with c2:
                st.warning("Option avancée : remplace le fichier par défaut fourni.")
                if st.button("Définir comme nouveau fichier par défaut"):
                    os.makedirs(os.path.dirname(DEFAULT_PATH), exist_ok=True)
                    with open(DEFAULT_PATH, "wb") as f:
                        f.write(file_bytes)
                    st.session_state.pop("market_source_path", None)
                    st.success("Le fichier par défaut a été remplacé. Source active = défaut.")
        else:
            st.error("Fichier invalide. Points à corriger :")
            for i in issues:
                st.write(f"- {i}")
