from airflow import DAG
from airflow.operators.python import PythonOperator 
from datetime import datetime
import sys

sys.path.append("/opt/airflow/scripts")  # Add the scripts directory to the Python path

from load_to_bigquery import fetch_weather, create_table_if_not_exists, load_to_bigquery

with DAG(
    dag_id="weather_pipeline",
    start_date=datetime(2026,1,1),
    schedule="@daily",
    catchup=False # Set to False to avoid backfilling
) as dag:
    t1 = PythonOperator(
        task_id= "extract_weather_data",
        python_callable=fetch_weather
    )
    t2 = PythonOperator(
        task_id="load_data",
        python_callable=load_to_bigquery
    )
    t1 >> t2