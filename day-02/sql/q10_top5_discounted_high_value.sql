-- Question 10: What are the top 5 highest-value transactions where a discount was applied? (combining filters, sorting, and limiting results)

SELECT transaction_id, category, item, total_spent, discount_applied
FROM sales
WHERE discount_applied = TRUE AND is_high_value = TRUE
ORDER BY total_spent DESC
LIMIT 5;
