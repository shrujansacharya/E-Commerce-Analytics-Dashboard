from read_gcs import read_csv_from_gcs
from load_staging import load_to_staging
from transformation import run_transformation

BUCKET_NAME = "ecommerce-analytics-bucket-shrujan"

def run_ingestion():
    print("=" * 50)
    print("STARTING INGESTION PIPELINE")
    print("=" * 50)

    # Step 1: Read from GCS
    customers   = read_csv_from_gcs(BUCKET_NAME, "customers.csv")
    products    = read_csv_from_gcs(BUCKET_NAME, "products.csv")
    orders      = read_csv_from_gcs(BUCKET_NAME, "orders.csv")
    order_items = read_csv_from_gcs(BUCKET_NAME, "order_items.csv")

    # Step 2: Load into staging
    load_to_staging(customers,   "customers")
    load_to_staging(products,    "products")
    load_to_staging(orders,      "orders")
    load_to_staging(order_items, "order_items")

    print("=" * 50)
    print("INGESTION COMPLETE!")
    print("=" * 50)

    # Step 3: Transform staging → warehouse
    run_transformation()

if __name__ == "__main__":
    run_ingestion()