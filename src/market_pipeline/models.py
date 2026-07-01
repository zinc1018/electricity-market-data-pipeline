from dataclasses import dataclass
from typing import Dict, List


@dataclass(frozen=True)
class NormalizedInterval:
    interval_start: str
    market_region: str
    price_per_mwh: float
    load_mw: float
    generation_mw: float
    import_limit_mw: float
    export_limit_mw: float


@dataclass(frozen=True)
class ExceptionRecord:
    raw_row: Dict[str, str]
    reason: str


@dataclass(frozen=True)
class PipelineResult:
    rows_read: int
    normalized_records: List[NormalizedInterval]
    exception_records: List[ExceptionRecord]
