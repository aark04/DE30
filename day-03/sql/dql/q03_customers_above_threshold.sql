-- Question 03: Which customers have a total spend greater than 60,000?

SELECT
    customer_id,
    COUNT(*) AS total_orders,
    ROUND(SUM(total_spent), 2) AS total_spent
FROM fact_sales
GROUP BY customer_id
HAVING SUM(total_spent) > 60000
ORDER BY total_spent DESC;
