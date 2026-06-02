import sqlite3
import pandas as pd
from scripts.api_client import fetch_all_countries

# Fetch data
data = fetch_all_countries()

# Convert to DataFrame
df = pd.DataFrame(data)

# Select columns
df = df[[
    "country",
    "continent",
    "population",
    "cases",
    "deaths",
    "recovered",
    "active",
    "casesPerOneMillion"
]]

# Rename column
df.rename(columns={
    "casesPerOneMillion": "cases_per_million"
}, inplace=True)

# Add calculated columns
df["cfr"] = (df["deaths"] / df["cases"]) * 100
df["recovery_rate"] = (df["recovered"] / df["cases"]) * 100

# Connect SQLite database
conn = sqlite3.connect("covid.db")

# Insert data into table
df.to_sql("countries", conn, if_exists="replace", index=False)

conn.close()

print("Data inserted successfully!")