import boto3
import pandas as pd
import io

# -----------------------------
# AWS S3 CONFIGURATION
# -----------------------------
bucket_name = "customer-activity1"
file_key = "orders.parquet"

# -----------------------------
# CONNECT TO S3
# -----------------------------
s3 = boto3.client("s3", region_name="ap-south-1")

# -----------------------------
# READ PARQUET DIRECTLY FROM S3
# -----------------------------
response = s3.get_object(Bucket=bucket_name, Key=file_key)

# Convert Bytes to DataFrame
body = response['Body'].read()
df = pd.read_parquet(io.BytesIO(body))

print(df.head())
