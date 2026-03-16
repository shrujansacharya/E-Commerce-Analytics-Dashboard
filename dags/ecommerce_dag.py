from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import sys
import os

# This tells Airflow where your project files are
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from read_gcs import read_csv_from_gcs
from load_staging import load_to_staging
from transformation import run_transformation

BUCKET_NAME = "ecommerce-analytics-bucket-shrujan"  # using local files for now

# ----------------------------------------
# Define what each task actually does
# ----------------------------------------

def ingest():
    print("Starting ingestion...")
    customers   = read_csv_from_gcs(BUCKET_NAME, "customers.csv")
    products    = read_csv_from_gcs(BUCKET_NAME, "products.csv")
    orders      = read_csv_from_gcs(BUCKET_NAME, "orders.csv")
    order_items = read_csv_from_gcs(BUCKET_NAME, "order_items.csv")

    load_to_staging(customers,   "customers")
    load_to_staging(products,    "products")
    load_to_staging(orders,      "orders")
    load_to_staging(order_items, "order_items")
    print("Ingestion done!")

def transform():
    print("Starting transformation...")
    run_transformation()
    print("Transformation done!")

def pipeline_complete():
    print("=" * 50)
    print("PIPELINE COMPLETE — warehouse is up to date!")
    print("=" * 50)

# ----------------------------------------
# Define the DAG — the pipeline recipe
# ----------------------------------------

with DAG(
    dag_id          = "ecommerce_pipeline",
    start_date      = datetime(2024, 1, 1),
    schedule        = "@daily",
    catchup         = False,
    tags            = ["ecommerce", "etl"]
) as dag:

    ingest_task = PythonOperator(
        task_id         = "ingest_data",
        python_callable = ingest
    )

    transform_task = PythonOperator(
        task_id         = "transform_data",
        python_callable = transform
    )

    complete_task = PythonOperator(
        task_id         = "pipeline_complete",
        python_callable = pipeline_complete
    )
