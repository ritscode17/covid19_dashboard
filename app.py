import streamlit as st
import pandas as pd
import sys
sys.path.append(".")
from scripts.api_client import safe_fetch, fetch_global_summary, fetch_all_countries, fetch_historical
from scripts.data_cleaner import countries_to_dataframe, historical_to_dataframe
from scripts.feature_engineer import add_kpis, add_rolling_averages, add_growth_rate
from visualizations.charts import (plot_global_trend, plot_choropleth,
                                   plot_top_countries_bar, plot_cfr_scatter)
# 
#  Page configuration 
st.set_page_config(
    page_title="COVID-19 Dashboard",
    page_icon=" ",
    layout="wide",
    initial_sidebar_state="expanded"
)
# 
#  Data loading with caching 
@st.cache_data(ttl=3600)   # Cache for 1 hour — avoids hitting API every refresh
def load_data():
    raw_countries  = safe_fetch(fetch_all_countries)
    raw_global     = safe_fetch(fetch_global_summary)
    raw_historical = safe_fetch(fetch_historical, country="all", days=180)
    if raw_countries is None:
        st.error("Could not load country data. API unavailable.")
        st.stop()
    df_countries = countries_to_dataframe(raw_countries)
    df_countries = add_kpis(df_countries)
    df_hist = historical_to_dataframe(raw_historical)
    df_hist = add_rolling_averages(df_hist)
    df_hist = add_growth_rate(df_hist)
    return df_countries, df_hist, raw_global
df_countries, df_hist, global_summary = load_data()
# 
#  Sidebar filters 
st.sidebar.title("Filters")
continents = ["All"] + sorted(df_countries["continent"].unique().tolist())
selected_continent = st.sidebar.selectbox("Continent", continents)
metric = st.sidebar.selectbox(
    "Map Metric",
    ["cases_per_million", "deaths_per_million", "cfr", "tests_per_million"]
)
if selected_continent != "All":
    df_filtered = df_countries[df_countries["continent"] == selected_continent]
else:
    df_filtered = df_countries.copy()
# 
#  Header 
st.title("COVID-19 Global Health Dashboard")
st.caption(f"Data refreshed hourly | {len(df_countries)} countries tracked")
# 
#  KPI Cards (top row) 
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric(
        label="Total Cases",
        value=f"{global_summary['cases']:,}",
        delta=f"+{global_summary['todayCases']:,} today"
    )
with col2:
    st.metric(
        label="Total Deaths",
        value=f"{global_summary['deaths']:,}",
        delta=f"+{global_summary['todayDeaths']:,} today",
        delta_color="inverse"
    )
with col3:
    st.metric(
        label="Total Recovered",
        value=f"{global_summary['recovered']:,}"
    )
with col4:
    global_cfr = round(global_summary['deaths'] / global_summary['cases'] * 100, 2)
    st.metric(label="Global CFR", value=f"{global_cfr}%")
st.divider()
# 
#  Charts 
col_left, col_right = st.columns([3, 2])
with col_left:
    st.subheader("Global Case Trend")
    st.plotly_chart(plot_global_trend(df_hist), use_container_width=True)
with col_right:
    st.subheader("Top 15 Countries")
    top_metric = st.selectbox("Rank by", ["cases", "deaths", "cfr"], key="top_metric")
    st.plotly_chart(plot_top_countries_bar(df_filtered, metric=top_metric), use_container_width=True)
# 
#  World Map 
st.subheader("Geographic Distribution")
st.plotly_chart(plot_choropleth(df_filtered), use_container_width=True)
# 
#  Testing vs CFR scatter 
st.subheader("Testing Rate vs Fatality Rate")
st.plotly_chart(plot_cfr_scatter(df_filtered), use_container_width=True)
# 
#  Raw data table 
with st.expander("Raw Data Table"):
    st.dataframe(
        df_filtered[["country","continent","cases","deaths","cfr","recovery_rate","cases_per_million"]],
        use_container_width=True
    )
    st.download_button(
        label="Download CSV",
        data=df_filtered.to_csv(index=False),
        file_name="covid_data.csv",
        mime="text/csv"
    )