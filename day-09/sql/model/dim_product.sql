CREATE OR REPLACE TABLE dim_product AS
WITH distinct_products AS (
    SELECT DISTINCT
        COALESCE(NULLIF(TRIM(CAST(category AS VARCHAR)), ''), 'Unknown') AS category,
        COALESCE(NULLIF(TRIM(CAST(item AS VARCHAR)), ''), 'Unknown') AS item
    FROM read_parquet('day-07/data/processed/sales_clean.parquet')
)
SELECT
    ROW_NUMBER() OVER (ORDER BY category, item) AS product_key,
    category,
    item
FROM distinct_products;