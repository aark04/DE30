WITH ranked_sales AS (
    SELECT
        location,
        transaction_id,
        customer_id,
        item,
        transaction_date,
        total_spent,
        ROW_NUMBER() OVER (
            PARTITION BY location
            ORDER BY total_spent DESC, transaction_date DESC
        ) AS rn
    FROM fact_sales
)
SELECT
    location,
    transaction_id,
    customer_id,
    item,
    transaction_date,
    total_spent
FROM ranked_sales
WHERE rn <= 3
ORDER BY location, total_spent DESC;