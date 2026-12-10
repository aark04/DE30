-- Question 07: How many total rows, unique customers, and unique items exist in the dataset? (count of unique values)

SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT customer_id) AS unique_customers,
    COUNT(DISTINCT item) AS unique_items
FROM sales;
