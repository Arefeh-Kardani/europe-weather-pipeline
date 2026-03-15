# dags/weather_etl_dag.py

from datetime import datetime
from airflow import DAG
from airflow.operators.bash import BashOperator

# Default settings for the DAG
default_args = {
    "owner": "beginner",
    "depends_on_past": False,
    "retries": 1,
}

with DAG(
    dag_id="weather_europe_etl",
    default_args=default_args,
    description="ETL pipeline for European capital cities weather data",
    start_date=datetime(2025, 1, 1),
    schedule="@daily",   # Run once every day
    catchup=False,
    tags=["weather", "etl", "europe"],
) as dag:

    extract_task = BashOperator(
        task_id="extract_weather_data",
        bash_command="python /opt/airflow/src/extract_weather.py"
    )

    transform_task = BashOperator(
        task_id="transform_weather_data",
        bash_command="python /opt/airflow/src/transform_weather.py"
    )

    load_task = BashOperator(
        task_id="load_weather_data",
        bash_command="python /opt/airflow/src/load_weather.py"
    )

    # Task dependency order
    extract_task >> transform_task >> load_task