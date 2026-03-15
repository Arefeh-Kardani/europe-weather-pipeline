-- sql/create_tables.sql

-- Table for hourly weather observations
CREATE TABLE IF NOT EXISTS hourly_weather (
    city TEXT,
    timestamp TIMESTAMP,
    date DATE,
    temperature_2m FLOAT,
    relative_humidity_2m FLOAT,
    precipitation FLOAT,
    wind_speed_10m FLOAT,
    latitude FLOAT,
    longitude FLOAT,
    timezone TEXT
);

-- Table for daily summary metrics
CREATE TABLE IF NOT EXISTS daily_weather_summary (
    city TEXT,
    date DATE,
    avg_temp FLOAT,
    min_temp FLOAT,
    max_temp FLOAT,
    avg_humidity FLOAT,
    total_precipitation FLOAT,
    avg_wind_speed FLOAT
);