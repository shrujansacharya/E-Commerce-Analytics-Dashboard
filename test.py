from google.cloud import storage

client = storage.Client()
bucket = client.bucket("ecommerce-analytics-bucket-shrujan")  # your bucket name
blobs = list(bucket.list_blobs(prefix="raw/"))

for blob in blobs:
    print(blob.name)