-- Question 07: What is the total revenue and order count per month?

SELECT
    order_year,
    EXTRACT(MONTH FROM transaction_date) AS order_month,
    COUNT(*) AS total_orders,
    ROUND(SUM(total_spent), 2) AS monthly_revenue
FROM fact_sales
GROUP BY order_year, order_month
ORDER BY order_year, order_month;
