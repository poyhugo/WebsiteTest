def read_zip_file(zip_path):
    """Reads a ZIP file from the specified path and returns a list of JSON file contents."""
    import zipfile
    import json
    from io import BytesIO
    from pyspark.sql import SparkSession

    spark = SparkSession.builder.getOrCreate()
    json_contents = []

    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        for file_name in zip_ref.namelist():
            if file_name.endswith('.json'):
                with zip_ref.open(file_name) as json_file:
                    json_data = json.load(json_file)
                    json_contents.append(json_data)

    return json_contents


def extract_json_from_zip(zip_path):
    """Extracts JSON data from a ZIP file."""
    return read_zip_file(zip_path)


def write_to_parquet(data, parquet_path):
    """Writes the given data to a Parquet file at the specified path."""
    spark = SparkSession.builder.getOrCreate()
    df = spark.createDataFrame(data)
    df.write.mode('append').parquet(parquet_path)