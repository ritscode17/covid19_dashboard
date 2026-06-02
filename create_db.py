import sqlite3

# Connect database
conn = sqlite3.connect("covid.db")

cursor = conn.cursor()

# Create countries table
cursor.execute("""
CREATE TABLE IF NOT EXISTS countries (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    country TEXT NOT NULL,
    continent TEXT,
    population BIGINT,
    cases BIGINT,
    deaths BIGINT,
    recovered BIGINT,
    active BIGINT,
    cfr REAL,
    recovery_rate REAL,
    cases_per_million REAL,
    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# Create historical table
cursor.execute("""
CREATE TABLE IF NOT EXISTS historical (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    country TEXT,
    date DATE,
    new_cases INTEGER,
    new_deaths INTEGER,
    cases_7d_avg REAL,
    total_cases BIGINT,
    total_deaths BIGINT
)
""")

conn.commit()

print("Database and tables created successfully!")

conn.close()