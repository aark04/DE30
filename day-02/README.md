# Day 2: SQL Basics with DuckDB

A Python and DuckDB query runner that executes modular .sql files directly against the cleaned Day 1 Parquet dataset.

## How to Run

1. Activate your virtual environment and install dependencies (pip install -r requirements.txt).
2. Set PARQUET_PATH in day-02/.env pointing to the cleaned Parquet file.
3. Run python day-02/src/run_sql.py day-02/sql.

## Queries Included (day-02/sql/)

• q00 – Schema inspection (DESCRIBE sales)
• q01–q03 – Top-N sorting (ORDER BY / LIMIT), multi-condition WHERE, and IN filters
• q04–q07 – Pattern matching (LIKE), missing values (IS NULL), and unique counts (DISTINCT / COUNT(DISTINCT))
• q08–q10 – Range checks (BETWEEN), null fallbacks (COALESCE), and combined boolean filters