from __future__ import annotations

import csv
from pathlib import Path

from .models import PipelineResult


def export_normalized_csv(result: PipelineResult, output_path: str | Path) -> None:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            [
                "interval_start",
                "market_region",
                "price_per_mwh",
                "load_mw",
                "generation_mw",
                "import_limit_mw",
                "export_limit_mw",
            ]
        )
        for record in result.normalized_records:
            writer.writerow(
                [
                    record.interval_start,
                    record.market_region,
                    record.price_per_mwh,
                    record.load_mw,
                    record.generation_mw,
                    record.import_limit_mw,
                    record.export_limit_mw,
                ]
            )


def export_exception_csv(result: PipelineResult, output_path: str | Path) -> None:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            [
                "interval_start",
                "market_region",
                "price_per_mwh",
                "load_mw",
                "generation_mw",
                "import_limit_mw",
                "export_limit_mw",
                "reason",
            ]
        )
        for record in result.exception_records:
            writer.writerow(
                [
                    record.raw_row.get("interval_start", ""),
                    record.raw_row.get("market_region", ""),
                    record.raw_row.get("price_per_mwh", ""),
                    record.raw_row.get("load_mw", ""),
                    record.raw_row.get("generation_mw", ""),
                    record.raw_row.get("import_limit_mw", ""),
                    record.raw_row.get("export_limit_mw", ""),
                    record.reason,
                ]
            )
