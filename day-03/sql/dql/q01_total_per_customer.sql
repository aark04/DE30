-- Question 01:  What is the total amount spent and order count per customer?

SELECT
    customer_id,
    COUNT(*) AS total_orders,
    ROUND(SUM(total_spent), 2) AS total_spent
FROM fact_sales
GROUP BY customer_id
ORDER BY total_spent DESC
LIMIT 10;
