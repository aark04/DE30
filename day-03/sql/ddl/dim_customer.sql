CREATE OR REPLACE TABLE dim_customer AS
SELECT DISTINCT customer_id
FROM clean_sales
UNION ALL
SELECT 'CUST_99' AS customer_id;
