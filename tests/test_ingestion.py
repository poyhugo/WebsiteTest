import unittest
from src.ingest_zip_json_to_parquet import ingest_zip_json_to_parquet
from src.utils.io_helpers import read_zip_file, extract_json_from_zip, write_to_parquet

class TestIngestion(unittest.TestCase):

    def test_read_zip_file(self):
        # Test the read_zip_file function
        zip_path = "path/to/test.zip"
        expected_files = ["file1.json", "file2.json"]
        actual_files = read_zip_file(zip_path)
        self.assertEqual(sorted(actual_files), sorted(expected_files))

    def test_extract_json_from_zip(self):
        # Test the extract_json_from_zip function
        zip_path = "path/to/test.zip"
        json_data = extract_json_from_zip(zip_path)
        self.assertIsInstance(json_data, list)  # Assuming it returns a list of JSON objects

    def test_write_to_parquet(self):
        # Test the write_to_parquet function
        data = [{"key": "value"}]
        parquet_path = "path/to/output.parquet"
        write_to_parquet(data, parquet_path)
        # Additional checks can be added to verify the Parquet file creation

    def test_ingest_zip_json_to_parquet(self):
        # Test the main ingestion function
        zip_path = "path/to/test.zip"
        parquet_path = "path/to/output.parquet"
        result = ingest_zip_json_to_parquet(zip_path, parquet_path)
        self.assertTrue(result)  # Assuming the function returns True on success

if __name__ == '__main__':
    unittest.main()