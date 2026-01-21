import streamlit as st
import pandas as pd

from core.io.excel_store import load_excel
from core.analytics.performance import pivot_prices
from core.strategy.signals import ma_crossover_signals


def show_strategy():
    st.title("Stratégies & Signaux")

    data = load_excel()
    prices = data.get("prices", pd.DataFrame())

    if prices.empty:
        st.warning("Aucune donnée de prix disponible pour générer des signaux.")
        return

    st.subheader("Paramètres de la stratégie")

    col1, col2 = st.columns(2)
    fast = col1.number_input(
        "Moyenne mobile courte (jours)",
        min_value=5, max_value=100, value=20, step=1
    )
    slow = col2.number_input(
        "Moyenne mobile longue (jours)",
        min_value=20, max_value=300, value=50, step=5
    )

    if fast >= slow:
        st.error("La moyenne courte doit être strictement inférieure à la moyenne longue.")
        return

    prices_wide = pivot_prices(prices)

    st.subheader("Génération des signaux")

    if st.button("Générer les signaux"):
        signals = ma_crossover_signals(
            prices_wide=prices_wide,
            fast=fast,
            slow=slow
        )

        if signals.empty:
            st.info("Aucun signal détecté avec ces paramètres.")
        else:
            st.success(f"{len(signals)} signal(s) généré(s)")
            st.dataframe(signals, use_container_width=True)

            st.subheader("Derniers signaux par titre")
            last_signals = (
                signals.sort_values("Date")
                .groupby("Ticker")
                .tail(1)
                .sort_values("Date", ascending=False)
            )
            st.dataframe(last_signals, use_container_width=True)

    st.divider()
    st.info(
        "Stratégie utilisée : croisement de moyennes mobiles.\n\n"
        "• BUY : MA courte > MA longue\n"
        "• SELL : MA courte < MA longue\n\n"
        "Cette stratégie est fournie à titre pédagogique."
    )
