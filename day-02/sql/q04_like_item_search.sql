-- Question 04: Which transactions involve items starting with 'item_1'? (filter using LIKE)

SELECT transaction_id, category, item, price_per_unit, total_spent
FROM sales
WHERE item LIKE 'item_1%'
LIMIT 10;
