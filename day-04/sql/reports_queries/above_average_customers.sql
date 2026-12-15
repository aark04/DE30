WITH customer_totals AS (
    SELECT
        customer_id,
        ROUND(SUM(total_spent), 2) AS total_spend
    FROM fact_sales
    GROUP BY customer_id
),
overall_avg AS (
    SELECT AVG(total_spend) AS avg_spend
    FROM customer_totals
)
SELECT
    c.customer_id,
    c.total_spend
FROM customer_totals c, overall_avg a
WHERE c.total_spend > a.avg_spend
ORDER BY c.total_spend DESC;