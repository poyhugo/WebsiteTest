from pyspark.sql import SparkSession
from pyspark.sql import DataFrame
import zipfile
import json
import os
from io_helpers import read_zip_file, extract_json_from_zip, write_to_parquet

def ingest_zip_json_to_parquet(adls_path: str, parquet_table_path: str) -> None:
    """
    Ingests JSON files from ZIP archives located in the specified ADLS path
    and appends the data to a Parquet table.

    Parameters:
    adls_path (str): The path to the ADLS directory containing ZIP files.
    parquet_table_path (str): The path to the Parquet table where data will be appended.
    """
    # Initialize Spark session
    spark = SparkSession.builder.appName("ZipJsonIngestion").getOrCreate()

    # List all ZIP files in the ADLS path
    zip_files = dbutils.fs.ls(adls_path)

    for zip_file in zip_files:
        if zip_file.name.endswith('.zip'):
            # Read and extract JSON data from the ZIP file
            json_data = read_zip_file(zip_file.path)

            # Convert JSON data to DataFrame
            df = spark.read.json(spark.sparkContext.parallelize(json_data))

            # Append DataFrame to the Parquet table
            write_to_parquet(df, parquet_table_path)

    spark.stop()

if __name__ == "__main__":
    # Example usage
    adls_path = "abfss://<container>@<storage_account>.dfs.core.windows.net/path/to/zip/files/"
    parquet_table_path = "abfss://<container>@<storage_account>.dfs.core.windows.net/path/to/parquet/table/"
    ingest_zip_json_to_parquet(adls_path, parquet_table_path)