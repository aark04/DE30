SELECT
    transaction_id,
    customer_id,
    transaction_date,
    total_spent,
    SUM(total_spent) OVER (
        PARTITION BY customer_id
        ORDER BY transaction_date, transaction_id
    ) AS running_total_spent
FROM fact_sales
ORDER BY customer_id, transaction_date, transaction_id;