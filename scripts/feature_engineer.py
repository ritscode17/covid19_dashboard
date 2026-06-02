import pandas as pd
import numpy as np
def add_kpis(df):
    """
    Add business KPIs derived from raw columns.
    CFR = Case Fatality Rate = deaths / cases * 100
    Recovery Rate = recovered / cases * 100
    """
    # Avoid division by zero with np.where
    df["cfr"] = np.where(
        df["cases"] > 0,
        (df["deaths"] / df["cases"] * 100).round(2),
        0
    )
    df["recovery_rate"] = np.where(
        df["cases"] > 0,
        (df["recovered"] / df["cases"] * 100).round(2),
        0
    )
    df["test_positivity"] = np.where(
        df["tests"] > 0,
        (df["cases"] / df["tests"] * 100).round(2),
        np.nan
    )
    return df
def add_rolling_averages(df, window=7):
    """
    Add 7-day rolling averages to smooth out weekend reporting dips.
    Rolling average = average of the last N days.
    Why? Daily case counts fluctuate wildly due to reporting delays.
    A 7-day average shows the true underlying trend.
    """
    df = df.sort_values("date").copy()
    df["cases_7d_avg"]  = df["new_cases"].rolling(window=window, min_periods=1).mean().round(0)
    df["deaths_7d_avg"] = df["new_deaths"].rolling(window=window, min_periods=1).mean().round(2)
    return df
def add_growth_rate(df):
    """
    Week-over-week growth rate = (this_week - last_week) / last_week * 100
    Positive = growing faster. Negative = slowing down.
    """
    df["wow_growth"] = df["cases_7d_avg"].pct_change(periods=7) * 100
    df["wow_growth"] = df["wow_growth"].round(1)
    return df
def continent_summary(df):
    """Aggregate country-level data to continent level."""
    continent_df = df.groupby("continent").agg(
        total_cases   = ("cases",  "sum"),
        total_deaths  = ("deaths", "sum"),
        total_pop     = ("population", "sum"),
        country_count = ("country", "count"),
    ).reset_index()
    continent_df["cfr"] = (continent_df["total_deaths"] / continent_df["total_cases"] * 100).round(2)
    continent_df["cases_per_million"] = (continent_df["total_cases"] / continent_df["total_pop"] * 1_000_000).round(0)
    return continent_df.sort_values("total_cases", ascending=False)