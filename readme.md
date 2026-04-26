#  Weather Data Pipeline with Airflow & BigQuery

A production-style ETL pipeline built with Apache Airflow that extracts weather data from OpenWeather API, processes it, and loads it into Google BigQuery for analytics. The pipeline is containerized using Docker and runs on a scheduled daily workflow.

---

##  Architecture

The pipeline follows a simple ETL flow:

**Extract → Transform → Load**

- **Extract:** Fetch weather data from OpenWeather API for multiple cities
- **Transform:** Clean and structure JSON response into tabular format
- **Load:** Store processed data into Google BigQuery table

---

##  Tech Stack

- Apache Airflow (workflow orchestration)
- Python (data processing)
- Docker & Docker Compose (containerization)
- Google BigQuery (data warehouse)
- OpenWeather API (data source)

---

##  Airflow DAG Workflow

The pipeline is scheduled to run daily using Airflow.

## What I Learned

- Building ETL pipelines using Airflow
- Scheduling workflows with DAGs
- Loading structured data into BigQuery
- Using Docker for environment consistency
- Passing data between tasks using XCom

---


## 📌 Notes

This project is for learning purposes and demonstrates how to build a basic data engineering pipeline using modern tools and orchestration concepts.

