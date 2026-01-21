import streamlit as st
import pandas as pd

from core.io.excel_store import load_excel


def show_portfolio():
    st.title("Portefeuille")

    data = load_excel()
    positions = data.get("positions", pd.DataFrame())
    trades = data.get("trades", pd.DataFrame())
    prices = data.get("prices", pd.DataFrame())

    if positions.empty:
        st.warning("Aucune position trouvée dans l’onglet positions.")
        return

    st.subheader("Positions actuelles")
    st.dataframe(positions, use_container_width=True)

    # Valorisation simple
    if not prices.empty:
        last_prices = (
            prices.sort_values("Date")
            .groupby("Ticker")
            .tail(1)[["Ticker", "Close"]]
            .set_index("Ticker")
        )

        pf = positions.copy()
        pf = pf[pf["Ticker"] != "CASH"]

        pf["LastPrice"] = pf["Ticker"].map(last_prices["Close"])
        pf["MarketValue"] = pf["Quantity"] * pf["LastPrice"]
        pf["CostValue"] = pf["Quantity"] * pf["AvgCost"]
        pf["PnL"] = pf["MarketValue"] - pf["CostValue"]
        pf["PnL_%"] = pf["PnL"] / pf["CostValue"] * 100

        st.subheader("Valorisation & P&L")
        st.dataframe(
            pf[[
                "Ticker", "Quantity", "AvgCost",
                "LastPrice", "MarketValue",
                "PnL", "PnL_%"
            ]].round(2),
            use_container_width=True
        )

        total_mv = pf["MarketValue"].sum()
        total_cost = pf["CostValue"].sum()
        total_pnl = pf["PnL"].sum()

        col1, col2, col3 = st.columns(3)
        col1.metric("Valeur portefeuille", f"{total_mv:,.2f}")
        col2.metric("Coût total", f"{total_cost:,.2f}")
        col3.metric("P&L total", f"{total_pnl:,.2f}")

    if not trades.empty:
        st.subheader("Historique des transactions")
        trades["Date"] = pd.to_datetime(trades["Date"])
        st.dataframe(
            trades.sort_values("Date", ascending=False),
            use_container_width=True
        )
