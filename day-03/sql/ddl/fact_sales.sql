CREATE OR REPLACE TABLE fact_sales AS
SELECT
    transaction_id,
    customer_id,
    item,
    quantity,
    total_spent,
    payment_method,
    location,
    transaction_date,
    discount_applied,
    order_year,
    is_high_value
FROM clean_sales;
