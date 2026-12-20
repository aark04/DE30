CREATE OR REPLACE TABLE dim_customer AS
WITH distinct_customers AS (
    SELECT DISTINCT
        COALESCE(NULLIF(TRIM(CAST(customer_id AS VARCHAR)), ''), 'UNKNOWN') AS customer_id,
        COALESCE(NULLIF(TRIM(CAST(location AS VARCHAR)), ''), 'Unknown') AS location
    FROM read_parquet('day-07/data/processed/sales_clean.parquet')
)
SELECT
    ROW_NUMBER() OVER (ORDER BY customer_id, location) AS customer_key,
    customer_id,
    location
FROM distinct_customers;