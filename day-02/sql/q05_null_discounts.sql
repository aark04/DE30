-- Question 05: Which transactions have a missing (NULL) discount_applied value?

SELECT transaction_id, customer_id, category, item, total_spent, discount_applied
FROM sales
WHERE discount_applied IS NULL
LIMIT 10;
