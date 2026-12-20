# Day 09 — DuckDB Star Schema

Builds a dimensional warehouse (`warehouse.duckdb`) from the cleaned Day 07 sales Parquet dataset without duplicating source files, driven by environment variables and a temporary view.

## What It Builds

- **Dimensions**: `dim_date` (daily calendar spine), `dim_customer` (customer ID + location with surrogate key), `dim_product` (category + item with surrogate key)
- **Fact**: `fact_sales` (transaction line items linked to dimension surrogate keys)
- **Analysis query**: Revenue, line items, and units grouped by year and category

## Configuration

Set the required environment variables in your module `.env` file before running:

- `CLEAN_PARQUET_PATH`
- `WAREHOUSE_DB_PATH`

## How to Run

```bash
python build_tables.py
```