-- Question 04: Show every customer with their order count and total sales, including customers with none

SELECT
    c.customer_id,
    COUNT(f.transaction_id) AS total_orders,
    COALESCE(ROUND(SUM(f.total_spent), 2), 0) AS total_spent
FROM dim_customer c
LEFT JOIN fact_sales f ON c.customer_id = f.customer_id
GROUP BY c.customer_id
ORDER BY total_orders ASC
LIMIT 10;
