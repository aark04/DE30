-- Question 02: How many transactions occurred in each product category?

SELECT
    p.category,
    COUNT(*) AS transaction_count,
    ROUND(SUM(f.total_spent), 2) AS category_revenue
FROM fact_sales f
JOIN dim_product p ON f.item = p.item
GROUP BY p.category
ORDER BY transaction_count DESC;
