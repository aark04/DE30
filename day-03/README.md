## Day 3: Dimensional Modeling, Aggregations & Joins

Builds a star-schema DuckDB warehouse (warehouse.duckdb) from the cleaned Day 1 dataset and executes 8 analytical SQL queries covering GROUP BY, HAVING, LEFT JOIN, NULL behavior, monthly totals, and join fan-out prevention.

## Warehouse Tables

• dim_customer – Stores unique customer identifiers (including an unmatched customer record to verify LEFT JOIN behavior).
• dim_product – Stores unique products mapped to their category and average unit price.
• fact_sales – Stores transaction-level sales events, quantities, spend metrics, dates, and payment metadata.

## How to Run

1. Activate your virtual environment and configure your input and database paths in your environment file.
2. Build warehouse tables: python day-03/src/build_tables.py
3. Run analytical queries: python day-03/src/run_sql.py
4. (Optional) Inspect tables in the browser UI: python day-03/src/view_db.py

## Analytical Queries

• q01–q03 – Total spend per customer (GROUP BY), transaction count per category (JOIN), and high-spend filtering (HAVING).
• q04–q06 – All customers including zero-order accounts (LEFT JOIN), customers with no sales (IS NULL), and NULL grouping behavior across discount segments.
• q07–q08 – Monthly revenue trends and a deliberate join fan-out demonstration with its fix.