-- Question 08: Which transactions had a price_per_unit between 10 and 25? (BETWEEN keyword)

SELECT transaction_id, category, item, price_per_unit, quantity
FROM sales
WHERE price_per_unit BETWEEN 10 AND 25
ORDER BY price_per_unit ASC
LIMIT 10;
