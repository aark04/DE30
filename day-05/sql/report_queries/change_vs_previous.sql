SELECT
    transaction_id,
    customer_id,
    transaction_date,
    total_spent,
    LAG(total_spent) OVER (
        PARTITION BY customer_id
        ORDER BY transaction_date, transaction_id
    ) AS prev_total_spent,
    total_spent - LAG(total_spent) OVER (
        PARTITION BY customer_id
        ORDER BY transaction_date, transaction_id
    ) AS diff_vs_previous
FROM fact_sales
ORDER BY customer_id, transaction_date, transaction_id;
