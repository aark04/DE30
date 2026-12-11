-- Question 05: Which customers in dim_customer have never placed an order?

SELECT c.customer_id
FROM dim_customer c
LEFT JOIN fact_sales f ON c.customer_id = f.customer_id
WHERE f.transaction_id IS NULL;
