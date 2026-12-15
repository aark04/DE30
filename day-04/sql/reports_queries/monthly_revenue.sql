SELECT
    date_trunc('month', transaction_date) AS month,
    ROUND(SUM(total_spent), 2) AS total_revenue
FROM fact_sales
GROUP BY 1
ORDER BY 1;