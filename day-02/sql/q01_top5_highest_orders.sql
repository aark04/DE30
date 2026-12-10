-- Question 01: Which 5 transactions generated the highest total_spent?

SELECT transaction_id, customer_id, category, item, total_spent
FROM sales
ORDER BY total_spent DESC
LIMIT 5;
