# Electricity Market Data Pipeline

Python project for electricity-market data ingestion, validation, normalization, exception reporting, and SQLite loading.

## Purpose

- Demonstrate data-engineering capability in a power and market context.
- Complement the `energy-operations-data-engine` repository with a stronger ingestion and data-quality story.
- Show practical handling of interval data, schema validation, exception workflows, and structured outputs.

## What It Does

The pipeline reads interval-based market data from CSV files and:
- validates required columns,
- normalizes numeric fields,
- flags invalid or suspicious records,
- produces clean records and exception records,
- exports normalized and exception CSV outputs,
- optionally loads normalized records into SQLite.

## Repository Layout

- `src/market_pipeline/`
  Core pipeline, models, SQLite loader, and CLI.
- `data/raw/`
  Sample raw CSV inputs.
- `docs/`
  Architecture, design notes, plan, and role-fit notes.
- `sql/schema.sql`
  SQLite schema for normalized interval and exception data.
- `tests/`
  Unit tests for validation, exception handling, and database loading.

## Run The Pipeline

```sh
python3 -m src.market_pipeline.cli \
  --input data/raw/sample_market_feed.csv \
  --normalized-output output/normalized_intervals.csv \
  --exception-output output/exception_records.csv \
  --db output/market_pipeline.sqlite3
```

Example output:

```text
rows_read=4
normalized_records=3
exceptions=1
normalized_output=output/normalized_intervals.csv
exception_output=output/exception_records.csv
database=output/market_pipeline.sqlite3
```

## Run Tests

```sh
python3 -m unittest discover -s tests -p "test_*.py"
```

Expected result:

```text
OK
```

## Current Scope

Implemented now:
- CSV ingestion,
- schema validation,
- normalized interval records,
- exception capture,
- SQLite loading,
- CSV export for clean and exception outputs,
- CLI execution,
- unit tests.

Not implemented yet:
- batch folder ingestion,
- market calendar completeness checks,
- external APIs,
- orchestration tooling,
- dashboards or alerting.

## Supporting Docs

- `PLAN.md`
- `docs/architecture.md`
- `docs/design-decisions.md`
- `docs/role-fit.md`
