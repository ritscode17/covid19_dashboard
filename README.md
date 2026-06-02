# COVID-19 Global Health Dashboard

Interactive COVID-19 dashboard built with Streamlit and Plotly. The app pulls live data from the public disease.sh API, cleans and enriches it with KPI metrics, and visualizes global trends, geographic distribution, and testing vs fatality insights.

## Highlights
- Live global summary with hourly cached data
- Country-level KPIs including CFR, recovery rate, and tests per million
- Global time-series trends with 7-day rolling averages
- Choropleth map for geographic distribution
- Top-country rankings and testing vs CFR scatter
- Optional SQLite pipeline for offline analysis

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

## Notes
- The dashboard caches API calls for 1 hour to reduce rate-limit risk.
- Data is provided by a public API and may contain reporting delays or corrections.

## License
MIT
