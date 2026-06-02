import pandas as pd
import numpy as np
def countries_to_dataframe(raw_countries):
    """
    Convert raw API list-of-dicts into a clean Pandas DataFrame.
    Each dict is one country's data.
    """
    df = pd.DataFrame(raw_countries)
    # 
#  1. Select only relevant columns 
    cols_needed = [
        "country", "continent", "population",
        "cases", "todayCases", "deaths", "todayDeaths",
        "recovered", "active", "critical",
        "casesPerOneMillion", "deathsPerOneMillion",
        "tests", "testsPerOneMillion",
        "updated"
    ]
    # Only keep columns that actually exist in the response
    cols_needed = [c for c in cols_needed if c in df.columns]
    df = df[cols_needed].copy()
    # 
#  2. Handle missing values 
    # Numeric columns: fill missing with 0 (no cases reported = 0)
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    df[numeric_cols] = df[numeric_cols].fillna(0)
    # String columns: fill with 'Unknown'
    df["continent"] = df["continent"].fillna("Unknown")
    # 
#  3. Data type corrections 
    df["updated"] = pd.to_datetime(df["updated"], unit="ms")  # ms timestamp to datetime
    df["population"] = df["population"].astype("int64")
    df["cases"] = df["cases"].astype("int64")
    df["deaths"] = df["deaths"].astype("int64")
    # 
#  4. Remove noise 
    # Remove entries without a real country (e.g., "Diamond Princess" cruise ship)
    df = df[df["population"] > 10_000].copy()
    df = df[df["country"] != ""].copy()
    # 
#  5. Rename for readability 
    df.rename(columns={
        "casesPerOneMillion": "cases_per_million",
        "deathsPerOneMillion": "deaths_per_million",
        "testsPerOneMillion": "tests_per_million",
        "todayCases": "new_cases_today",
        "todayDeaths": "new_deaths_today",
    }, inplace=True)
    # 
#  6. Sort 
    df.sort_values("cases", ascending=False, inplace=True)
    df.reset_index(drop=True, inplace=True)
    print(f"Cleaned DataFrame: {df.shape[0]} countries, {df.shape[1]} columns")
    print(f"Missing values remaining: {df.isnull().sum().sum()}")
    return df
def historical_to_dataframe(raw_historical, country_name="Global"):
    """Convert historical time-series API response to a tidy DataFrame."""
    if country_name.lower() == "global" or country_name.lower() == "all":
        timeline = raw_historical.get("cases", {})
        deaths   = raw_historical.get("deaths", {})
    else:
        timeline = raw_historical.get("timeline", {}).get("cases", {})
        deaths   = raw_historical.get("timeline", {}).get("deaths", {})
    # Build tidy DataFrame
    df = pd.DataFrame({
        "date":   pd.to_datetime(list(timeline.keys()), format="%m/%d/%y"),
        "cases":  list(timeline.values()),
        "deaths": list(deaths.values()),
    })
    df.sort_values("date", inplace=True)
    df.reset_index(drop=True, inplace=True)
    # 
#  Derived columns 
    df["new_cases"]  = df["cases"].diff().fillna(0).clip(lower=0)
    df["new_deaths"] = df["deaths"].diff().fillna(0).clip(lower=0)
    df["country"] = country_name
    return df
def validate_dataframe(df, name="DataFrame"):
    """Print a validation report — always run this after cleaning."""
    print(f"\n{'='*50}")
    print(f"VALIDATION REPORT: {name}")
    print(f"Shape: {df.shape}")
    print(f"Dtypes:\n{df.dtypes}")
    print(f"\nMissing values:\n{df.isnull().sum()[df.isnull().sum() > 0]}")
    print(f"\nDuplicates: {df.duplicated().sum()}")
    print(f"{'='*50}\n")
