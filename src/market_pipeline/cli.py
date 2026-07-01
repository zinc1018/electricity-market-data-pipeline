from __future__ import annotations

import argparse
from pathlib import Path

from .exporters import export_exception_csv, export_normalized_csv
from .pipeline import exception_summary, run_pipeline
from .sqlite_loader import load_to_sqlite


def main() -> int:
    parser = argparse.ArgumentParser(description="Electricity market data pipeline")
    parser.add_argument("--input", required=True, help="Path to the input CSV file")
    parser.add_argument(
        "--db",
        help="Optional SQLite database path for normalized output",
    )
    parser.add_argument(
        "--normalized-output",
        help="Optional CSV path for normalized records",
    )
    parser.add_argument(
        "--exception-output",
        help="Optional CSV path for exception records",
    )
    args = parser.parse_args()

    project_root = Path(__file__).resolve().parents[2]
    schema_path = project_root / "sql" / "schema.sql"

    result = run_pipeline(args.input)

    print(f"rows_read={result.rows_read}")
    print(f"normalized_records={len(result.normalized_records)}")
    print(f"exceptions={len(result.exception_records)}")

    for line in exception_summary(result):
        print(f"exception={line}")

    if args.normalized_output:
        export_normalized_csv(result, args.normalized_output)
        print(f"normalized_output={args.normalized_output}")

    if args.exception_output:
        export_exception_csv(result, args.exception_output)
        print(f"exception_output={args.exception_output}")

    if args.db:
        load_to_sqlite(result, args.db, schema_path)
        print(f"database={args.db}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
