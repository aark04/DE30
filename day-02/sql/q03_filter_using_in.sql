-- Question 03: Which transactions were paid using digital wallet or credit card? (filter using IN)
SELECT transaction_id, customer_id, payment_method, total_spent
FROM sales
WHERE payment_method IN ('digital wallet', 'credit card')
LIMIT 10;