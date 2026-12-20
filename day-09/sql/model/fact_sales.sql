CREATE OR REPLACE TABLE fact_sales AS
WITH src AS (
    SELECT
        transaction_id,
        CAST(transaction_date AS DATE) AS tx_date,
        COALESCE(NULLIF(TRIM(CAST(customer_id AS VARCHAR)), ''), 'UNKNOWN') AS customer_id,
        COALESCE(NULLIF(TRIM(CAST(location AS VARCHAR)), ''), 'Unknown') AS location,
        COALESCE(NULLIF(TRIM(CAST(category AS VARCHAR)), ''), 'Unknown') AS category,
        COALESCE(NULLIF(TRIM(CAST(item AS VARCHAR)), ''), 'Unknown') AS item,
        payment_method,
        discount_applied,
        CAST(quantity AS DOUBLE) AS quantity,
        CAST(price_per_unit AS DOUBLE) AS price_per_unit,
        CAST(total_spent AS DOUBLE) AS total_spent
    FROM read_parquet('day-07/data/processed/sales_clean.parquet')
)
SELECT
    s.transaction_id,
    d.date_key,
    c.customer_key,
    p.product_key,
    s.payment_method,
    s.discount_applied,
    s.quantity,
    s.price_per_unit,
    s.total_spent
FROM src s
LEFT JOIN dim_date d
    ON s.tx_date = d.full_date
LEFT JOIN dim_customer c
    ON s.customer_id = c.customer_id
   AND s.location = c.location
LEFT JOIN dim_product p
    ON s.category = p.category
   AND s.item = p.item;