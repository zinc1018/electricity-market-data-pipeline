# Architecture

## Purpose

This project is intentionally small, but it follows a real data-pipeline shape:
- input,
- validation,
- normalization,
- exception capture,
- structured storage.

## Flow

1. Read raw CSV rows.
2. Validate required columns and parse types.
3. Convert valid rows into normalized interval records.
4. Convert invalid rows into exception records with explicit reasons.
5. Persist normalized records and exceptions into SQLite.

## Modules

### `models.py`

Contains the dataclasses for:
- normalized interval records,
- exception records,
- pipeline summary.

### `pipeline.py`

Contains the pipeline logic:
- CSV reading,
- value parsing,
- validation,
- normalization,
- summary generation.

### `sqlite_loader.py`

Handles SQLite initialization and inserts for:
- normalized intervals,
- exception rows.

### `cli.py`

Provides a thin command-line interface so a reviewer can run the project without reading internals first.

## Design Intent

The project favors:
- explicit dataclasses,
- deterministic validation rules,
- readable exception reasons,
- standard-library-only implementation.

That keeps the repo reviewable while still showing credible engineering structure.
