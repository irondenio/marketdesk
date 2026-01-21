from __future__ import annotations
import pandas as pd
import numpy as np

def annualized_vol(returns_df: pd.DataFrame, periods: int = 252) -> pd.Series:
    return returns_df.std() * np.sqrt(periods)

def max_drawdown(nav: pd.Series) -> float:
    peak = nav.cummax()
    dd = (nav / peak) - 1
    return float(dd.min())

def sharpe_ratio(port_returns: pd.Series, rf: float = 0.0, periods: int = 252) -> float:
    excess = port_returns - (rf / periods)
    if excess.std() == 0:
        return 0.0
    return float((excess.mean() / excess.std()) * np.sqrt(periods))
