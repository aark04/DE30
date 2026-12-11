-- Question 08: Show a join fan-out that inflates SUM(avg_unit_price), and fix it by summing dim_product directly
-- Information: Fanout trap occurs when a fact table is joined to multiple dimension tables, which can lead to incorrect results due to the multiplication of rows. This can be fixed by using subqueries or common table expressions (CTEs) to aggregate the data before joining.

-- 1. WRONG (Fan-out): Joining 1 product in dim_product to ~60 orders in fact_sales adds each product's price 60 times!
SELECT
    'Wrong (Fan-out)' AS approach,
    COUNT(*) AS rows_counted,
    ROUND(SUM(p.avg_unit_price), 2) AS sum_of_unit_prices
FROM dim_product p
JOIN fact_sales f ON p.item = f.item

UNION ALL -- UNION ALL stacks the two query results on top of each other into one 2-row comparison table.

-- 2. RIGHT (Fixed): Sum dim_product directly at its own level (1 row per product)
SELECT
    'Fixed (True Sum)' AS approach,
    COUNT(*) AS rows_counted,
    ROUND(SUM(avg_unit_price), 2) AS sum_of_unit_prices
FROM dim_product;
