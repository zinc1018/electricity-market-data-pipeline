# Electricity Market Data Pipeline Plan

## Goal

Create a standalone data-engineering project centered on electricity-market interval data. The project should show ingestion, validation, normalization, exception handling, and structured storage using a practical Python implementation.

## Positioning

This is a career-focused engineering project for roles involving:
- data pipelines,
- financial or operational reconciliation logic,
- electricity-market or interval data workflows,
- structured validation and exception reporting.

It complements the energy decision engine by covering the upstream data-management side of the same domain.

## Scope

The first version should:
- read raw CSV interval records,
- validate required fields and numeric ranges,
- normalize clean records,
- separate invalid rows into exception outputs,
- load clean records into SQLite,
- provide a small CLI and tests.

## Core Entities

- market interval input row,
- normalized interval record,
- exception record,
- pipeline summary,
- SQLite-loaded interval table.

## Milestones

1. Create project structure and docs.
2. Add sample raw datasets.
3. Implement validation and normalization pipeline.
4. Add SQLite schema and loader.
5. Add CLI and tests.
6. Polish README for GitHub publishing.
