import streamlit as st

from ui.dashboard import show_dashboard
from ui.market import show_market
from ui.portfolio import show_portfolio
from ui.strategy import show_strategy
from ui.reports import show_reports
from ui.settings import show_settings

st.image("assets/copyrights.png", caption="© 2026 ", width=100)

st.set_page_config(page_title="MarketDesk Pro", layout="wide")

PAGES = {
    "Dashboard": show_dashboard,
    "Marché": show_market,
    "Portefeuille": show_portfolio,
    "Stratégies & Signaux": show_strategy,
    "Rapports": show_reports,
    "Paramètres": show_settings,
}

st.title("MarketDesk Pro")

st.sidebar.title("MarketDesk Pro")

st.subheader("Auteur: Anthony DJOUMBISSI")

st.sidebar.markdown(
    """
    Application de gestion et d'analyse de portefeuille.
    Sélectionnez une section ci-dessous :
    """
)
page = st.sidebar.radio("Navigation", list(PAGES.keys()))
PAGES[page]()

st.image("assets/porte drapeau SEAHORSE.png", caption="© 2026 ", width=100)