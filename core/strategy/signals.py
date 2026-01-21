from __future__ import annotations
import pandas as pd

def ma_crossover_signals(prices_wide: pd.DataFrame, fast: int = 20, slow: int = 50) -> pd.DataFrame:
    fast_ma = prices_wide.rolling(fast).mean()
    slow_ma = prices_wide.rolling(slow).mean()

    # Signal: 1 si fast > slow, 0 sinon
    signal = (fast_ma > slow_ma).astype(int)

    # Détection des changements (entrée/sortie)
    changes = signal.diff()
    out = []
    for ticker in prices_wide.columns:
        s = changes[ticker].dropna()
        for dt, v in s.items():
            if v == 1:
                out.append({"Date": dt, "Ticker": ticker, "Signal": "BUY", "Reason": f"MA{fast} > MA{slow}"})
            elif v == -1:
                out.append({"Date": dt, "Ticker": ticker, "Signal": "SELL", "Reason": f"MA{fast} < MA{slow}"})
    return pd.DataFrame(out).sort_values("Date")
