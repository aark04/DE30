SELECT
    transaction_id,
    location,
    ROW_NUMBER() OVER (PARTITION BY location ORDER BY total_spent DESC) AS rn
FROM sales;