CREATE OR REPLACE TABLE dim_product AS
SELECT
    item,
    MIN(category) AS category,
    ROUND(AVG(price_per_unit), 2) AS avg_unit_price
FROM clean_sales
GROUP BY item;
