WITH cleaned_sales AS (
    SELECT
        customer_id,
        total_spent
    FROM fact_sales
    WHERE customer_id IS NOT NULL
      AND total_spent > 0
),
per_customer AS (
    SELECT
        customer_id,
        ROUND(SUM(total_spent), 2) AS total_spend
    FROM cleaned_sales
    GROUP BY customer_id
),
sorted_customers AS (
    SELECT
        customer_id,
        total_spend
    FROM per_customer
    ORDER BY total_spend DESC
)
SELECT
    customer_id,
    total_spend
FROM sorted_customers;