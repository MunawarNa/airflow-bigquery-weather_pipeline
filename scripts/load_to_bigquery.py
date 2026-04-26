import requests
import os
from dotenv import load_dotenv
from  datetime import datetime, timezone
from google.cloud import bigquery
import pandas as pd

load_dotenv("/opt/airflow/.env")  # Load environment variables from .env file

api_key = os.getenv("API_KEY")
cities = ["Damascus", "Aleppo", "Homs", "Latakia", "Tartus", "Deir ez-Zor", "Raqqa", "Idlib", "Daraa", "Qamishli"]

def fetch_weather(cities=cities):

    results = []

    for city in cities:
        try:
            url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
            response = requests.get(url)
            data = response.json()

            record = {
                "city": data["name"],
                "temperature": data["main"]["temp"],
                "humidity": data["main"]["humidity"],
                "weather": data["weather"][0]["description"],
                "timestamp": datetime.now(timezone.utc) # Add timestamp for when the data was fetched 
            }
            results.append(record)
        except Exception as e:
            print(f"Error fetching weather data for {city}: {e}")
            continue
        
    return results


os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "/opt/airflow/credentials/service_account.json"
client = bigquery.Client()
table_id = "youtubeapicourse-481820.weather_data.weather_table"

def create_table_if_not_exists():

    schema = [
        bigquery.SchemaField("city", "STRING"),
        bigquery.SchemaField("temperature", "FLOAT"),
        bigquery.SchemaField("humidity", "INTEGER"),
        bigquery.SchemaField("weather", "STRING"),
        bigquery.SchemaField("timestamp", "TIMESTAMP")
    ]

    table = bigquery.Table(table_id, schema=schema)

    try:
        client.get_table(table_id)  # Check if table exists
        print("Table already exists.")
    except Exception:
        client.create_table(table)  # Create table if it doesn't exist
        print("Table created successfully.")

def load_to_bigquery(**context):

    data = context['ti'].xcom_pull(task_ids='extract_weather_data')  # Pull data from the previous task

    if not data:
        raise ValueError("No data extracted to load into BigQuery.")

    df = pd.DataFrame(data)

    job = client.load_table_from_dataframe(df, table_id)

    job.result()  # Wait for the job to complete

    print("Data loaded to BigQuery successfully.")

# create_table_if_not_exists()
# weather_data = fetch_weather(cities=cities)
# print(weather_data)
# load_to_bigquery(weather_data)

