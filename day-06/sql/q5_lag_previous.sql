SELECT
    transaction_id,
    location,
    LAG(total_spent) OVER (PARTITION BY location ORDER BY transaction_id) AS prev_amount
FROM sales;