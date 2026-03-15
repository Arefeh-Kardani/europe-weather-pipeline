# src/load_weather.py

import os
import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

DB_USER = os.getenv("POSTGRES_USER")
DB_PASSWORD = os.getenv("POSTGRES_PASSWORD")
DB_HOST = os.getenv("POSTGRES_HOST")
DB_PORT = os.getenv("POSTGRES_PORT")
DB_NAME = os.getenv("POSTGRES_DB")

PROCESSED_DATA_DIR = "data/processed"

def get_engine():
    """
    Create a SQLAlchemy engine for PostgreSQL.
    """
    connection_string = (
        f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )
    return create_engine(connection_string)

def truncate_tables(engine):
    """
    Remove old data before inserting fresh data.
    This keeps the demo simple and avoids duplicates.
    """
    with engine.begin() as conn:
        conn.execute(text("TRUNCATE TABLE hourly_weather;"))
        conn.execute(text("TRUNCATE TABLE daily_weather_summary;"))

def load_csv_to_postgres(engine):
    """
    Load processed CSV files into PostgreSQL tables.
    """
    hourly_path = os.path.join(PROCESSED_DATA_DIR, "hourly_weather.csv")
    daily_path = os.path.join(PROCESSED_DATA_DIR, "daily_weather_summary.csv")

    hourly_df = pd.read_csv(hourly_path)
    daily_df = pd.read_csv(daily_path)

    hourly_df.to_sql("hourly_weather", engine, if_exists="append", index=False)
    daily_df.to_sql("daily_weather_summary", engine, if_exists="append", index=False)

    print("Data loaded into PostgreSQL successfully.")

def main():
    engine = get_engine()
    truncate_tables(engine)
    load_csv_to_postgres(engine)

if __name__ == "__main__":
    main()

# This script connects to the PostgreSQL database, truncates the existing tables to avoid duplicates, and loads the processed CSV files into the corresponding tables. It uses SQLAlchemy for database interactions and pandas for reading CSV files.