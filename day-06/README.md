# Day 6 — Pipeline, Benchmark, and SQL vs. pandas Comparison

## What This Covers

This module sets up a modular ETL flow (`extract` → `transform` → `load` orchestrated by `pipeline.py`), benchmarks reading and storing raw CSV data against a processed Parquet output (`benchmark.py`), and checks SQL query results in DuckDB against pandas transformations (`compare.py`).

- **Inputs & outputs:** Configured via environment variables and `config.py` so existing datasets from earlier days can be referenced directly without duplicating raw files, while writing Day 6's processed Parquet output locally.

- **Validation:** Runs SQL queries against the dataset in DuckDB and compares the results to equivalent pandas logic to catch differences in null handling, sorting, types, or window ordering.

## How to Run

Run from the `day-06` folder:

PYTHONPATH=src python src/pipeline.py
PYTHONPATH=src python src/benchmark.py
PYTHONPATH=src python src/compare.py

## Main Pieces

* ETL pipeline (extract.py, transform.py, load.py, pipeline.py): Reads raw data, applies cleaning and transformations, writes the processed Parquet file, and updates the warehouse table.

* Benchmark (benchmark.py): Compares file size and read duration between the source CSV and the processed Parquet file.

* SQL vs. pandas check (sql/ + compare.py): Executes each .sql query in DuckDB and asserts frame equivalence against the matching pandas logic.

