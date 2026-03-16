from google.cloud import storage
from dotenv import load_dotenv
import pandas as pd
from io import BytesIO
import os

load_dotenv()

def read_csv_from_gcs(bucket_name, file_name):
    print(f"Reading {file_name} from GCS...")

    client  = storage.Client()
    bucket  = client.bucket(bucket_name)
    blob    = bucket.blob(f"raw/{file_name}")
    data    = blob.download_as_bytes()
    df      = pd.read_csv(BytesIO(data))

    print(f"  ✅ {file_name} loaded — {len(df)} rows, {len(df.columns)} columns")
    return df