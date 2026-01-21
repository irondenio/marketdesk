import streamlit as st
import pandas as pd

from core.io.excel_store import load_excel
from core.analytics.performance import pivot_prices, returns, portfolio_nav
from core.analytics.risk import max_drawdown

def show_dashboard():
    st.title("Dashboard")

    data = load_excel()
    prices = data["prices"]
    positions = data["positions"]

    if prices.empty or positions.empty:
        st.warning("Veuillez fournir les onglets prices et positions dans market_data.xlsx")
        return

    prices_w = pivot_prices(prices)
    rets = returns(prices_w)

    # Poids simples (valeur égale) - MVP
    tickers = positions["Ticker"].astype(str).unique()
    cols = [c for c in rets.columns if c in tickers]
    if not cols:
        st.warning("Aucun ticker de positions trouvé dans les prix.")
        return

    w = pd.Series(1/len(cols), index=cols)
    nav = portfolio_nav(rets[cols], w)

    st.metric("NAV (base 1.0)", f"{nav.iloc[-1]:.3f}")
    st.metric("Performance cumulée", f"{(nav.iloc[-1]-1)*100:.2f}%")
    st.metric("Max Drawdown", f"{max_drawdown(nav)*100:.2f}%")

    st.line_chart(nav, height=320)
