import sqlite3
import pandas as pd

conn = sqlite3.connect("covid.db")

query = "SELECT * FROM countries LIMIT 10"

df = pd.read_sql(query, conn)

print(df)

conn.close()