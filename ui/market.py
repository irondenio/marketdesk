import streamlit as st
import pandas as pd

from core.io.excel_store import load_excel
from core.analytics.performance import pivot_prices


def show_market():
    st.title("Marché")

    data = load_excel()
    prices = data.get("prices", pd.DataFrame())

    if prices.empty:
        st.warning("Aucune donnée de prix disponible dans l’onglet prices.")
        return

    # Sélection du ticker
    tickers = sorted(prices["Ticker"].unique())
    selected = st.selectbox("Sélectionner un titre", tickers)

    df = prices[prices["Ticker"] == selected].copy()
    df["Date"] = pd.to_datetime(df["Date"])
    df = df.sort_values("Date")

    col1, col2, col3 = st.columns(3)
    col1.metric("Dernier cours", f"{df['Close'].iloc[-1]:,.2f}")
    col2.metric("Variation jour", f"{df['Close'].pct_change().iloc[-1]*100:.2f}%")
    col3.metric("Volume", f"{int(df['Volume'].iloc[-1]):,}")

    st.subheader("Historique des prix")
    st.line_chart(df.set_index("Date")["Close"])

    st.subheader("Données brutes")
    st.dataframe(df.tail(20), use_container_width=True)
