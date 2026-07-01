import sqlite3
import tempfile
import unittest
from pathlib import Path

from src.market_pipeline.exporters import export_exception_csv, export_normalized_csv
from src.market_pipeline.pipeline import run_pipeline
from src.market_pipeline.sqlite_loader import load_to_sqlite


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SAMPLE_INPUT = PROJECT_ROOT / "data" / "raw" / "sample_market_feed.csv"
INVALID_INPUT = PROJECT_ROOT / "data" / "raw" / "invalid_market_feed.csv"
SCHEMA_PATH = PROJECT_ROOT / "sql" / "schema.sql"


class PipelineTests(unittest.TestCase):
    def test_sample_feed_splits_clean_and_exception_rows(self) -> None:
        result = run_pipeline(SAMPLE_INPUT)

        self.assertEqual(result.rows_read, 4)
        self.assertEqual(len(result.normalized_records), 3)
        self.assertEqual(len(result.exception_records), 1)
        self.assertEqual(result.exception_records[0].reason, "missing price_per_mwh")

    def test_invalid_feed_flags_multiple_exceptions(self) -> None:
        result = run_pipeline(INVALID_INPUT)

        self.assertEqual(result.rows_read, 2)
        self.assertEqual(len(result.normalized_records), 0)
        self.assertEqual(len(result.exception_records), 2)

    def test_sqlite_loader_persists_results(self) -> None:
        result = run_pipeline(SAMPLE_INPUT)

        with tempfile.TemporaryDirectory() as tmp_dir:
            database_path = Path(tmp_dir) / "pipeline.sqlite3"
            load_to_sqlite(result, database_path, SCHEMA_PATH)

            connection = sqlite3.connect(database_path)
            try:
                normalized_count = connection.execute(
                    "SELECT COUNT(*) FROM normalized_intervals"
                ).fetchone()[0]
                exception_count = connection.execute(
                    "SELECT COUNT(*) FROM exception_records"
                ).fetchone()[0]
            finally:
                connection.close()

        self.assertEqual(normalized_count, 3)
        self.assertEqual(exception_count, 1)

    def test_csv_exporters_write_outputs(self) -> None:
        result = run_pipeline(SAMPLE_INPUT)

        with tempfile.TemporaryDirectory() as tmp_dir:
            normalized_path = Path(tmp_dir) / "normalized.csv"
            exception_path = Path(tmp_dir) / "exceptions.csv"

            export_normalized_csv(result, normalized_path)
            export_exception_csv(result, exception_path)

            normalized_lines = normalized_path.read_text(encoding="utf-8").strip().splitlines()
            exception_lines = exception_path.read_text(encoding="utf-8").strip().splitlines()

        self.assertEqual(len(normalized_lines), 4)
        self.assertEqual(len(exception_lines), 2)


if __name__ == "__main__":
    unittest.main()
