# Design Decisions

## Purpose

This note explains the main design choices in the current pipeline.

The goal is to show practical engineering discipline in a data-pipeline context without overbuilding the project.

## 1. Validation Before Storage

The pipeline validates and normalizes rows before any SQLite loading happens.

Why:
- bad operational data should be separated early,
- exception handling should be explicit,
- downstream storage should not silently absorb malformed values.

## 2. Clean Records And Exception Records Are Separate

The pipeline produces:
- normalized records,
- exception records.

Why:
- this reflects how operational pipelines often work in practice,
- valid records can continue forward,
- invalid records can be reviewed without blocking all processing.

## 3. Standard Library First

The current implementation uses Python standard-library modules for:
- CSV reading,
- SQLite loading,
- CLI parsing,
- tests.

Why:
- keeps the repo easy to run,
- avoids dependency noise,
- makes the design easier to review quickly.

## 4. SQLite As A Lightweight Structured Storage Layer

SQLite is used as the first structured storage target.

Why:
- relational storage is relevant to the target role shape,
- SQLite is enough to prove schema and loading behavior,
- it keeps the project portable and easy to test.

## 5. Exportable Outputs Matter

The CLI supports more than console summaries. It should also export:
- normalized CSV output,
- exception CSV output.

Why:
- operational users often need intermediate artifacts,
- CSV exports make validation and review easier,
- this strengthens the data-management story.

## 6. Explicit Exception Reasons

Each bad row carries a specific reason.

Why:
- better for debugging,
- better for operational review,
- better for building future alerting or reconciliation workflows.

## 7. Domain Focus Over Generic ETL Branding

This repo is intentionally framed around electricity-market interval data rather than generic ETL.

Why:
- stronger differentiation,
- better alignment with energy and utility roles,
- cleaner pairing with the energy decision-engine project.
