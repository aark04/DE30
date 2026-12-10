-- Question 02: Which online transactions had a total_spent greater than 150? (filter on 2 conditions)

SELECT transaction_id, category, item, total_spent, location
FROM sales
WHERE location = 'online' AND total_spent > 150
ORDER BY total_spent DESC
LIMIT 10;