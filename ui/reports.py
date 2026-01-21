import streamlit as st
import pandas as pd
import io

from core.io.excel_store import load_excel


def show_reports():
    st.title("Rapports")

    data = load_excel()

    prices = data.get("prices", pd.DataFrame())
    positions = data.get("positions", pd.DataFrame())
    trades = data.get("trades", pd.DataFrame())

    if prices.empty and positions.empty:
        st.warning("Aucune donnée disponible pour générer un rapport.")
        return

    st.subheader("Aperçu des données")

    if not positions.empty:
        st.markdown("**Positions**")
        st.dataframe(positions, use_container_width=True)

    if not trades.empty:
        st.markdown("**Transactions**")
        st.dataframe(trades, use_container_width=True)

    st.divider()
    st.subheader("Exporter le rapport")

    report_name = st.text_input(
        "Nom du fichier",
        value="marketdesk_report.xlsx"
    )

    if st.button("Générer le rapport Excel"):
        buffer = io.BytesIO()

        with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
            if not positions.empty:
                positions.to_excel(writer, sheet_name="Positions", index=False)
            if not trades.empty:
                trades.to_excel(writer, sheet_name="Transactions", index=False)
            if not prices.empty:
                prices.tail(500).to_excel(
                    writer, sheet_name="Prices_Last_500", index=False
                )

        st.download_button(
            label="📥 Télécharger le rapport Excel",
            data=buffer.getvalue(),
            file_name=report_name,
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
