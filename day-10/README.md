# Day 10: ETL vs. ELT with Python & DuckDB

A comparison exercise contrasting a traditional Python/Pandas **ETL** pipeline against a SQL-driven **ELT** pipeline using DuckDB.

## Pipeline Architecture (ELT)
1. **Extract & Load (`01_raw.sql`):** Loads `sales.csv` directly into `raw_sales` as `VARCHAR` so dirty data never breaks ingestion.
2. **Stage (`02_staging.sql`):** Trims whitespace, standardizes column names, and safely casts types using `TRY_CAST`.
3. **Clean (`03_clean.sql`):** Deduplicates records by `transaction_id` (keeping the latest `transaction_date`) using `QUALIFY ROW_NUMBER()`.

## ETL vs. ELT Key Differences

| Aspect | ETL (Pandas -> Parquet) | ELT (DuckDB SQL) |
|---|---|---|
| **Transform Location** | In-memory (Python) before loading | Inside the database (SQL) after loading |
| **Raw Data** | Kept only in source CSV | Persisted in `raw_sales` for easy reprocessing |
| **Bad Data Handling** | Must handle errors during Python parsing | `all_varchar` + `TRY_CAST` prevents load failures |

## Setup & Run
1. Install dependencies from the repository's shared `requirements.txt` (`duckdb`, `python-dotenv`)
2. Configure `.env` with `RAW_SALES_CSV` and `ELT_DB_PATH`
3. Run the ELT pipeline (`run_elt.py`)
