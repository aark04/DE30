-- Question 09: Display discount_applied with NULL values replaced by FALSE

SELECT
    transaction_id,
    category,
    total_spent,
    COALESCE(discount_applied, FALSE) AS clean_discount_applied
FROM sales
WHERE discount_applied IS NULL
LIMIT 10;
