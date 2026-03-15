# src/extract_weather.py

import os
import json
from datetime import datetime, timedelta
import requests

from config import CITIES

# Folder where raw API responses will be stored
RAW_DATA_DIR = "data/raw"

# Open-Meteo historical weather API endpoint
BASE_URL = "https://archive-api.open-meteo.com/v1/archive"

def fetch_weather_for_city(city_info, start_date, end_date):
    """
    Fetch hourly weather data for one city from Open-Meteo.
    Returns the JSON response as a Python dictionary.
    """
    params = {
        "latitude": city_info["latitude"],
        "longitude": city_info["longitude"],
        "start_date": start_date,
        "end_date": end_date,
        "hourly": "temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m",
        "timezone": "Europe/Berlin"
    }

    response = requests.get(BASE_URL, params=params, timeout=60)
    response.raise_for_status()
    return response.json()

def save_raw_json(city_name, payload):
    """
    Save raw API response to a JSON file.
    The filename includes the city and current timestamp.
    """
    os.makedirs(RAW_DATA_DIR, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{city_name.lower()}_{timestamp}.json"
    filepath = os.path.join(RAW_DATA_DIR, filename)

    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)

    print(f"Saved raw file: {filepath}")

def main():
    """
    Main extract function.
    Pull the last 7 days of hourly historical weather for each city.
    """
    end_date = datetime.today().date()
    start_date = end_date - timedelta(days=7)

    for city in CITIES:
        print(f"Fetching weather for {city['city']}...")
        payload = fetch_weather_for_city(
            city_info=city,
            start_date=start_date.isoformat(),
            end_date=end_date.isoformat()
        )
        save_raw_json(city["city"], payload)

if __name__ == "__main__":
    main()

# This script will be run daily by a cron job to keep our dataset updated with the latest weather data.
# What this script does: loops through each capital city, calls the Open-Meteo historical API,
# and saves the raw JSON response in data/raw/