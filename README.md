# Databricks ZIP JSON Ingestion

This project is designed to facilitate the ingestion of JSON files contained within ZIP archives from Azure Data Lake Storage (ADLS) and to append the collected data into a Parquet table.

## Project Structure

- **src/**: Contains the main source code for the ingestion process.
  - **ingest_zip_json_to_parquet.py**: Main logic for reading ZIP files, extracting JSON data, and writing to Parquet.
  - **utils/**: Utility functions for file operations.
    - **io_helpers.py**: Functions for reading ZIP files, extracting JSON content, and writing data to Parquet.

- **notebooks/**: Interactive notebooks for testing and demonstrating the ingestion process.
  - **zip_json_ingestion_notebook.py**: Notebook for running the ingestion workflow step-by-step.

- **tests/**: Unit tests for the ingestion logic.
  - **test_ingestion.py**: Tests for functions in `ingest_zip_json_to_parquet.py` and `io_helpers.py`.

- **requirements.txt**: Lists the dependencies required for the project.

## Setup Instructions

1. Clone the repository to your local machine.
2. Install the required dependencies using the following command:
   ```
   pip install -r requirements.txt
   ```
3. Configure your Azure Data Lake Storage credentials as needed.

## Usage

To run the ingestion process, you can execute the `zip_json_ingestion_notebook.py` notebook in Databricks. This notebook will guide you through the steps of reading ZIP files from ADLS, extracting JSON data, and appending it to a Parquet table.

## File Descriptions

- **ingest_zip_json_to_parquet.py**: Contains the core logic for the ingestion process.
- **io_helpers.py**: Provides utility functions for file operations.
- **zip_json_ingestion_notebook.py**: Interactive notebook for demonstrating the ingestion workflow.
- **test_ingestion.py**: Unit tests to ensure the functionality of the ingestion logic.
- **requirements.txt**: Lists the necessary libraries for the project.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.