from __future__ import annotations

import sqlite3
from pathlib import Path

from .models import PipelineResult


def _load_schema(connection: sqlite3.Connection, schema_path: Path) -> None:
    connection.executescript(schema_path.read_text(encoding="utf-8"))


def load_to_sqlite(
    result: PipelineResult,
    database_path: str | Path,
    schema_path: str | Path,
) -> None:
    db_path = Path(database_path)
    db_path.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(db_path)
    try:
        _load_schema(connection, Path(schema_path))

        connection.executemany(
            """
            INSERT OR REPLACE INTO normalized_intervals (
                interval_start,
                market_region,
                price_per_mwh,
                load_mw,
                generation_mw,
                import_limit_mw,
                export_limit_mw
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            [
                (
                    record.interval_start,
                    record.market_region,
                    record.price_per_mwh,
                    record.load_mw,
                    record.generation_mw,
                    record.import_limit_mw,
                    record.export_limit_mw,
                )
                for record in result.normalized_records
            ],
        )

        connection.executemany(
            """
            INSERT INTO exception_records (
                raw_interval_start,
                raw_market_region,
                raw_price_per_mwh,
                raw_load_mw,
                raw_generation_mw,
                raw_import_limit_mw,
                raw_export_limit_mw,
                reason
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            [
                (
                    record.raw_row.get("interval_start"),
                    record.raw_row.get("market_region"),
                    record.raw_row.get("price_per_mwh"),
                    record.raw_row.get("load_mw"),
                    record.raw_row.get("generation_mw"),
                    record.raw_row.get("import_limit_mw"),
                    record.raw_row.get("export_limit_mw"),
                    record.reason,
                )
                for record in result.exception_records
            ],
        )

        connection.commit()
    finally:
        connection.close()
