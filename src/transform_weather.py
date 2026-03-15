# src/transform_weather.py

import os
import json
import glob
import pandas as pd

RAW_DATA_DIR = "data/raw"
PROCESSED_DATA_DIR = "data/processed"

def transform_one_file(filepath):
    """
    Read one raw JSON file and convert the hourly weather section
    into a flat pandas DataFrame.
    """
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Get city metadata from the file content if available
    latitude = data.get("latitude")
    longitude = data.get("longitude")
    timezone = data.get("timezone")

    hourly = data.get("hourly", {})

    # Build a dataframe from hourly arrays
    df = pd.DataFrame({
        "timestamp": hourly.get("time", []),
        "temperature_2m": hourly.get("temperature_2m", []),
        "relative_humidity_2m": hourly.get("relative_humidity_2m", []),
        "precipitation": hourly.get("precipitation", []),
        "wind_speed_10m": hourly.get("wind_speed_10m", []),
    })

    # Add metadata columns
    df["latitude"] = latitude
    df["longitude"] = longitude
    df["timezone"] = timezone

    # Convert timestamp column to datetime
    df["timestamp"] = pd.to_datetime(df["timestamp"])

    # Add a date column for daily aggregations later
    df["date"] = df["timestamp"].dt.date

    # Guess city from filename
    file_name = os.path.basename(filepath)
    city_name = file_name.split("_")[0].capitalize()
    df["city"] = city_name

    return df

def build_hourly_dataset():
    """
    Read all JSON files from data/raw and combine them into one DataFrame.
    """
    all_files = glob.glob(os.path.join(RAW_DATA_DIR, "*.json"))

    dfs = []
    for file in all_files:
        df = transform_one_file(file)
        dfs.append(df)

    if not dfs:
        raise ValueError("No raw JSON files found in data/raw")

    combined_df = pd.concat(dfs, ignore_index=True)

    # Remove duplicates if the script was run more than once
    combined_df = combined_df.drop_duplicates(subset=["city", "timestamp"])

    return combined_df

def build_daily_summary(hourly_df):
    """
    Aggregate hourly weather data into daily summaries by city.
    """
    daily_df = (
        hourly_df.groupby(["city", "date"], as_index=False)
        .agg(
            avg_temp=("temperature_2m", "mean"),
            min_temp=("temperature_2m", "min"),
            max_temp=("temperature_2m", "max"),
            avg_humidity=("relative_humidity_2m", "mean"),
            total_precipitation=("precipitation", "sum"),
            avg_wind_speed=("wind_speed_10m", "mean"),
        )
    )

    return daily_df

def main():
    """
    Transform raw JSON data into clean hourly and daily CSV outputs.
    """
    os.makedirs(PROCESSED_DATA_DIR, exist_ok=True)

    hourly_df = build_hourly_dataset()
    daily_df = build_daily_summary(hourly_df)

    hourly_output = os.path.join(PROCESSED_DATA_DIR, "hourly_weather.csv")
    daily_output = os.path.join(PROCESSED_DATA_DIR, "daily_weather_summary.csv")

    hourly_df.to_csv(hourly_output, index=False)
    daily_df.to_csv(daily_output, index=False)

    print(f"Saved processed file: {hourly_output}")
    print(f"Saved processed file: {daily_output}")

if __name__ == "__main__":
    main()

# This script reads the raw JSON files saved by extract_weather.py, transforms the hourly weather data into a flat table format, and then aggregates it into daily summaries. The final outputs are saved as CSV files in data/processed/.
# What this does:
# reads all raw JSON files
#flattens hourly weather into rows
# creates a clean hourly dataset
# creates a daily summary dataset
#saves both as CSV