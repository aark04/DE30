CREATE OR REPLACE TABLE stg_sales AS
SELECT
    TRIM("Transaction ID") AS transaction_id,
    TRIM("Customer ID") AS customer_id,
    TRIM("Category") AS category,
    TRIM("Item") AS item,
    TRY_CAST("Price Per Unit" AS DOUBLE) AS price_per_unit,
    TRY_CAST("Quantity" AS DOUBLE) AS quantity,
    TRY_CAST("Total Spent" AS DOUBLE) AS total_spent,
    TRIM("Payment Method") AS payment_method,
    TRIM("Location") AS location,
    TRY_CAST("Transaction Date" AS DATE) AS transaction_date,
    TRY_CAST("Discount Applied" AS BOOLEAN) AS discount_applied
FROM raw_sales;
