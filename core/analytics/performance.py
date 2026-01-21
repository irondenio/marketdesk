from __future__ import annotations
import pandas as pd
import numpy as np

def pivot_prices(prices: pd.DataFrame) -> pd.DataFrame:
    df = prices.copy()
    df["Date"] = pd.to_datetime(df["Date"])
    df = df.sort_values(["Date", "Ticker"])
    wide = df.pivot(index="Date", columns="Ticker", values="Close").sort_index()
    return wide

def returns(prices_wide: pd.DataFrame) -> pd.DataFrame:
    return prices_wide.pct_change().dropna(how="all")

def cumulative_return(returns_df: pd.DataFrame) -> pd.Series:
    return (1 + returns_df).prod() - 1

def portfolio_nav(returns_df: pd.DataFrame, weights: pd.Series) -> pd.Series:
    weights = weights.reindex(returns_df.columns).fillna(0.0)
    port_ret = (returns_df * weights).sum(axis=1)
    nav = (1 + port_ret).cumprod()
    return nav
