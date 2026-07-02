# %run /Mosaic/config/MosaicCommonParameterSetup

# Import necessary libraries
from pyspark.sql import SparkSession
from pyspark.sql.functions import col
import os
import zipfile
import json
from src.ingest_zip_json_to_parquet import ingest_zip_json_to_parquet

# Initialize Spark session
spark = SparkSession.builder \
    .appName("ZIP JSON Ingestion") \
    .getOrCreate()

# Define parameters
adls_path = dbutils.widgets.get("adls_path")  # ADLS path containing ZIP files
parquet_table_path = dbutils.widgets.get("parquet_table_path")  # Path to save Parquet table

# Function to read ZIP files from ADLS
def read_zip_files(adls_path):
    zip_files = dbutils.fs.ls(adls_path)
    return [file.path for file in zip_files if file.path.endswith('.zip')]

# Main ingestion workflow
def main():
    zip_files = read_zip_files(adls_path)
    for zip_file in zip_files:
        ingest_zip_json_to_parquet(zip_file, parquet_table_path)

# Execute the main function
if __name__ == "__main__":
    main()