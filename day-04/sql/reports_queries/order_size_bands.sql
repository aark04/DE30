SELECT
    CASE
        WHEN total_spent < 50 THEN 'small'
        WHEN total_spent < 100 THEN 'medium'
        ELSE 'large'
    END AS size_band,
    COUNT(*) AS order_count,
    ROUND(SUM(total_spent), 2) AS total_revenue
FROM fact_sales
GROUP BY 1
ORDER BY order_count DESC;