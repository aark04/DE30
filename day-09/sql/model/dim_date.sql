CREATE OR REPLACE TABLE dim_date AS
WITH bounds AS (
    SELECT
        MIN(CAST(transaction_date AS DATE)) AS d_min,
        MAX(CAST(transaction_date AS DATE)) AS d_max
    FROM read_parquet('day-07/data/processed/sales_clean.parquet')
    WHERE transaction_date IS NOT NULL
)
SELECT
    CAST(strftime(d, '%Y%m%d') AS INT) AS date_key,
    CAST(d AS DATE) AS full_date,
    EXTRACT(YEAR FROM d)::INT AS year,
    EXTRACT(MONTH FROM d)::INT AS month,
    EXTRACT(DAY FROM d)::INT AS day,
    strftime(d, '%A') AS day_name
FROM bounds, generate_series(d_min, d_max, INTERVAL '1 day') AS t(d);