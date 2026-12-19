# Day 08 - OLTP vs OLAP

## SQLite vs. DuckDB Benchmark

A quick Python script comparing SQLite (row-oriented) and DuckDB (column-oriented) across 1,000,000 synthetic order records for two workloads:
1. Point Lookup: SELECT * FROM orders WHERE order_id = 123456 (using a B-Tree index in SQLite)
2. Aggregation Report: SELECT city, SUM(amount) FROM orders GROUP BY city

## Setup & Run

```bash
pip install duckdb numpy pandas
python benchmark.py
```

(Tip: Run the script 3 times to account for cold-start overhead on the first run.)

## Takeaway

• SQLite wins on single-row lookups thanks to its B-Tree index.
• DuckDB wins on analytical aggregations by scanning only the required columns in parallel.