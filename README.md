# COVID-19 Global Health Dashboard

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.x-FF4B4B?logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-5.x-3F4F75?logo=plotly&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-3-003B57?logo=sqlite&logoColor=white)

Streamlit dashboard that pulls live COVID-19 data from the disease.sh API. Shows country-level KPIs (Case Fatality Rate, recovery rate, tests per million), a choropleth map, time-series trends with 7-day rolling averages, and a testing rate vs CFR scatter plot. Built to practice working with a live API, caching, and making something shareable.

API calls are cached for 1 hour to avoid hammering the rate limit on repeated visits.

There's also a SQLite pipeline if you want to save a local snapshot and run queries offline — optional, see below.

## Stack
- Python, Pandas, NumPy
- Streamlit
- Plotly
- SQLite (optional)

## Data
disease.sh COVID-19 API — https://disease.sh/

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
3. Run the app
```
streamlit run app.py
```

## Optional: SQLite pipeline

```
python create_db.py
python load_data.py
python check_db.py
python view_data.py
```

## Notes
- Some countries have inconsistent or delayed reporting — treat country-level comparisons with that in mind.
- Data won't refresh more than once per hour due to the cache.

## Author
Ritinder Kaur · [GitHub](https://github.com/ritscode17)

## License
MIT
