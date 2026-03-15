# dashboard/app.py

"""
Streamlit dashboard for the Weather ETL project.

This version reads data directly from PostgreSQL instead of CSV files.

Pipeline architecture:
Open-Meteo API → Airflow ETL → PostgreSQL → Streamlit dashboard
"""

import os
import pandas as pd
import streamlit as st
import plotly.express as px
from sqlalchemy import create_engine
from dotenv import load_dotenv


# ---------------------------------------------------
# Load environment variables
# These come from your .env file
# ---------------------------------------------------
load_dotenv()

DB_USER = os.getenv("POSTGRES_USER")
DB_PASSWORD = os.getenv("POSTGRES_PASSWORD")
DB_HOST = os.getenv("POSTGRES_HOST", "postgres")  # docker hostname
DB_PORT = os.getenv("POSTGRES_PORT", "5432")
DB_NAME = os.getenv("POSTGRES_DB")


# ---------------------------------------------------
# Build PostgreSQL connection
# SQLAlchemy is used as the database interface
# ---------------------------------------------------
def get_engine():
    """
    Create a SQLAlchemy engine for PostgreSQL connection.
    """
    connection_string = (
        f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )

    engine = create_engine(connection_string)

    return engine


# ---------------------------------------------------
# Load data from database
# Streamlit caching prevents re-querying every refresh
# ---------------------------------------------------
@st.cache_data
def load_data():
    """
    Query PostgreSQL tables and return DataFrames.
    """

    engine = get_engine()

    hourly_query = """
        SELECT *
        FROM hourly_weather
    """

    daily_query = """
        SELECT *
        FROM daily_weather_summary
    """

    hourly_df = pd.read_sql(hourly_query, engine)
    daily_df = pd.read_sql(daily_query, engine)

    # convert date columns
    hourly_df["timestamp"] = pd.to_datetime(hourly_df["timestamp"])
    daily_df["date"] = pd.to_datetime(daily_df["date"])

    return hourly_df, daily_df


# ---------------------------------------------------
# Streamlit page settings
# ---------------------------------------------------
st.set_page_config(
    page_title="Europe Weather Dashboard",
    page_icon="🌦️",
    layout="wide"
)

st.title("🌦️ Europe Capitals Weather Dashboard")

st.write(
    "Weather analytics dashboard powered by "
    "Airflow ETL pipelines and PostgreSQL."
)


# ---------------------------------------------------
# Load the weather tables
# ---------------------------------------------------
try:
    hourly_df, daily_df = load_data()
except Exception as e:
    st.error("Could not connect to PostgreSQL database.")
    st.error(e)
    st.stop()


# ---------------------------------------------------
# Sidebar filters
# ---------------------------------------------------
st.sidebar.header("Filters")

cities = sorted(daily_df["city"].dropna().unique())

selected_cities = st.sidebar.multiselect(
    "Select Cities",
    options=cities,
    default=cities
)

min_date = daily_df["date"].min().date()
max_date = daily_df["date"].max().date()

date_range = st.sidebar.date_input(
    "Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if isinstance(date_range, tuple):
    start_date, end_date = date_range
else:
    start_date = min_date
    end_date = max_date


# ---------------------------------------------------
# Apply filters
# ---------------------------------------------------
filtered_daily = daily_df[
    (daily_df["city"].isin(selected_cities)) &
    (daily_df["date"].dt.date >= start_date) &
    (daily_df["date"].dt.date <= end_date)
]

filtered_hourly = hourly_df[
    (hourly_df["city"].isin(selected_cities)) &
    (hourly_df["timestamp"].dt.date >= start_date) &
    (hourly_df["timestamp"].dt.date <= end_date)
]


if filtered_daily.empty:
    st.warning("No data for selected filters.")
    st.stop()


# ---------------------------------------------------
# KPI metrics
# ---------------------------------------------------
latest_day = filtered_daily["date"].max()
latest_data = filtered_daily[filtered_daily["date"] == latest_day]

avg_temp = round(latest_data["avg_temp"].mean(), 2)
total_rain = round(latest_data["total_precipitation"].sum(), 2)

hottest_city = latest_data.sort_values(
    "max_temp", ascending=False
).iloc[0]["city"]

windiest_city = latest_data.sort_values(
    "avg_wind_speed", ascending=False
).iloc[0]["city"]


col1, col2, col3, col4 = st.columns(4)

col1.metric("Average Temperature", f"{avg_temp} °C")
col2.metric("Total Rainfall", f"{total_rain} mm")
col3.metric("Hottest City", hottest_city)
col4.metric("Windiest City", windiest_city)


# ---------------------------------------------------
# Daily temperature trend
# ---------------------------------------------------
st.subheader("Daily Average Temperature")

fig_temp = px.line(
    filtered_daily,
    x="date",
    y="avg_temp",
    color="city",
    markers=True
)

st.plotly_chart(fig_temp, use_container_width=True)


# ---------------------------------------------------
# Daily precipitation
# ---------------------------------------------------
st.subheader("Daily Precipitation")

fig_rain = px.bar(
    filtered_daily,
    x="date",
    y="total_precipitation",
    color="city",
    barmode="group"
)

st.plotly_chart(fig_rain, use_container_width=True)


# ---------------------------------------------------
# Hourly temperature trend
# ---------------------------------------------------
st.subheader("Hourly Temperature Trend")

fig_hourly_temp = px.line(
    filtered_hourly,
    x="timestamp",
    y="temperature_2m",
    color="city"
)

st.plotly_chart(fig_hourly_temp, use_container_width=True)


# ---------------------------------------------------
# Humidity trend
# ---------------------------------------------------
st.subheader("Hourly Humidity")

fig_humidity = px.line(
    filtered_hourly,
    x="timestamp",
    y="relative_humidity_2m",
    color="city"
)

st.plotly_chart(fig_humidity, use_container_width=True)


# ---------------------------------------------------
# Wind comparison
# ---------------------------------------------------
st.subheader("Average Wind Speed by City")

wind_df = (
    filtered_daily
    .groupby("city", as_index=False)["avg_wind_speed"]
    .mean()
    .sort_values("avg_wind_speed", ascending=False)
)

fig_wind = px.bar(
    wind_df,
    x="city",
    y="avg_wind_speed"
)

st.plotly_chart(fig_wind, use_container_width=True)


# ---------------------------------------------------
# Data tables (for inspection)
# ---------------------------------------------------
st.subheader("Daily Weather Table")

st.dataframe(
    filtered_daily.sort_values(
        ["date", "city"],
        ascending=[False, True]
    ),
    use_container_width=True
)


st.subheader("Hourly Weather Sample")

st.dataframe(
    filtered_hourly.head(100),
    use_container_width=True
)