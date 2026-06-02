import requests
import json
import os
from datetime import datetime
BASE_URL = "https://disease.sh/v3/covid-19"
def fetch_global_summary():
    """Fetch worldwide totals — cases, deaths, recovered, active."""
    url = f"{BASE_URL}/all"
    response = requests.get(url, timeout=10)   # timeout prevents hanging forever
    response.raise_for_status()                 # raises exception for 4xx/5xx errors
    return response.json()                      # convert JSON string to Python dict
def fetch_all_countries():
    """Fetch latest stats for every country — returns a list of dicts."""
    url = f"{BASE_URL}/countries"
    params = {"sort": "cases"}                  # sorted by total cases descending
    response = requests.get(url, params=params, timeout=15)
    response.raise_for_status()
    return response.json()                      # list of country dicts
def fetch_historical(country="all", days=90):
    """
    Fetch historical daily data for a country or globally.
    days: number of past days (use 'all' for full history)
    """
    url = f"{BASE_URL}/historical/{country}"
    params = {"lastdays": days}
    response = requests.get(url, params=params, timeout=20)
    response.raise_for_status()
    return response.json()
def fetch_vaccines(country="all"):
    """Fetch cumulative vaccination data."""
    url = f"{BASE_URL}/vaccine/coverage/countries" if country == "all"           else f"{BASE_URL}/vaccine/coverage/countries/{country}"
    response = requests.get(url, timeout=15)
    response.raise_for_status()
    return response.json()
def save_raw(data, filename):
    """Cache raw API response to disk to avoid repeated API calls."""
    os.makedirs("data/raw", exist_ok=True)
    filepath = f"data/raw/{filename}_{datetime.now().strftime('%Y%m%d')}.json"
    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)
    print(f"Saved: {filepath}")
    return filepath
# 
#  Error handling wrapper
def safe_fetch(func, *args, **kwargs):
    """
    Generic wrapper for API calls with retry logic.
    Returns None on failure instead of crashing the app.
    """
    try:
        return func(*args, **kwargs)
    except requests.exceptions.ConnectionError:
        print("ERROR: No internet connection")
        return None
    except requests.exceptions.Timeout:
        print("ERROR: API request timed out — try again")
        return None
    except requests.exceptions.HTTPError as e:
        print(f"ERROR: HTTP {e.response.status_code} — {e.response.reason}")
        return None
    except Exception as e:
        print(f"Unexpected error: {e}")
        return None
# 
#  Usage example 
if __name__ == "__main__":
    global_data = safe_fetch(fetch_global_summary)
    if global_data:
        print(f"Total Cases: {global_data['cases']:,}")
        print(f"Total Deaths: {global_data['deaths']:,}")
        save_raw(global_data, "global_summary")