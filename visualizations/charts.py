import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
def plot_global_trend(hist_df):
    """Line chart: daily new cases with 7-day rolling average overlay."""
    fig = go.Figure()
    # Raw daily bars (light)
    fig.add_trace(go.Bar(
        x=hist_df["date"], y=hist_df["new_cases"],
        name="Daily Cases", marker_color="lightgray", opacity=0.5
    ))
    # Rolling average line (dark)
    fig.add_trace(go.Scatter(
        x=hist_df["date"], y=hist_df["cases_7d_avg"],
        name="7-Day Average", line=dict(color="black", width=2)
    ))
    fig.update_layout(
        title="Global COVID-19: Daily New Cases",
        xaxis_title="Date", yaxis_title="New Cases",
        hovermode="x unified",
        template="plotly_white",
        legend=dict(orientation="h", yanchor="bottom", y=1.02)
    )
    return fig
def plot_choropleth(df):
    """World map colored by cases per million."""
    fig = px.choropleth(
        df,
        locations="country",
        locationmode="country names",
        color="cases_per_million",
        hover_name="country",
        hover_data={"cases": ":,", "deaths": ":,", "cfr": ":.2f%"},
        color_continuous_scale="Greys",
        title="COVID-19 Cases Per Million Population",
    )
    fig.update_layout(template="plotly_white")
    return fig
def plot_top_countries_bar(df, metric="cases", top_n=15):
    """Horizontal bar chart for top N countries by chosen metric."""
    top = df.nlargest(top_n, metric)[["country", metric]].sort_values(metric)
    fig = px.bar(
        top, x=metric, y="country", orientation="h",
        title=f"Top {top_n} Countries by {metric.replace('_', ' ').title()}",
        color_discrete_sequence=["#222222"],
        text=metric
    )
    fig.update_traces(texttemplate="%{text:,.0f}", textposition="outside")
    fig.update_layout(template="plotly_white", yaxis_title="", xaxis_title=metric)
    return fig
def plot_cfr_scatter(df):
    """Scatter: Tests per million vs CFR — reveals healthcare system quality."""
    fig = px.scatter(
        df, x="tests_per_million", y="cfr",
        size="cases", color="continent",
        hover_name="country",
        title="Testing Rate vs Case Fatality Rate",
        labels={"tests_per_million": "Tests Per Million", "cfr": "CFR (%)"},
        color_discrete_sequence=px.colors.sequential.Greys[2:],
    )
    fig.update_layout(template="plotly_white")
    return fig