CREATE TABLE countries (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    country TEXT NOT NULL,
    continent TEXT,
    population BIGINT,
    cases BIGINT,
    deaths BIGINT,
    recovered BIGINT,
    active BIGINT,
    cfr DECIMAL(5,2),
    recovery_rate DECIMAL(5,2),
    cases_per_million DECIMAL(10,2),
    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE historical (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    country TEXT,
    date DATE,
    new_cases INTEGER,
    new_deaths INTEGER,
    cases_7d_avg DECIMAL(10,2),
    total_cases BIGINT,
    total_deaths BIGINT
);