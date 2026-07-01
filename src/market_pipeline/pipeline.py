from __future__ import annotations

import csv
from pathlib import Path
from typing import Dict, Iterable, List

from .models import ExceptionRecord, NormalizedInterval, PipelineResult


REQUIRED_COLUMNS = (
    "interval_start",
    "market_region",
    "price_per_mwh",
    "load_mw",
    "generation_mw",
    "import_limit_mw",
    "export_limit_mw",
)


def _parse_positive_float(value: str, field_name: str) -> float:
    if value is None or value == "":
        raise ValueError(f"missing {field_name}")

    parsed = float(value)
    if parsed < 0:
        raise ValueError(f"negative {field_name}")
    return parsed


def _normalize_row(row: Dict[str, str]) -> NormalizedInterval:
    missing_columns = [column for column in REQUIRED_COLUMNS if column not in row]
    if missing_columns:
        raise ValueError(f"missing columns: {', '.join(missing_columns)}")

    interval_start = row["interval_start"].strip()
    market_region = row["market_region"].strip()
    if not interval_start:
        raise ValueError("missing interval_start")
    if not market_region:
        raise ValueError("missing market_region")

    return NormalizedInterval(
        interval_start=interval_start,
        market_region=market_region,
        price_per_mwh=_parse_positive_float(row["price_per_mwh"], "price_per_mwh"),
        load_mw=_parse_positive_float(row["load_mw"], "load_mw"),
        generation_mw=_parse_positive_float(row["generation_mw"], "generation_mw"),
        import_limit_mw=_parse_positive_float(row["import_limit_mw"], "import_limit_mw"),
        export_limit_mw=_parse_positive_float(row["export_limit_mw"], "export_limit_mw"),
    )


def run_pipeline(input_path: str | Path) -> PipelineResult:
    path = Path(input_path)
    normalized_records: List[NormalizedInterval] = []
    exception_records: List[ExceptionRecord] = []

    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)

    for row in rows:
        try:
            normalized_records.append(_normalize_row(row))
        except ValueError as error:
            exception_records.append(ExceptionRecord(raw_row=row, reason=str(error)))

    return PipelineResult(
        rows_read=len(rows),
        normalized_records=normalized_records,
        exception_records=exception_records,
    )


def exception_summary(result: PipelineResult) -> Iterable[str]:
    for record in result.exception_records:
        interval = record.raw_row.get("interval_start", "")
        yield f"{interval or '<missing>'}: {record.reason}"
