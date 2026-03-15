![banner](images/europe_weather_pipeline_banner.png)

![Tech
Stack](https://img.shields.io/badge/Python-Data%20Pipeline-blue?logo=python)
![Airflow](https://img.shields.io/badge/Apache%20Airflow-Orchestration-red?logo=apacheairflow)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-blue?logo=postgresql)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red?logo=streamlit)
![Docker](https://img.shields.io/badge/Docker-Containers-blue?logo=docker)

------------------------------------------------------------------------

## 🌦️ Project Overview

**Weather Europe Pipeline** is an end‑to‑end **data engineering
project** that builds a full pipeline to collect, process, store, and
visualize weather data for **European capital cities**.

The project demonstrates how to design a **modern ETL pipeline** using:

-   **Apache Airflow** for orchestration\
-   **Python** for data processing\
-   **PostgreSQL** for storage\
-   **Streamlit** for visualization\
-   **Docker** for containerized deployment

------------------------------------------------------------------------

## 🏗️ Architecture

    Open-Meteo API
          │
          ▼
    Extract (Python)
    src/extract_weather.py
          │
          ▼
    Raw JSON
    data/raw
          │
          ▼
    Transform (Python)
    src/transform_weather.py
          │
          ▼
    Processed Data
    data/processed
          │
          ▼
    Load (Python)
    src/load_weather.py
          │
          ▼
    PostgreSQL Database
          │
          ▼
    Streamlit Dashboard
    dashboard/app.py

------------------------------------------------------------------------

## 🧰 Tech Stack

**Languages & Tools**

-   🐍 **Python**
-   🌬️ **Apache Airflow**
-   🐘 **PostgreSQL**
-   📊 **Streamlit**
-   📈 **Plotly**
-   🐳 **Docker / Docker Compose**
-   🧮 **Pandas**

------------------------------------------------------------------------

## 📁 Project Structure

    weather-europe-pipeline
    │
    ├── dags/
    │   └── weather_etl_dag.py
    │
    ├── dashboard/
    │   └── app.py
    │
    ├── data/
    │   ├── raw/
    │   └── processed/
    │
    ├── images/
    │   
    │
    ├── sql/
    │   ├── analytics_views.sql
    │   └── create_tables.sql
    │
    ├── src/
    │   ├── config.py
    │   ├── extract_weather.py
    │   ├── transform_weather.py
    │   └── load_weather.py
    │
    ├── .env
    ├── docker-compose.yml
    ├── requirements.txt
    └── README.md

------------------------------------------------------------------------

## ⚙️ Pipeline Workflow

The pipeline performs the following steps:

### 1️⃣ Extract

`src/extract_weather.py`

-   Fetches weather data from the **Open‑Meteo API**
-   Saves raw responses as JSON files

### 2️⃣ Transform

`src/transform_weather.py`

-   Converts raw JSON into structured datasets
-   Generates **hourly weather data**
-   Aggregates **daily summaries**

### 3️⃣ Load

`src/load_weather.py`

-   Loads processed datasets into **PostgreSQL tables**
-   Tables created using SQL scripts

------------------------------------------------------------------------

## 🗄️ Database Schema

Tables created in PostgreSQL:

### hourly_weather

Stores hourly weather observations.

  column           description
  ---------------- -------------------
  city             city name
  timestamp        observation time
  temperature_2m   temperature
  humidity         relative humidity
  precipitation    rainfall
  wind_speed       wind speed

### daily_weather_summary

Aggregated daily metrics per city.

  column                description
  --------------------- ---------------------
  city                  city name
  date                  date
  avg_temp              average temperature
  min_temp              minimum temperature
  max_temp              maximum temperature
  total_precipitation   rainfall total
  avg_wind_speed        average wind speed

------------------------------------------------------------------------

## 📊 Dashboard

The **Streamlit dashboard** visualizes the processed data.

Features include:

-   📈 Temperature trends
-   🌧️ Rainfall comparisons
-   💨 Wind speed comparisons
-   💧 Humidity trends
-   🏙️ City comparisons
-   📅 Interactive date filters

Dashboard reads data directly from **PostgreSQL**.

------------------------------------------------------------------------

## ▶️ Running the Project

### 1️⃣ Clone repository

    git clone https://github.com/your-username/weather-europe-pipeline.git
    cd weather-europe-pipeline

------------------------------------------------------------------------

### 2️⃣ Start containers

    docker compose up -d

This launches:

  Service               URL
  --------------------- -----------------------
  Airflow               http://localhost:8080
  Streamlit Dashboard   http://localhost:8501

------------------------------------------------------------------------

### 3️⃣ Run the ETL Pipeline

Open Airflow:

    http://localhost:8080

Trigger DAG:

    weather_europe_etl

------------------------------------------------------------------------

### 4️⃣ View Dashboard

    http://localhost:8501

------------------------------------------------------------------------

## 📸 Screenshots

![01](images/01_daily_average_temp.png)

![01](images/02_hourly_temp_trend.png)

![01](images/03_average_wind_speed.png)



------------------------------------------------------------------------

## 📚 Learning Outcomes

This project demonstrates:

-   Building **ETL pipelines**
-   **Workflow orchestration** with Airflow
-   **Data modeling** in PostgreSQL
-   Creating **interactive dashboards**
-   Running systems with **Docker containers**

------------------------------------------------------------------------

## 📜 License

This project is for **educational and portfolio purposes**.

------------------------------------------------------------------------

# 👤 Author

**Arefeh Kardani, PhD**

Background in **Pharmaceutical Biology** transitioning into **Data
Analytics**.


* **LinkedIn:** [Arefeh Kardani](https://www.linkedin.com/in/arefeh-kardani) 
