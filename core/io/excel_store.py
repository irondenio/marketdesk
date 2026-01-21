from __future__ import annotations
import os
import pandas as pd
import streamlit as st

# FICHIER FOURNI = PAR DÉFAUT
DEFAULT_PATH = os.path.join("data", "sources", "market_data.xlsx")

# Dossier où on stocke les uploads sans écraser le défaut
UPLOAD_DIR = os.path.join("data", "sources", "uploads")

SHEETS = ["prices", "positions", "trades", "watchlist", "meta"]

def get_active_source_path() -> str:
    """
    Priorité :
    1) Source choisie par l'utilisateur pour la session (st.session_state)
    2) Fichier par défaut fourni (DEFAULT_PATH)
    """
    p = st.session_state.get("market_source_path")
    return p if p else DEFAULT_PATH

def load_excel(path: str | None = None) -> dict[str, pd.DataFrame]:
    """
    Charge un Excel. Si path=None, charge la source active (session) sinon le défaut.
    """
    path = path or get_active_source_path()

    if not os.path.exists(path):
        raise FileNotFoundError(f"Fichier introuvable: {path}")

    xls = pd.ExcelFile(path)
    out: dict[str, pd.DataFrame] = {}
    for s in SHEETS:
        out[s] = pd.read_excel(xls, sheet_name=s) if s in xls.sheet_names else pd.DataFrame()
    return out

def validate_market_file(path: str) -> tuple[bool, list[str]]:
    """
    Validation minimale : onglets + colonnes essentielles.
    """
    issues: list[str] = []
    try:
        xls = pd.ExcelFile(path)
    except Exception as e:
        return False, [f"Impossible de lire le fichier Excel: {e}"]

    if "prices" not in xls.sheet_names:
        issues.append("Onglet manquant: prices (obligatoire)")
    if "positions" not in xls.sheet_names:
        issues.append("Onglet manquant: positions (obligatoire)")

    if "prices" in xls.sheet_names:
        dfp = pd.read_excel(xls, sheet_name="prices", nrows=50)
        required = {"Date", "Ticker", "Close"}
        missing = required - set(map(str, dfp.columns))
        if missing:
            issues.append(f"Onglet prices: colonnes manquantes {sorted(missing)}")

    if "positions" in xls.sheet_names:
        dfh = pd.read_excel(xls, sheet_name="positions", nrows=50)
        required = {"Ticker", "Quantity", "AvgCost"}
        missing = required - set(map(str, dfh.columns))
        if missing:
            issues.append(f"Onglet positions: colonnes manquantes {sorted(missing)}")

    return (len(issues) == 0), issues

def save_uploaded_file(file_bytes: bytes, filename_hint: str = "market_data.xlsx") -> str:
    """
    Sauvegarde l'upload dans data/sources/uploads/ sans toucher au fichier par défaut.
    Retourne le chemin du fichier sauvegardé.
    """
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    safe_name = filename_hint.replace("/", "_").replace("\\", "_").replace("..", "_")
    base, ext = os.path.splitext(safe_name)
    ext = ext if ext.lower() == ".xlsx" else ".xlsx"

    # nom unique
    i = 1
    out_path = os.path.join(UPLOAD_DIR, f"{base}{ext}")
    while os.path.exists(out_path):
        i += 1
        out_path = os.path.join(UPLOAD_DIR, f"{base}_{i}{ext}")

    with open(out_path, "wb") as f:
        f.write(file_bytes)

    return out_path
