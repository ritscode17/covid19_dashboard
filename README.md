# COVID-19 Global Health Dashboard

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.x-FF4B4B?logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-5.x-3F4F75?logo=plotly&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-3-003B57?logo=sqlite&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.x-150458?logo=pandas&logoColor=white)

An interactive COVID-19 global dashboard built with Streamlit and Plotly. The app pulls live data from the public disease.sh API, computes country-level KPI metrics, and visualises global trends, geographic distribution, and testing vs fatality insights — all in a single-page app.

---

## Portfolio Summary

- Built a live-data pipeline from the disease.sh API with hourly caching to avoid rate-limit issues.
- Computed country-level KPIs including Case Fatality Rate (CFR), recovery rate, and tests per million.
- Designed an interactive choropleth map and top-country ranking charts using Plotly.
- Added an optional SQLite pipeline for offline analysis and SQL-based querying.
- Delivered a fully reproducible Streamlit app with modular scripts for API, cleaning, and feature engineering.

---

## Business Questions

1. Which countries have the highest and lowest Case Fatality Rates globally?
2. How do testing rates per million correlate with fatality outcomes?
3. Where is COVID-19 most actively spreading (confirmed cases, deaths, recoveries)?
4. What do global time-series trends look like — are cases rising or falling?
5. Which regions account for the largest share of total global cases?

---

## Key Features

| Feature | Description |
| --- | --- |
| Live data | Pulled from disease.sh API with 1-hour cache |
| Country KPIs | CFR, recovery rate, tests per million |
| Time-series trends | 7-day rolling averages for confirmed, deaths, recovered |
| Choropleth map | Global distribution of cases by country |
| Top-country rankings | Filterable leaderboards for key metrics |
| Testing vs CFR | Scatter plot exploring testing intensity and fatality rate |
| SQLite pipeline | Optional offline storage for SQL-based analysis |

---

## Tech Stack

- Python, Pandas, NumPy
- Streamlit for the web app
- Plotly for interactive charts
- SQLite for local storage

## Data Source

- disease.sh COVID-19 API (https://disease.sh/)

## Project Structure

```
.
|-- app.py
|-- create_db.py
|-- load_data.py
|-- check_db.py
|-- view_data.py
|-- queries.sql
|-- requirements.txt
|-- notebooks/
|-- scripts/
|   |-- api_client.py
|   |-- data_cleaner.py
|   |-- feature_engineer.py
|-- visualizations/
|   |-- charts.py
```

## Setup

1. Create and activate a virtual environment
2. Install dependencies
```
pip install -r requirements.txt
```
3. Run the Streamlit app
```
streamlit run app.py
```

## Optional: Build Local SQLite Database

```
python create_db.py
python load_data.py
python check_db.py
python view_data.py
```

## Limitations

- Data is sourced from a public API and may contain reporting delays or inconsistencies across countries.
- Testing data coverage varies significantly by country and time period.
- The dashboard caches API calls for 1 hour to reduce rate-limit risk; data will not refresh more frequently than that.

## Author

**Ritinder Kaur** · [GitHub](https://github.com/ritscode17)

## License

MIT
