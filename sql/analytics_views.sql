-- sql/analytics_views.sql

-- Average daily temperature by city
CREATE OR REPLACE VIEW vw_city_daily_temperature AS
SELECT
    city,
    date,
    avg_temp,
    min_temp,
    max_temp
FROM daily_weather_summary;

-- Rain summary by city and date
CREATE OR REPLACE VIEW vw_city_daily_precipitation AS
SELECT
    city,
    date,
    total_precipitation
FROM daily_weather_summary;

-- Hourly trend view
CREATE OR REPLACE VIEW vw_city_hourly_weather AS
SELECT
    city,
    timestamp,
    temperature_2m,
    relative_humidity_2m,
    precipitation,
    wind_speed_10m
FROM hourly_weather;